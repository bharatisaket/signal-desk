#!/usr/bin/env python3
"""Optional: generate the spoken Monday briefs with Kokoro (open-weight TTS, runs locally).
pip install kokoro-onnx soundfile num2words ; download kokoro-v1.0.onnx + voices-v1.0.bin, set KOKORO_DIR.
Each line is (caption, speed, pause_after). Slower lines land the point; faster lines carry detail.
Pauses grow before key facts and between sections. Whole sentences only - no splicing."""
import os, re, json, subprocess, numpy as np, soundfile as sf
from num2words import num2words
from kokoro_onnx import Kokoro
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pronounce import to_phonemes
HERE = os.path.dirname(os.path.abspath(__file__)); KD = os.environ.get("KOKORO_DIR", HERE)
VOICE, SR, GAP = "af_heart", 24000, 0.35
CUR = {"£": "pound", "€": "euro", "$": "dollar"}
def speak(t):
    def money(m):
        sym, num, unit = m.group(1), m.group(2), m.group(3)
        w = num2words(float(num)) if "." in num else num2words(int(num))
        u = {"bn": " billion", "m": " million", "k": " thousand"}.get(unit, "")
        plural = CUR[sym] + ("s" if not unit and float(num) != 1 else "s" if unit else "")
        return f"{w}{u} {plural}"
    t = re.sub(r"([£€$])(\d+(?:\.\d+)?)(bn|m|k)?", money, t)
    return t.replace("FP&A", "F P and A").replace("&", " and ").replace("AI", "A I").replace("UK", "U K")
BRIEFS = {
 "mk": ("The marketer's Monday brief", [
  (dict(view="mk", step="rank", sel="#mk-one"), [("Good morning, Maya.", .95, .4), ("Here's your European target list for the week of 30 November.", 1.02, .3), ("Seven accounts are in focus.", .97, .3), ("Three need action now.", .93, .55)]),
  (dict(view="mk", step="rank", sel="#rank-body tr:nth-child(1)"), [("SKF is top.", .95, .35), ("Its automotive business lists as a separate company on 1 December.", 1.0, .3), ("A new company needs its own network, from day one.", .92, .5)]),
  (dict(view="mk", step="rank", sel="#rank-body tr:nth-child(2)"), [("Siemens Healthineers is next: two separations in a row, from Siemens in 2027, then diagnostics.", 1.02, .35), ("And Schaeffler is closing five European sites.", .97, .3), ("Networks rarely shrink as fast as the plan.", .93, .5)]),
  (dict(view="mk", step="rank", sel="#mk-band .need"), [("And one to leave alone.", .93, .35), ("ABB's robotics sale just hit a wall in China.", 1.0, .25), ("Until it's clear what's being sold, there's nothing to pitch. So we wait.", .94, .5)]),
  (dict(view="mk", step="hyg", sel="#p-hyg"), [("Next, your decisions.", .95, .3), ("Seven changes to the list are waiting, each with its evidence.", 1.0, .3), ("A duplicate, four rows that belong under another account for now, and two businesses that have already left.", 1.03, .5)]),
  (dict(view="mk", step="prog", sel="#p-prog"), [("For programmes, the strongest theme in European industrials right now is the spin-off.", 1.0, .3), ("Six accounts share it.", .95, .5)]),
  (dict(view="mk", step="ft", sel="#p-ft"), [("Alex and Sam were briefed on five moves this morning.", 1.0, .3), ("You'll see, right here, who picks them up.", .96, .45), ("That's the week.", .92, .3)])]),
 "alex": ("Alex's Monday brief", [
  (dict(view="am", am="alex", acc="skf", sel="#feed"), [("Morning, Alex.", .95, .4), ("Three moves this week.", .97, .3), ("All three are about companies changing shape.", .94, .5)]),
  (dict(view="am", am="alex", acc="skf", sel="#fc-m-skf"), [("First, SKF.", .93, .35), ("SKF Vertevo lists on 1 December.", 1.0, .3), ("So offer the day-one separation checklist to its IT lead.", .96, .3), ("The email is drafted.", 1.0, .5)]),
  (dict(view="am", am="alex", acc="healthineers", sel="#fc-m-healthineers"), [("Second, Siemens Healthineers.", .93, .35), ("It separates from Siemens in 2027, then carves out diagnostics.", 1.0, .3), ("Get the order right, and the second separation is far easier.", .94, .5)]),
  (dict(view="am", am="alex", acc="schaeffler", sel="#fc-m-schaeffler"), [("Third, Schaeffler.", .93, .35), ("Five sites are closing, and sixteen locations are changing.", 1.0, .3), ("Offer a review of the network contracts tied to those sites.", .96, .3), ("Be respectful: it's a hard programme for them.", .94, .5)]),
  (dict(view="am", am="alex", acc="abb", sel="#feed .holdc"), [("And leave ABB alone for now.", .93, .3), ("China blocked part of its robotics sale, so there's nothing to pitch until the deal takes shape.", 1.0, .3)])]),
 "sam": ("Sam's Monday brief", [
  (dict(view="am", am="sam", acc="akzonobel", sel="#feed"), [("Morning, Sam.", .95, .4), ("Two moves this week, and one company to leave alone.", .97, .5)]),
  (dict(view="am", am="sam", acc="akzonobel", sel="#fc-m-akzonobel"), [("First, AkzoNobel.", .93, .35), ("The Axalta merger is expected to close between late 2026 and early 2027.", 1.02, .3), ("Ask the integration office what must connect on day one.", .96, .5)]),
  (dict(view="am", am="sam", acc="smiths", sel="#fc-m-smiths"), [("Second, Smiths Group.", .93, .35), ("After selling two divisions, its network may still be sized for the old group.", 1.0, .3), ("The guide on right-sizing is ready to send.", .97, .5)]),
  (dict(view="am", am="sam", acc="vesuvius", sel="#feed .holdc"), [("And leave Vesuvius alone for now.", .93, .3), ("Its takeover talks aren't final, so wait until there's a deal.", 1.0, .3)])])}
def trim(a, thr=0.004):
    i = np.where(np.abs(a) > thr)[0]; return a[max(0, i[0]-int(.02*SR)): i[-1]+int(.08*SR)]
if __name__ == "__main__":
    K = Kokoro(os.path.join(KD, "kokoro.onnx"), os.path.join(KD, "voices-v1.0.bin"))
    for vid, (title, segs) in BRIEFS.items():
        buf, t, out = [np.zeros(int(.15*SR))], .15, []
        for tgt, lines in segs:
            s0, caps = t, []
            for txt, spd, gap in lines:
                a, _ = K.create(to_phonemes(K, speak(txt)), voice=VOICE, speed=spd, lang="en-us", is_phonemes=True); a = trim(a)
                a = a/np.sqrt((a**2).mean())*0.08*(10**(1/20) if spd < .96 else 1)
                caps.append(dict(s=round(t, 2), t=txt)); buf += [a, np.zeros(int(gap*SR))]; t += len(a)/SR + gap
            buf.append(np.zeros(int(GAP*SR))); t += GAP
            for k, c in enumerate(caps): c["e"] = caps[k+1]["s"] if k+1 < len(caps) else round(t, 2)
            out.append(dict(tgt, s=round(s0, 2), e=round(t, 2), caps=caps))
        out[-1]["e"] = round(t+.6, 2); buf.append(np.zeros(int(.6*SR))); t += .6
        w = os.path.join(HERE, vid+".wav"); sf.write(w, np.concatenate(buf), SR)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", w, "-af", "highpass=f=80,equalizer=f=4200:t=q:w=1.5:g=1.5,acompressor=threshold=0.12:ratio=2.2:attack=8:release=160,loudnorm=I=-16:TP=-1.5", "-ac", "1", "-b:a", "48k", os.path.join(HERE, vid+".mp3")], check=True)
        os.remove(w); json.dump(dict(title=title, dur=round(t, 2), segs=out), open(os.path.join(HERE, vid+".json"), "w"))
        print(vid, round(t, 1), "s")

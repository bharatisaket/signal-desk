"""Say company names the way the companies say them.
Names are spliced in as IPA phonemes inside the same sentence, so the voice and rhythm stay continuous."""
import re
PRON = {
    "Siemens": "zˈiːmənz",              # German: ZEE-mens
    "Schaeffler": "ʃˈɛflɚ",             # German: SHEF-ler
    "AkzoNobel": "ˈɑksoʊnoʊbˌɛl",       # Dutch: AK-so-no-BEL
    "Stora Enso": "stˈuːɹɑː ˈɛnsoʊ",    # Swedish/Finnish: STOO-ra EN-so
    "Vertevo": "vɛɹtˈeɪvoʊ",            # ver-TAY-vo
    "Axalta": "æksˈæltə",
    "Kymmene": "kˈymːɛnɛ",              # Finnish
    "Wisa": "vˈiːsɑː",
    "Surventis": "sɚvˈɛntɪs",
}
_PAT = re.compile("|".join(re.escape(k) for k in sorted(PRON, key=len, reverse=True)))
def to_phonemes(kokoro, text, lang="en-us"):
    out, pos = [], 0
    for m in _PAT.finditer(text):
        pre = text[pos:m.start()]
        if pre.strip(): out.append(kokoro.tokenizer.phonemize(pre, lang).strip())
        ipa = PRON[m.group()]
        if text[m.end():m.end()+2] in ("'s", "’s"): ipa += "z"; pos = m.end() + 2
        else: pos = m.end()
        out.append(ipa)
    rest = text[pos:]
    if rest.strip(): out.append(kokoro.tokenizer.phonemize(rest, lang).strip())
    res = ""
    for o in out:
        if not o: continue
        res += o if (res == "" or o[0] in ".,;:!?") else " " + o
    return res

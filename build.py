#!/usr/bin/env python3
"""Build the Signal Desk page from the files in data/.
    python3 build.py            -> dist/index.html
Scoring lives here so the policy is in one readable place."""
import json, base64, os, datetime as dt, html
ROOT = os.path.dirname(os.path.abspath(__file__))
J = lambda p: json.load(open(os.path.join(ROOT, p), encoding="utf-8"))
seller, team, policy, accs, mv = J("data/seller.json"), J("data/team.json"), J("data/policy.json"), J("data/accounts.json"), J("data/moves.json")
icp = J("data/icp.json")
E = html.escape
RUN = dt.date(2026, 11, 27)  # the data run date the demo is frozen at

def score(a):
    w = policy["weights"]
    a["prio"] = round(w["fit"] * a["fit"] + w["timing"] * a["timing"] + w["reach"] * a["reach"])
    a["signals"].sort(key=lambda s: s["date"], reverse=True)
    a["latest"] = a["signals"][0]["date"]
    recent_strong = any(s["strength"] == "strong" and (RUN - dt.date.fromisoformat(s["date"])).days <= 90 for s in a["signals"])
    if a.get("hold"): a["stage"] = "hold"
    elif a["prio"] >= 68 and recent_strong: a["stage"] = "act"
    elif a["prio"] >= 60: a["stage"] = "engage"
    else: a["stage"] = "nurture"
    a.setdefault("hold", False)
    return a

A = [score(a) for a in accs["accounts"]]
n = {s: sum(1 for a in A if a["stage"] == s) for s in ("act", "engage", "nurture", "hold")}
moves = mv["moves"]
voice = {}
for vid in ("mk", "alex", "sam"):
    jp, mp = os.path.join(ROOT, "voice", vid + ".json"), os.path.join(ROOT, "voice", vid + ".mp3")
    if os.path.exists(jp) and os.path.exists(mp):
        v = json.load(open(jp)); v["src"] = "data:audio/mpeg;base64," + base64.b64encode(open(mp, "rb").read()).decode(); voice[vid] = v
data = dict(seller=seller, team=team, policy=policy, accounts=A, hygiene=accs["hygiene"], moves=moves, programmes=mv["programmes"], voice=voice)
css = open(os.path.join(ROOT, "src/style.css"), encoding="utf-8").read()
js = open(os.path.join(ROOT, "src/app.js"), encoding="utf-8").read() + "\n" + open(os.path.join(ROOT, "src/flow.js"), encoding="utf-8").read()
mk_names = {m["am"] for m in moves}
repo = team.get("repo_url", "") or (f"https://github.com/{os.environ['GITHUB_REPOSITORY']}" if os.environ.get("GITHUB_REPOSITORY") else "")
film, poster = os.environ.get("FILM_URL", ""), os.environ.get("FILM_POSTER", "")
amopts = "".join(f'<option value="{a["id"]}">{E(a["name"])} · {E(a["patch"])}</option>' for a in team["ams"])
vbtn = lambda vid, label, dur: (f'<button class="btn dark" data-vplay="{vid}"><span class="orb"></span>{label} <small>{dur}</small></button>' if voice else "")
dur = lambda vid: f'{int(voice[vid]["dur"]//60)}:{int(voice[vid]["dur"]%60):02d}' if vid in voice else ""
STEPS = [
 ("Clean the list", f"{len(accs['raw_list'])} rows as handed over", "Finds duplicates, subsidiaries that belong under a parent, and companies being sold.", f"{len(A)} real targets; {len(accs['hygiene'])} changes proposed with evidence.", "The marketer approves each change. Nothing is edited silently.", "list-hygiene"),
 ("Research signals", f"{len(A)} accounts", "Finds dated, public triggers: takeovers, carve-outs, savings plans, new owners.", f"{sum(len(a['signals']) for a in A)} signals, each with a date and a source link.", "Spot-check the sources behind every Act now account.", "signal-research"),
 ("Map to our offers", f"{len(seller['offers'])} offer cards", "Matches each account's situation to the problem an offer solves, in plain words.", "Top offers per account, scored 0–5 with one line of reasoning.", "Product marketing owns the offer cards.", "signal-research"),
 ("Score and rank", "Fit, timing, reach", f"Applies one written policy: {int(policy['weights']['fit']*100)}% fit, {int(policy['weights']['timing']*100)}% timing, {int(policy['weights']['reach']*100)}% reach, plus a hold rule.", f"{n['act']} Act now, {n['engage']} Engage, {n['nurture']} Nurture, {n['hold']} on hold.", "Marketing owns the weights and signs off changes.", "score-and-rank"),
 ("Brief each account manager", "What changed this week", "Turns the top signals into one to three moves per person, with a reason, questions and a draft.", f"{len(moves)} moves for {len(team['ams'])} account managers.", "The account manager decides what to use. Drafts are never sent automatically.", "account-brief"),
 ("Review before anyone sees it", "Every output", "Checks identity, dates, sources and wording; flags anything unsupported.", "Only checked output reaches people.", "A person reads every Act now brief.", "output-review"),
]
steps_html = "".join(f'<div class="step"><span class="sn">{i+1}</span><h3>{E(t)}</h3><p><span class="lab">In</span>{E(inp)}</p><p><span class="lab">What AI does</span>{E(ai)}</p><p><span class="lab">Out</span>{E(out)}</p><p class="hum"><b>Human decides:</b> {E(hum)}</p><span class="skill">.claude/skills/{sk}</span></div>' for i, (t, inp, ai, out, hum, sk) in enumerate(STEPS))
top3 = sorted([a for a in A if a["stage"] == "act"], key=lambda a: -a["prio"])
lead = top3[0]
body = f'''<div class="wrap">
<div class="top"><span class="brand"><i></i>Signal Desk</span><nav class="tabs" aria-label="Views"><button data-v="ov">Overview</button><button data-v="mk">Marketer</button><button data-v="am">Account manager</button></nav><span class="fict">Fictional seller · real public signals</span></div>

<section class="view" id="v-ov">
 <header class="hero"><span class="eyebrow">{E(team["region"])} · {E(team["industry"])} · built with Claude</span><h1>Signal Desk</h1>
 <p class="lede">An agentic system built on Claude. Give it your ICP, your product briefs and your target list; it works through your own GTM tools and gives every account manager one to three moves each Monday, with a person approving every step.</p>
 <p class="disc">{E(seller["disclaimer"])} The seller here, {E(seller["name"])}, sells {E(seller["what"][0].lower()+seller["what"][1:])} Data frozen at the run on {E(team["data_run"])}. No personal data is stored; drafts are addressed to roles, not people.</p>
 <div class="row">{vbtn("mk","Hear the marketer's Monday brief",dur("mk"))}<button class="btn primary" data-v="mk">Open the marketer view</button><button class="btn" data-v="am">Open the account manager view</button>{f'<a class="btn" href="{E(repo)}" target="_blank" rel="noopener">Code and Claude skills ↗</a>' if repo else ''}</div></header>
{f'<figure class="film"><video controls preload="metadata" playsinline {f"poster=\"{E(poster)}\"" if poster else ""} src="{E(film)}"></video><figcaption>The 1:45 film: from a stale list to actionable moves. AI voice; real companies, public sources.</figcaption></figure>' if film else ''}
 <ol class="funnel" aria-label="This week's run">
  <li><b>{len(accs["raw_list"])}</b><span class="fl">rows in</span><span class="fx">the target list as handed over</span></li>
  <li><b>{len(A)}</b><span class="fl">real targets</span><span class="fx">{len(accs["hygiene"])} rows merged or removed, with evidence</span></li>
  <li><b>{len(A)-n["hold"]}</b><span class="fl">ranked</span><span class="fx">{n["hold"]} held: deals still in limbo</span></li>
  <li><b>{n["act"]+n["engage"]}</b><span class="fl">in focus</span><span class="fx">{n["act"]} Act now + {n["engage"]} Engage</span></li>
  <li><b>{len(moves)}</b><span class="fl">moves handed over</span><span class="fx">{" · ".join(f"{a['name'].split(' ')[0]} {sum(1 for m in moves if m['am']==a['id'])}" for a in team["ams"])}</span></li></ol>
 <div class="personas"><button class="persona" data-v="mk"><span class="lab">For the field marketer</span><b>Decide where to focus, approve list changes, pick programmes, see follow-through</b><span class="go">Open the marketer view →</span></button>
 <button class="persona" data-v="am"><span class="lab">For the account manager</span><b>Clear three moves, prepare the conversation, start from a checked draft</b><span class="go">Open the account manager view →</span></button></div>
 <section style="display:flex;flex-direction:column;gap:12px"><h2>The six steps</h2><p class="muted" style="max-width:72ch">Each step is a Claude skill in the repo, run in order by the <code>signal-desk</code> agent. AI does the reading and drafting; a named person makes every decision.</p><div class="steps">{steps_html}</div></section>
 <section style="display:flex;flex-direction:column;gap:12px"><h2>An agent, not a dashboard</h2><p class="muted" style="max-width:74ch">Signal Desk runs inside Claude as an agent. One orchestrator skill reads your inputs, works out which of your tools are connected, runs the six steps in order and stops for a person at every decision. Nothing is sent or written to your CRM without approval.</p>
 <div class="flowpanel" aria-label="How information flows"><div class="flowtop"><div><div class="cap">How information flows · live replay · event <span id="fl-n">1</span> of <span id="fl-tot">6</span></div><div class="acc" id="fl-t">Starting…</div></div>
  <div class="flowbtns"><button type="button" id="fl-play">Pause</button><button type="button" id="fl-next">Next event</button></div></div>
  <div class="flowscroll"><svg class="flowsvg" id="flowsvg" viewBox="0 0 1100 560" role="img" aria-label="Animated diagram: your ICP, product briefs, CRM, Clay, ZoomInfo or Apollo and web search feed the Claude agent, which produces the marketer view, account manager briefs, checked drafts, CRM notes after approval, and follow-through"></svg></div>
  <ol class="flowlog" id="fl-log" aria-live="polite"><li class="ph"><span class="ftag">Log</span><span>Each finished event lands here: what came in, what the agent decided, and where a person approves.</span></li></ol></div>
 <p class="note">Each tool is optional. With nothing connected, the agent runs on web search and the files you attach. In this demo it ran on web search.</p></section>
 <section style="display:flex;flex-direction:column;gap:12px"><h2>Make it yours</h2><p class="muted" style="max-width:74ch">The desk is only as good as what you tell it. Two skills set it up for your industry: <code>icp-setup</code> interviews you or reads your ICP document, and <code>offer-cards</code> turns your product briefs into the offers it matches accounts against. This is the demo's setup.</p>
 <div class="mine"><div class="card"><span class="lab">This demo's ICP · data/icp.json</span><h3>{E(icp["name"])}</h3><p class="small">{E(icp["summary"])}</p>
  <dl class="icpl"><dt>Regions</dt><dd>{E(", ".join(icp["regions"]))}</dd><dt>Industries</dt><dd>{E(", ".join(icp["industries"]))}</dd><dt>Size</dt><dd>{icp["size"]["min_employees"]:,}+ employees, {icp["size"]["min_sites"]}+ sites</dd>
  <dt>Signals</dt><dd>{E(" · ".join(f["type"] for f in icp["fit_signals"]))}</dd><dt>Hold when</dt><dd>{E(" · ".join(icp["hold_conditions"]))}</dd><dt>Not a target</dt><dd>{E(" · ".join(icp["exclusions"]))}</dd><dt>Talk to</dt><dd>{E(" · ".join(icp["buying_roles"]))}</dd></dl></div>
 <div class="card"><span class="lab">Offer cards from product briefs · data/seller.json</span><h3>{E(seller["name"])}</h3><ul class="offl">{"".join(f'<li><b>{E(o["name"])}</b><span>{E(o["does"])}</span><span class="trg">Triggered by: {E(", ".join(o["triggers"]))}</span></li>' for o in seller["offers"])}</ul>
  <p class="note">Drafts may only use each offer's approved claims. Not allowed: {E(", ".join(seller.get("not_allowed",[])).lower())}.</p></div></div></section>
 <section style="display:flex;flex-direction:column;gap:12px"><h2>Guardrails</h2><ul class="guard">
  <li><b>Every fact has a date and a source</b>Click any signal to open where it came from.</li>
  <li><b>It knows when to hold back</b>If a deal is in limbo or takeover talks aren't final, the desk says wait.</li>
  <li><b>Nothing is sent automatically</b>Drafts are checked against content rules and copied by a person.</li>
  <li><b>No personal data</b>Drafts are addressed to roles. No names, emails or phone numbers are stored.</li>
  <li><b>One written scoring policy</b>Weights are visible, versioned and owned by marketing.</li></ul></section>
 <section class="repl"><h2>Run it on your own list</h2><ol>
  <li>Open the repo in Claude Code (the skills in <code>.claude/skills/</code> load automatically), or upload the skill folders to Claude.</li>
  <li>Connect what you have: your CRM, Clay, ZoomInfo or Apollo. None is required.</li>
  <li>Say <em>"Set up Signal Desk for my company."</em> The <code>icp-setup</code> skill asks a few questions or reads your ICP document.</li>
  <li>Drop your product briefs into <code>inputs/product-briefs/</code> and say <em>"Make offer cards."</em></li>
  <li>Say <em>"Run Signal Desk on my list."</em> Approve the changes it proposes at each checkpoint.</li>
  <li>Open the Monday page it builds: <code>dist/index.html</code>.</li></ol>
  <p class="note">Eight Claude skills, one build script, a written scoring policy. MIT licensed.</p></section>
</section>

<section class="view" id="v-mk" hidden>
 <div><div class="mhead"><div><h2>{E(team["region"])} target accounts · {E(team["week"])}</h2><span class="status"><i></i>Up to date · data run {E(team["data_run"])} · next brief {E(team["next_brief"])}</span></div><div class="row">{vbtn("mk","Hear your Monday brief",dur("mk"))}</div></div>
 <p class="oneliner" id="mk-one">This week: <b>{n["act"]+n["engage"]} accounts in focus</b> ({n["act"]} Act now, {n["engage"]} Engage), led by <button class="link" data-open="{lead["id"]}">{E(lead["name"])}</button>. <span class="ai">✦ AI</span></p>
 <div class="band" id="mk-band"><div class="card need"><h3>Needs you</h3><ul class="dl">
  <li id="need-hyg"><button class="link" data-go-step="hyg">Approve <span class="n-hyg"></span> list changes</button></li>
{"".join(f'<li><button class="link" data-open="{a["id"]}">Leave {E(a["name"])} alone for now: {E(a.get("hold_short","see why"))}</button></li>' for a in A if a["stage"]=="hold")}
  <li><button class="link" data-go-step="prog">Choose this month's programme</button></li></ul></div>
  <div class="card"><h3>Waiting on sales <span class="cnt g n-wait"></span></h3><p class="small"><button class="link" data-go-step="ft"><span class="n-wait"></span> of {len(moves)} moves not picked up yet</button>.</p></div>
  <div class="card done"><h3>Handled by the desk ✓</h3><ul class="dl small"><li>Cleaned {len(accs["raw_list"])} rows; proposed {len(accs["hygiene"])} changes</li><li>Researched and scored {len(A)} accounts</li><li>Briefed {len(team["ams"])} account managers on {len(moves)} moves</li><li>Checked every draft against the approved claims</li><li class="muted">Ran as an agent on web search; uses your CRM and Clay when connected</li></ul></div></div></div>
 <div class="stabs" role="tablist"><button data-s="rank" role="tab"><i>1</i>Ranked list</button><button data-s="hyg" role="tab"><i>2</i>List changes <span class="cnt n-hyg"></span></button><button data-s="prog" role="tab"><i>3</i>Programmes</button><button data-s="ft" role="tab"><i>4</i>Follow-through</button></div>
 <div class="panel" data-sp="rank" id="p-rank"><div class="row" style="justify-content:space-between"><div><h3>Ranked list</h3><p class="small muted">Priority = {int(policy["weights"]["fit"]*100)}% fit + {int(policy["weights"]["timing"]*100)}% timing + {int(policy["weights"]["reach"]*100)}% reach. Act now also needs a strong signal in the last 90 days. Click any row for the evidence.</p></div><div class="seg"><button data-mode="table" aria-pressed="true">Table</button><button data-mode="map" aria-pressed="false">Map</button></div></div>
  <div class="row" style="justify-content:space-between"><div class="chips" id="rank-chips"><button data-f="all">All {len(A)}</button><button data-f="act">Act now {n["act"]}</button><button data-f="engage">Engage {n["engage"]}</button><button data-f="nurture">Nurture {n["nurture"]}</button><button data-f="hold">Hold {n["hold"]}</button></div>
  <div class="legend"><span><i style="background:var(--accent)"></i>Fit</span><span><i style="background:color-mix(in srgb,var(--accent) 60%,var(--surface))"></i>Timing</span><span><i style="background:color-mix(in srgb,var(--accent) 30%,var(--surface))"></i>Reach</span></div></div>
  <div class="tbl" id="tblwrap"><table class="rank"><thead><tr><th>#</th><th>Account</th><th>Stage</th><th>Priority</th><th>Score mix</th><th>Latest signal</th><th>Why now</th><th>Owner</th></tr></thead><tbody id="rank-body"></tbody></table></div>
  <div class="map" id="map" hidden></div></div>
 <div class="panel" data-sp="hyg" hidden id="p-hyg"><h3>List changes</h3><p class="small muted">Each change comes with its evidence. Approving updates the list; you can undo.</p><ul class="hyg" id="hyg"></ul></div>
 <div class="panel" data-sp="prog" hidden id="p-prog"><h3>Programmes</h3><p class="small muted">Each programme groups accounts that share a situation, so one piece of work serves several account managers.</p><div class="progs" id="progs"></div></div>
 <div class="panel" data-sp="ft" hidden id="p-ft"><h3>Sales follow-through</h3><p class="small muted" id="ft-sum"></p><div class="tbl" id="ft"></div><p class="note">Outcomes come from the account manager's Done button. In production this would write a note to the CRM.</p></div>
</section>

<section class="view" id="v-am" hidden>
 <div class="amhead"><div><h2>Monday brief · {E(team["week"])}</h2><div class="row small" style="margin-top:6px"><label for="am-sel" class="muted">Viewing as</label><select id="am-sel">{amopts}</select><span class="muted" id="am-left"></span></div></div><div class="row">{vbtn("am","Hear your brief","about 1 min") if voice else ""}</div></div>
 <p class="howto"><b>Start with your moves</b> (top of the feed). Press <b>Done</b> and say what happened. Click any card to see the brief, the evidence and a checked draft on the right.</p>
 <div class="ws"><ul class="feed" id="feed"></ul><aside class="panel brief" id="am-brief" aria-live="polite"></aside></div>
</section>
<footer>Signal Desk · concept by {E(team.get("author","Saket Bharati"))}, made with Claude. Company names and trademarks belong to their owners; no affiliation or endorsement is implied. {E(seller["disclaimer"])} Signals are summaries of the linked public reports as of {E(team["data_run"])}; check the source before acting.</footer>
</div>
<div class="modal" id="modal" hidden role="dialog" aria-modal="true" aria-label="Account brief"><div class="sheet"><button class="x" aria-label="Close">×</button><div id="modal-body" style="display:flex;flex-direction:column;gap:12px"></div></div></div>
<div class="player" id="player" hidden aria-live="polite"><span class="orb"></span><div><div class="pt"></div><div class="cap"></div></div><div class="row"><button id="vpause">Pause</button><button id="vstop">Stop</button></div><div class="bar"><i></i></div></div>'''
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Signal Desk</title><meta name="description" content="From a static target-account list to ranked accounts and weekly account-manager moves.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>{css}</style></head><body>{body}
<script>window.DESK={json.dumps(data, ensure_ascii=False)};</script><script>{js}</script></body></html>'''
os.makedirs(os.path.join(ROOT, "dist"), exist_ok=True)
open(os.path.join(ROOT, "dist/index.html"), "w", encoding="utf-8").write(page)
print("dist/index.html", len(page)//1024, "KB ·", {k: v for k, v in n.items()}, "· voice:", list(voice))

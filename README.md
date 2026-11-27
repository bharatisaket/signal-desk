# Signal Desk

**Turn your target list into actionable moves: a ranked plan and a Monday brief for every account manager, with a person approving every step.**

Most B2B teams have a target-account list. Few turn it into action: the list goes out, and nobody knows *why this account, why now, who to talk to, or what to say*. Signal Desk is a small, transparent system that closes that gap. It is built with Claude skills and runs on public information.

> **Demo data:** the seller, **Halvane Networks**, is a fictional enterprise-networking provider (SD-WAN, SASE, site connectivity). The 12 target companies are real European industrial and manufacturing companies, and every signal about them is a dated summary of a public source linked in the data. Nothing here is investment advice or a claim about any company beyond its sources. No personal data is stored: drafts are addressed to roles, not people.

![Signal Desk](assets/cover.jpg)

**Watch the 90-second film:** [`assets/signal-desk-film.mp4`](assets/signal-desk-film.mp4) (captions in [`assets/signal-desk-film.srt`](assets/signal-desk-film.srt))

## Publish it as a website (GitHub Pages)

1. Create an empty public repository on GitHub, for example `signal-desk`, and push this folder to its `main` branch.
2. In the repository, open **Settings → Pages** and set **Source** to **GitHub Actions**.
3. The included workflow (`.github/workflows/pages.yml`) builds the page, adds the film, and publishes it at `https://<your-username>.github.io/signal-desk/`. It republishes on every push.

## What it does

| Step | What AI does | What a person decides | Skill |
|---|---|---|---|
| 1. Clean the list | Finds duplicates, subsidiaries, companies sold or being sold | Approves each change | `list-hygiene` |
| 2. Research signals | Finds dated public triggers: spin-offs, mergers, division sales, site closures | Spot-checks sources | `signal-research` |
| 3. Map to offers | Matches each situation to the problem an offer solves | Owns the offer cards | `signal-research` |
| 4. Score and rank | Applies one written policy, plus hold rules | Owns the weights | `score-and-rank` |
| 5. Brief account managers | One to three moves each, with questions and a draft | Decides what to use; nothing is sent automatically | `account-brief` |
| 6. Review | Checks identity, dates, sources, wording, personal data | Reads every Act now brief | `output-review` |

The `signal-desk` skill runs all six in order, as an agent.

The page has three views:
- **Overview**: the method.
- **Marketer**: a ranked list and a fit × timing map, list changes to approve, programmes, and follow-through.
- **Account manager**: moves, evidence, opening questions and a checked draft email.

Optional spoken Monday briefs walk through each view.

## Quick start

```bash
git clone https://github.com/<you>/signal-desk && cd signal-desk
python3 build.py            # builds dist/index.html from data/
open dist/index.html        # or just double-click it
```

No dependencies beyond Python 3.9+. The page is a single self-contained HTML file.

## An agentic system, set up for your industry

Signal Desk runs inside Claude as an agent. The `signal-desk` skill reads three inputs, checks which of your GTM tools are connected, runs the six steps in order, and stops for a person at every decision.

| You give it | Where | Skill that sets it up |
|---|---|---|
| Your **ICP**: regions, industries, size, the events that create a need, exclusions, hold conditions, buying roles | `data/icp.json` | `icp-setup` interviews you or reads your ICP document |
| Your **product briefs** | `inputs/product-briefs/` → `data/seller.json` | `offer-cards` turns them into offers with triggers, pain and approved claims |
| Your **target list** | CRM connector, an attached file, or `data/accounts.json` | `signal-desk` imports it |

**Tools it uses when connected** (all optional; web search is the fallback). Details in [docs/connectors.md](docs/connectors.md).
- **Salesforce or HubSpot:** list and owners, read only. Writes only with your approval.
- **Clay:** enrichment from 150+ providers, plus its research agent.
- **ZoomInfo or Apollo:** company data, news and intent.
- **Web search:** company announcements, exchange notices and news.

### Run it

1. Open this folder in **Claude Code** (the skills in `.claude/skills/` load automatically). On **claude.ai**, zip each skill folder and upload it under *Settings → Capabilities → Skills*.
2. Connect what you have: CRM, Clay, ZoomInfo or Apollo.
3. Say **"Set up Signal Desk for my company."** `icp-setup` writes `data/icp.json`.
4. Drop your product briefs into `inputs/product-briefs/` and say **"Make offer cards."**
5. Say **"Run Signal Desk on my list."** Approve the list changes, the Act now accounts and the drafts at each checkpoint.
6. Open the Monday page: `dist/index.html`. To rebuild by hand: `python3 build.py`.

Change behaviour in `data/policy.json` (weights, thresholds, hold rule), not in prompts.

## Repo layout

```
data/
  seller.json        your offers and the triggers/pain each one answers
  team.json          marketer, account managers, week
  policy.json        scoring weights, stages, hold rule
  accounts.json      raw list, hygiene changes, researched accounts (generated by make_accounts.py in the demo)
  moves.json         this week's moves, drafts and programmes
.claude/skills/      eight Claude skills: signal-desk (the agent), icp-setup, offer-cards, and one per step
inputs/product-briefs/  drop your product briefs here (two fictional examples included)
data/icp.json        your ideal customer profile
src/                 page CSS and JS
build.py             scores accounts and builds dist/index.html
voice/gen_voice.py   optional spoken briefs (Kokoro, open-weight, runs locally)
docs/data-format.md  field-by-field reference
```

## Guardrails

- **Every fact has a date and a source.** Click any signal to open it.
- **It knows when to hold back.** If a deal is in limbo or takeover talks aren't final, the desk says wait.
- **Nothing is sent automatically.** Drafts are checked against content rules and copied by a person.
- **No personal data.** Roles, not names. No emails or phone numbers.
- **One visible policy.** Weights and thresholds are versioned in `data/policy.json`.

## Where it sits in a GTM stack

It reads from the CRM, enrichment, news and filings, and any intent tools you already own. It hands off to people working in email, sales engagement, the CRM and events. It does not replace any of them. It answers one question: *which accounts, why this week, what's the first move, and did it happen?*

## Credits and licences

Concept by Saket Bharati, made with Claude.

- **Code, skills, data and page:** MIT licence (see [LICENSE](LICENSE)).
- **Voice** (film and spoken briefs): AI-generated with [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) (Apache-2.0).
- **Music** in the film: original, rendered with the FluidR3_GM General MIDI soundfont (MIT).
- **Fonts:** Bricolage Grotesque, IBM Plex Sans and Mono, Lora and Inter, all under the SIL Open Font License; the page loads them from Google Fonts.
- **Companies and sources:** company names and trademarks belong to their owners; no affiliation with or endorsement by any company is implied. Each signal is a short summary of the public report linked beside it, as of 27 Nov 2026. Read the source before acting on it.
- **Halvane Networks** is fictional.

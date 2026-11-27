---
name: signal-desk
description: Run Signal Desk end to end as an agent - read the ICP, offer cards and target list, use whatever GTM tools are connected (CRM, Clay, ZoomInfo, Apollo, web search), run list-hygiene, signal-research, score-and-rank, account-brief and output-review in order, stop for human approval at each checkpoint, and build the page. Use when someone says "run Signal Desk", "this week's brief", or hands over a target account list.
---

# Signal Desk: the agent

You are running a weekly, human-supervised agent for a B2B field marketer. AI does the reading, research and drafting; a named person makes every decision. Nothing is sent, published or written to a CRM without explicit approval in the conversation.

## 0. Check the setup
| needed | where | if missing |
|---|---|---|
| ICP | `data/icp.json` | run `icp-setup` |
| Offer cards | `data/seller.json` → `offers` | run `offer-cards` on the product briefs |
| Team | `data/team.json` (marketer, account managers, patches) | ask the marketer |
| Target list | CRM connector, an attached file, or `raw_list` in `data/accounts.json` | ask for it |

## 1. Discover the tools you can use
Check which connectors are available in this session and pick the best route for each job. Prefer the customer's own systems; fall back to web search. Say in one line which tools you used.

| job | first choice | then | fallback |
|---|---|---|---|
| Import the target list and owners | Salesforce or HubSpot connector (read only) | file the marketer attaches | `raw_list` |
| Company identity, size, sites | Clay (enrichment, 150+ providers) | ZoomInfo or Apollo | web search, company site |
| Dated signals and news | Clay research agent, ZoomInfo scoops | web search | — |
| Stock-exchange and filings | web search (company investor pages, exchange notices) | — | — |
| Buying roles | Clay, ZoomInfo or Apollo, **roles only** | — | ICP `buying_roles` |
| Hand-off | drafts in the page for a person to copy | CRM task or note **only if the marketer approves** | — |

Never store names, emails or phone numbers in the repo, even when a connector returns them. Watch credit usage on paid connectors (Clay, ZoomInfo) and tell the marketer before a large run.

## 2. Run the steps, with checkpoints
1. `list-hygiene` → **checkpoint:** the marketer approves or rejects each change.
2. `signal-research` → no checkpoint, but every signal needs a date and a source.
3. `score-and-rank` → **checkpoint:** show the Act now and Hold accounts with reasons; the marketer can override.
4. `account-brief` → drafts for one to three moves per account manager.
5. `output-review` → **checkpoint:** blocks or fixes anything unsupported; a person reads every Act now brief.
6. `python3 build.py` and open `dist/index.html`.

## 3. Report
Five lines: rows in → real targets → ranked → in focus → moves handed over; which tools were used; what needs a decision; anything held and why.

## Feedback loop
When account managers report outcomes (meeting, reply, no reply, not now), record them against the move. Before the next run, read them: angles that book meetings rise; accounts with "not now" cool down for a quarter.

---
name: signal-research
description: Research dated, public "why now" signals for each target account (takeovers, carve-outs, demergers, new owners, savings programmes, guidance cuts, bolt-on acquisitions) and map each account to the seller's offers. Use after list hygiene, or when someone asks why an account matters this week.
---

# Signal research and offer mapping

## Input
- Cleaned accounts in `data/accounts.json` → `accounts[]` (id, name, sector, am).
- Offers in `data/seller.json` → `offers[]`, each with `triggers` and `pain`.
- The ICP in `data/icp.json` → `fit_signals` (what to look for) and `hold_conditions`.

## Tools
Use the best connected source: Clay's research agent or ZoomInfo scoops for news, then web search for primary sources (company announcements, stock-exchange notices). Always record the primary source when you can find it. Watch paid-connector credits.

## Find signals
For each account, search for events in roughly the last 6–9 months that change how the company runs its business:
- **Deal**: takeover agreed or completed, take-private, acquisition, bolt-on, disposal, demerger, carve-out.
- **Cost**: savings programme, restructuring, guidance cut.
- **Ownership or leadership**: new owner, new parent, finance-leadership change (record the **role**, never the person's name).
- **Regulatory or offer-period status**: takeover talks that aren't final, or a deal that is blocked or being renegotiated, mean the company should be **held**, not pitched.

Prefer primary sources (company announcements, stock-exchange notices), then reputable financial news. Record each signal as:
```json
{"date":"YYYY-MM-DD","type":"Deal|Cost|Owner","strength":"strong|moderate","text":"one factual sentence","src":"https://…","src_t":"Publisher"}
```
- `strength: strong` = a decided, dated event (deal agreed, programme announced). `moderate` = progress or confirmation of an earlier event.
- The `text` must say only what the source says. No forecasts, no adjectives.

## Map to offers
For each account, score the top 2–3 offers from 0 to 5 with one line of reasoning in plain words: which of the account's situations matches which offer's `pain`.

## Write
- `signals[]`, `offers[]`, `why_now` (one or two sentences a salesperson could say out loud), `talk[]` (2–3 open questions), `way_in` (the **role** to approach and how).
- Set `hold: true` with `hold_why` when a hold condition applies (see `data/policy.json` → `hold_rule`).

## Then
Run `score-and-rank`.

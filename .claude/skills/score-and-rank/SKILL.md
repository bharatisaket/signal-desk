---
name: score-and-rank
description: Score researched target accounts on fit, timing and reach using the written policy in data/policy.json, apply hold rules, assign stages (Act now, Engage, Nurture, Hold) and explain every score. Use after signal research, or when the marketer asks to change weights or re-rank.
---

# Score and rank

The policy is data, not prompt: `data/policy.json` holds the weights, stage thresholds, hold rule and signal half-life. Change behaviour there.

## Score each account (0–100)
- **fit** – first, does the account match the ICP (`data/icp.json`: region, industry, size, not excluded)? If not, cap fit at 40. Then, how closely its situation matches the problem an offer solves. Anchor on the best offer score: 5 → 85–95, 4 → 70–84, 3 → 55–69, 2 or less → below 55.
- **timing** – how recent and strong the best signal is. Start from 95 for a strong signal this week; halve the weight every `signal_half_life_days`. Upcoming dated milestones (completion, effective date) keep timing high.
- **reach** – is there a realistic route in: a natural first conversation, a role that clearly owns the problem, a public agenda. Very large companies with in-house builds score low.

Write the three numbers into the account; where a score is not obvious, add one sentence of reasoning in `score_notes`.

## Stages
`build.py` computes `priority = Σ weight × score` and the stage, so a person can audit it:
- **Hold** – any ICP `hold_conditions` (e.g. live takeover offer period, formal tender). Overrides everything.
- **Act now** – priority ≥ 68 **and** a strong signal in the last 90 days.
- **Engage** – priority ≥ 60.
- **Nurture** – everything else.

## Rules
- Never let a high score override a hold.
- Do not invent precision: scores are judgement, anchored by the rubric above, and the reasoning must be visible.
- If the marketer changes weights, re-run `python3 build.py` and report which accounts changed stage.

## Then
Run `account-brief` for every account in Act now and the top of Engage.

# Data format

## data/seller.json
| field | meaning |
|---|---|
| `name`, `what`, `region` | who is selling, what, where |
| `disclaimer` | shown on the page; say if anything is fictional |
| `offers[]` | `id`, `name`, `does`, `triggers[]` (events that create the need), `pain` (the problem, in the buyer's words) |

## data/team.json
`marketer`, `ams[]` (`id`, `name`, `patch`), `week`, `data_run`, `next_brief`, optional `repo_url`, `author`.

## data/policy.json
`weights` (fit, timing, reach; sum to 1), `stages[]` (documentation of the rules `build.py` applies), `hold_rule`, `signal_half_life_days`, `definitions`.

## data/accounts.json
- `raw_list[]`: rows as handed over.
- `hygiene[]`: `{row, action: "merge"|"drop", into?, why, src}`.
- `accounts[]`:

| field | meaning |
|---|---|
| `id`, `name`, `sector`, `am` | identity and owner |
| `fit`, `timing`, `reach` | 0–100 scores (see the score-and-rank skill) |
| `signals[]` | `{date, type, strength: strong|moderate, text, src, src_t}` |
| `offers[]` | `{id, score 0–5, why}` |
| `why_now` | one or two sentences a person could say out loud |
| `talk[]` | opening questions |
| `way_in` | the role to approach, and how |
| `hold`, `hold_why` | optional; a hold overrides every score |

`build.py` adds `prio`, `stage` and `latest`.

## data/moves.json
- `moves[]`: `{id, acc, am, n, title, why, draft: {to, subject, body}}`.
- `programmes[]`: `{id, name, what, covers[], offer}`.

## voice/*.json (optional)
`{title, dur, segs: [{s, e, view, step?, am?, acc?, sel, caps: [{s, e, t}]}]}`. Each segment switches the page view and highlights the element matching `sel` while that part plays.

## data/icp.json
`name`, `summary`, `regions[]`, `industries[]`, `size` (`min_employees`, `min_sites`, `note`), `fit_signals[]` (`type`, `strength`, `why`), `exclusions[]`, `hold_conditions[]`, `buying_roles[]` (roles only). Written by the `icp-setup` skill.

## Offer cards (in data/seller.json)
Each offer also has `approved_claims[]`; the seller has `not_allowed[]`. Written by the `offer-cards` skill from `inputs/product-briefs/`.

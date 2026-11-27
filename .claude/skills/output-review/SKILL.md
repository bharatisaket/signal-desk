---
name: output-review
description: Independently review every account record, move and draft email before people see them - check identity, dates, sources, holds, wording and personal data - and block or fix anything unsupported. Use as the last step of a Signal Desk run, or whenever output is about to be shared.
---

# Output review

Act as a sceptical reviewer who did not write the output. Read `data/accounts.json` and `data/moves.json`.

## Check every account
1. **Identity** – the signals are about this company, not a namesake or a subsidiary listed elsewhere.
2. **Dates and sources** – every signal has a date and a working public source, and the `text` says no more than the source does. Re-open the source for every Act now account.
3. **Freshness** – nothing presented as current that has since changed (deal completed, offer lapsed, programme cancelled). Search for anything newer than the latest signal.
4. **Holds** – live offer periods or other hold conditions are marked `hold: true`.

## Check every move and draft
- Not on a held account; belongs to the right account manager.
- Addressed to a role; placeholders only; no names, emails or phone numbers.
- One clear ask; under 160 words.
- Every product claim appears in that offer's `approved_claims`; nothing from `not_allowed`.

## Output
A short review log: each issue, the record, the fix made or the reason it was blocked. Fix what can be fixed from the sources; block what cannot. Then run `python3 build.py`.

A person still reads every Act now brief before it reaches sales.

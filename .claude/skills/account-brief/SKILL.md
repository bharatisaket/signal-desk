---
name: account-brief
description: Turn this week's ranked accounts into one to three concrete moves per account manager, each with a reason, opening questions and a short draft email addressed to a role, ready for human review. Use on Monday mornings after scoring, or when an account manager asks what to do this week.
---

# Account-manager brief

## Pick the moves
- One to three moves per account manager, from their own accounts only (`am` field).
- Prefer Act now, then the strongest Engage accounts with an upcoming dated milestone.
- Never pick a held account. Mention holds separately as "leave alone, and why".

## Write each move (`data/moves.json`)
```json
{"id":"m-<acc>","acc":"<acc id>","am":"<am id>","n":1,
 "title":"Verb + what + to whom (a role)",
 "why":"One sentence: the dated signal and why it creates a need",
 "draft":{"to":"<Role>, <Company>","subject":"…","body":"…"}}
```

## Draft emails
- Addressed to a **role**. Use `[first name]` and `[your name]` placeholders; the person fills them in.
- Under 160 words. Open with the account's own news, name the likely problem in their terms, offer something useful (a checklist, a short guide, a conversation), and make **one** clear ask.
- Only claims the evidence supports, plus the offer's `approved_claims` from `data/seller.json`. Nothing in `not_allowed`. No "best in class", no guarantees, no invented customer stories.
- Address the draft to one of the ICP `buying_roles`.
- Never include personal contact data.

## Programmes
Group accounts that share a situation (e.g. new private-equity owners, carve-outs, serial acquirers) into `programmes[]` so one piece of marketing serves several account managers.

## Then
Run `output-review` before anyone sees the brief.

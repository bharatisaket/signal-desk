---
name: offer-cards
description: Turn product or solution briefs (Markdown, PDF, Word, decks, web pages) into Signal Desk offer cards - what each offer does, the events that create the need, the problem in the buyer's words, approved claims and claims that are not allowed. Use when someone shares product briefs, a portfolio deck or a product page, or asks Signal Desk to "plug in" their products.
---

# Offer cards from product briefs

Account matching, talking points and drafts are only as good as the offer cards. This skill makes them from the seller's own material, so Claude never invents what the product does.

## Input
- Files in `inputs/product-briefs/`, attachments in the conversation, or pages the marketer points to.
- `data/icp.json` (to phrase the pain for the right buyer).

## For each product or solution, extract
| field | rule |
|---|---|
| `id`, `name` | short id; the product's real name |
| `does` | one sentence, plain words, no slogans |
| `triggers[]` | events that create the need, matching the ICP's `fit_signals` where possible |
| `pain` | the problem **in the buyer's words**, one sentence |
| `approved_claims[]` | only claims the brief supports, quoted or closely paraphrased |

Also collect `not_allowed[]` for the whole seller (for example customer names, guarantees, prices) from the briefs or from the marketer.

## Rules
- Never add a capability, customer name, number or certification that is not in the briefs.
- If a brief is vague about when the need appears, ask the marketer one question rather than guessing.
- Keep three to seven offers. Merge near-duplicates; say which.

## Write
Update `offers[]` and `not_allowed[]` in `data/seller.json`, show the marketer a one-line summary per offer, and ask for approval. Product marketing owns these cards.

## Then
Run `signal-desk`.

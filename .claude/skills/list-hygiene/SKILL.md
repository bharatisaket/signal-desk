---
name: list-hygiene
description: Clean a raw target-account list before any research or scoring. Finds duplicates, subsidiaries that belong under a parent row, companies that have been sold or acquired, and rows outside the region, and proposes each change with dated public evidence for a person to approve. Use when someone hands over a target account list, TML or ABM list.
---

# List hygiene

The target list is usually wrong in ways nobody notices. Clean it first, because every later step inherits its mistakes.

## Input
- The target list: from a connected CRM (Salesforce or HubSpot, read only), a file the marketer attaches, or `raw_list` in `data/accounts.json`. Keep company names only.
- `data/icp.json`: regions, size and exclusions.

## Tools
Check identity and corporate structure with Clay, ZoomInfo or Apollo when connected; otherwise company websites, exchange notices and reputable news via web search.

## What to check, row by row
1. **Duplicates** – the same legal group listed twice (e.g. "Mitie" and "Mitie Group plc").
2. **Belongs under a parent** – a subsidiary, brand or division that should be worked through its parent (e.g. a brand being retired, a business that is still part of a group until a demerger completes).
3. **Bought or being bought** – the row's company has been acquired, or agreed to be, by another company. If the acquirer is on the list, merge into it; if not, flag the new owner.
4. **Being sold** – a division in a sale process: drop it for now and note who to follow.
5. **Out of region** – headquartered and run outside the target region, with no regional decision maker.
6. **Not a real target** – a partner, a competitor, a different company with a similar name, or anything in the ICP `exclusions`.

## Rules
- Every proposed change needs **one dated public source** (company announcement, stock-exchange notice, reputable news). No source, no change.
- Propose, never apply. Write each change to `hygiene` as `{row, action: merge|drop, into?, why, src}`.
- Do not store personal data. Company facts only.
- If identity is ambiguous (several companies match the name), do **not** guess: flag it for a person.

## Output
- `hygiene[]` in `data/accounts.json`.
- A one-line summary for the marketer: "N rows in, M real targets, K changes proposed."

## Then
Run `signal-research` on the cleaned accounts.

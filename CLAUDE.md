# Signal Desk: project rules

- Entry point: the `signal-desk` skill (the agent). Setup: `icp-setup` (data/icp.json), `offer-cards` (inputs/product-briefs → data/seller.json). Steps: list-hygiene → signal-research → score-and-rank → account-brief → output-review.
- Use connected tools (CRM read-only, Clay, ZoomInfo, Apollo) when available; web search otherwise. Never write to a CRM without explicit approval.
- Policy lives in `data/policy.json`, the ICP in `data/icp.json` and offers in `data/seller.json`. Change behaviour there, not in skills.
- Every signal needs a date and a public source; the text says no more than the source.
- Never store personal data: roles, not names; no emails or phone numbers.
- Nothing is sent or published, and nothing is written to a CRM without explicit approval. All output is a proposal for human review.
- After any data change, run `python3 build.py` and open `dist/index.html`.

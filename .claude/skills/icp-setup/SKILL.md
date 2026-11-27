---
name: icp-setup
description: Set up or change the ideal customer profile (ICP) that Signal Desk uses to judge fit - regions, industries, size, the events that create a need, exclusions, hold conditions and buying roles - by interviewing the marketer or reading their existing ICP documents. Use when someone first sets up Signal Desk, says "use my ICP", or wants to retarget it to another industry or region.
---

# ICP setup

The ICP decides what "good fit" means. Every later step reads `data/icp.json`, so getting this right is what makes the desk work for your industry.

## Start from what exists
1. Look for an ICP the marketer already has: files they attach, documents in `inputs/`, or a connected drive or CRM (for example ideal-customer fields in HubSpot or Salesforce). Read it before asking anything.
2. If a connected CRM is available, look at closed-won accounts to suggest patterns (industry, size, region). Present them as suggestions; the marketer decides.

## Ask only what is missing (one round, at most five questions)
- **Where and who:** regions; industries; company size (employees, sites, revenue).
- **Why they buy:** which events create the need for your offers (for example a spin-off, a merger, a new site, a cost programme, a leadership change).
- **Who is not a target:** competitors, partners, segments you don't serve.
- **When to hold back:** situations where outreach would hurt, such as an offer period, a formal tender or a crisis.
- **Who you talk to:** the buying roles (roles only, never names).

## Write `data/icp.json`
```json
{"name":"…","summary":"one sentence","regions":[],"industries":[],
 "size":{"min_employees":0,"min_sites":0,"note":""},
 "fit_signals":[{"type":"…","strength":"strong|moderate","why":"…"}],
 "exclusions":[],"hold_conditions":[],"buying_roles":[]}
```
Show the marketer a five-line summary and ask them to confirm before saving. If they change their mind later, re-run `score-and-rank` and say which accounts changed stage.

## Then
If there are no offer cards yet, run `offer-cards`. Otherwise run `signal-desk`.

"""Source of truth for the demo account data. Run from the repo root to regenerate data/accounts.json.
Every signal is a public, dated fact with its source. No named individuals."""
import json
AJ = "https://www.ajbell.co.uk/news/articles/"
AKZO = "https://www.akzonobel.com/en/merger-information"
raw_list = [  # the target list as handed over, before cleaning
 "AkzoNobel N.V.", "Akzo Nobel", "Axalta Coating Systems", "SKF", "SKF Automotive", "Schaeffler AG",
 "Siemens Healthineers", "Siemens Healthineers Diagnostics", "Continental AG", "ContiTech", "BASF SE", "BASF Coatings",
 "UPM-Kymmene", "UPM Plywood", "ABB Ltd", "Airbus SE", "Stora Enso", "Smiths Group plc", "Vesuvius plc"]
hygiene = [
 {"row": "Akzo Nobel", "action": "merge", "into": "akzonobel", "why": "Duplicate of AkzoNobel N.V."},
 {"row": "Axalta Coating Systems", "action": "merge", "into": "akzonobel", "why": "Merging with AkzoNobel; shareholders approved on 5 Aug 2026. Work it as one account.", "src": AKZO},
 {"row": "SKF Automotive", "action": "merge", "into": "skf", "why": "Being spun off as SKF Vertevo, listing on 1 Dec 2026. Track under SKF until then, then split the row.", "src": "https://macaubusiness.com/record-date-for-distribution-of-skf-vertevo-and-publication-of-listing-prospectus/"},
 {"row": "Siemens Healthineers Diagnostics", "action": "merge", "into": "healthineers", "why": "Still part of Healthineers; a carve-out as Olyrian Diagnostics is planned by mid-2028.", "src": "https://www.mddionline.com/ivd/siemens-healthineers-enters-new-era-with-name-change-and-olyrian-diagnostics-spinoff"},
 {"row": "ContiTech", "action": "merge", "into": "continental", "why": "Being sold to a Lone Star Funds affiliate; until the deal closes, the conversation is with Continental.", "src": "https://www.just-auto.com/newsletters/continental-to-sell-contitech-business-to-lone-star-affiliate-for-e4bn"},
 {"row": "BASF Coatings", "action": "drop", "why": "Sold: now Surventis, controlled by Carlyle since 30 Jun 2026 (BASF keeps 40%). Research Surventis as a new account instead.", "src": "https://www.basf.com/global/en/media/news-releases/2026/07/p-26-113"},
 {"row": "UPM Plywood", "action": "drop", "why": "Demerged as Wisa Group, listed separately on Nasdaq Helsinki since 2 Nov 2026. Research Wisa as a new account instead.", "src": "https://www.marketscreener.com/news/wisa-group-to-begin-trading-on-nasdaq-helsinki-after-upm-kymmene-demerger-ce785fd8dc89fe20"},
]
A = []
def acc(**k): A.append(k)
acc(id="skf", name="SKF", sector="Bearings and industrial components · Sweden", am="alex", fit=90, timing=95, reach=60,
 why_now="Its automotive business lists as a separate company, SKF Vertevo, on 1 Dec 2026. A new listed company needs its own network, internet and security, usually while it still leans on the parent.",
 signals=[dict(date="2026-11-10", type="Spin-off", strength="strong", text="Record date for distributing SKF Vertevo shares set for 27 Nov 2026; first day of trading on Nasdaq Stockholm on 1 Dec 2026.", src="https://macaubusiness.com/record-date-for-distribution-of-skf-vertevo-and-publication-of-listing-prospectus/", src_t="SKF release via Macau Business"),
          dict(date="2026-02-26", type="Spin-off", strength="moderate", text="Names the future stand-alone automotive company SKF Vertevo; listing planned on Nasdaq Stockholm in Q4 2026.", src="https://www.automotiveworld.com/news/skf-names-automotive-spin-off-skf-vertevo/", src_t="Automotive World")],
 offers=[dict(id="separate", score=5, why="A listed spin-off that must stand its network up alone."), dict(id="secure", score=4, why="New company, new security edge for plants and users."), dict(id="sites", score=2, why="Plant footprint largely unchanged on day one.")],
 talk=["Which network services does SKF Vertevo still take from SKF after listing, and until when?", "What has to be separated first: internet, WAN or security?", "How many plants need to move without production downtime?"],
 way_in="Head of IT infrastructure or the separation office. Lead with the transitional-services exit, not with technology.")
acc(id="healthineers", name="Siemens Healthineers", sector="Medical technology · Germany", am="alex", fit=88, timing=80, reach=50,
 why_now="Two separations in a row: full independence from Siemens in 2027 (as 'Healthineers'), then a carve-out of diagnostics as Olyrian Diagnostics by mid-2028.",
 signals=[dict(date="2026-11-05", type="Spin-off", strength="strong", text="Will drop 'Siemens' and become Healthineers on full separation from Siemens in 2027; the diagnostics business is to be spun off as Olyrian Diagnostics by mid-2028, with the carve-out already started.", src="https://www.mddionline.com/ivd/siemens-healthineers-enters-new-era-with-name-change-and-olyrian-diagnostics-spinoff", src_t="MD+DI")],
 offers=[dict(id="separate", score=5, why="Two separations to plan: from Siemens, then diagnostics."), dict(id="secure", score=4, why="Regulated environment; one security edge simplifies both moves.")],
 talk=["How much of today's network still runs on Siemens services?", "Will diagnostics be separated on a network built for it from the start, or carved out later?"],
 way_in="Infrastructure or separation programme leadership. Offer a sequencing view across both separations.")
acc(id="schaeffler", name="Schaeffler", sector="Automotive and industrial components · Germany", am="alex", fit=70, timing=88, reach=55,
 why_now="On 3 Nov 2026 it announced five European site closures and changes at 16 locations through 2028. Network circuits and contracts often outlive the sites they served.",
 signals=[dict(date="2026-11-03", type="Footprint", strength="strong", text="Restructuring affects 16 locations in Germany, Belgium, France and Slovakia; five sites close (four in Germany, one in Belgium); 3,460 jobs; implementation through 2028 and about €300m of savings by 2030.", src="https://www.bearing-news.com/schaeffler-to-cut-3460-jobs-and-close-five-european-plants/", src_t="Bearing News")],
 offers=[dict(id="optimise", score=4, why="A savings programme with network contracts in scope."), dict(id="sites", score=4, why="Sites closing and others changing capacity.")],
 talk=["When a site closes, who makes sure its circuits and contracts end with it?", "Which remaining sites take on more production, and is their connectivity ready?"],
 way_in="IT infrastructure or procurement for the restructuring programme. Be respectful: this is a difficult programme for the company.")
acc(id="akzonobel", name="AkzoNobel", sector="Paints and coatings · Netherlands", am="sam", fit=88, timing=72, reach=55,
 why_now="Merging with Axalta into a new coatings group (proposed name Axanzo), expected to close in late 2026 to early 2027. Two companies' sites and networks must work as one from day one.",
 signals=[dict(date="2026-10-16", type="Merger", strength="moderate", text="Calls a second extraordinary general meeting for 30 Nov 2026; the merger is expected to close in late 2026 to early 2027.", src=AKZO, src_t="AkzoNobel merger information"),
          dict(date="2026-08-05", type="Merger", strength="strong", text="Shareholders vote in favour of the merger of equals with Axalta.", src=AKZO, src_t="AkzoNobel merger information")],
 offers=[dict(id="integrate", score=5, why="Two global networks joined on day one."), dict(id="secure", score=4, why="One security policy across both companies.")],
 talk=["What has to talk to what on day one between AkzoNobel and Axalta sites?", "Whose network and security standards will the combined company adopt?"],
 way_in="Integration management office or infrastructure lead. Time it around completion.")
acc(id="continental", name="Continental", sector="Tyres and automotive · Germany", am="alex", fit=80, timing=62, reach=50,
 why_now="Agreed in July 2026 to sell ContiTech, a business of about 22,000 people, to a Lone Star Funds affiliate for €4bn. A division leaving takes its share of the network with it.",
 signals=[dict(date="2026-07-06", type="Division sale", strength="strong", text="Agrees to sell ContiTech to an affiliate of Lone Star Funds for €4bn plus up to €250m in performance-linked payments; subject to regulatory clearance.", src="https://www.just-auto.com/newsletters/continental-to-sell-contitech-business-to-lone-star-affiliate-for-e4bn", src_t="Just Auto")],
 offers=[dict(id="separate", score=5, why="ContiTech must leave Continental's network."), dict(id="optimise", score=3, why="The remaining group can reset contracts sized for a bigger company.")],
 talk=["How will ContiTech's network services be handed over after closing?", "What does the remaining Continental network look like once ContiTech leaves?"],
 way_in="Separation office on the Continental side; the buyer's integration team is a second route.")
acc(id="abb", name="ABB", sector="Electrification and automation · Switzerland", am="alex", fit=75, timing=70, reach=35, hold=True, hold_short="China blocked part of its robotics sale",
 hold_why="China blocked part of the sale of ABB Robotics on 5 Nov 2026. Until it is clear what is being sold, there is nothing to pitch: wait, and re-check when ABB and SoftBank announce the new shape of the deal.",
 why_now="Selling its robotics division to SoftBank; on 5 Nov 2026 China blocked the China part of the deal, so the shape of the separation is changing.",
 signals=[dict(date="2026-11-05", type="Division sale", strength="strong", text="China's foreign-investment security review prohibits SoftBank's purchase of ABB Robotics' business in China; ABB and SoftBank say they remain in dialogue.", src="https://evertiq.com/news/2026-11-05-china-blocks-softbanks-purchase-of-abbs-robotics-business-in-china", src_t="Evertiq"),
          dict(date="2025-10-08", type="Division sale", strength="moderate", text="Agrees to sell the Robotics division to SoftBank Group for an enterprise value of $5.375bn.", src="https://new.abb.com/news/detail/129685/abb-to-divest-robotics-division-to-softbank-group", src_t="ABB")],
 offers=[dict(id="separate", score=4, why="Robotics must be separated, possibly in two pieces."), dict(id="secure", score=3, why="Secure access for a business in transition.")],
 talk=["If the China business stays behind, how does that change the robotics separation?"],
 way_in="Low reach: very large in-house IT. Nurture through a point of view on partial separations.")
acc(id="stora-enso", name="Stora Enso", sector="Paper, packaging and forests · Finland/Sweden", am="alex", fit=55, timing=85, reach=45,
 why_now="Plans to demerge its Swedish forest assets into a new listed company, Bergslagets Skogar; vote on 15 Dec 2026, completion expected 31 Mar 2027.",
 signals=[dict(date="2026-11-24", type="Demerger", strength="strong", text="Details the demerger of its Swedish forest assets (about 1.22m hectares) into Bergslagets Skogar, based in Falun; EGM on 15 Dec 2026; completion expected 31 Mar 2027; listing in Stockholm and Helsinki afterwards.", src="https://www.ttjonline.com/news/stora-enso-details-demerger-bergslagets-skogar/", src_t="TTJ")],
 offers=[dict(id="separate", score=3, why="A new, smaller company with few sites but a full set of needs."), dict(id="secure", score=3, why="Secure access from day one.")],
 talk=["What IT services will Bergslagets Skogar run itself from day one?"],
 way_in="The demerger programme team; a small new company may welcome a managed service.")
acc(id="smiths", name="Smiths Group", sector="Industrial engineering · UK", am="sam", fit=72, timing=55, reach=55,
 why_now="Has sold Smiths Detection (completed 30 Jun 2026) and Smiths Interconnect, leaving a focused engineering group. Divisions that leave often keep using shared IT for a while.",
 signals=[dict(date="2026-06-30", type="Division sale", strength="strong", text="Completes the sale of Smiths Detection to funds advised by CVC at an enterprise value of about £2bn; now a focused industrial engineering company in flow management and thermal solutions.", src="https://www.smiths.com/news-and-insights/news/2026/completion-of-smiths-detection-sale", src_t="Smiths Group")],
 offers=[dict(id="separate", score=4, why="Unwinding shared services after two sales."), dict(id="optimise", score=4, why="A smaller group can resize its network contracts.")],
 talk=["Are any network services still shared with the divisions that were sold?", "Is the network sized for the group you were, or the group you are now?"],
 way_in="Group IT or the CIO's office. Lead with right-sizing after the disposals.")
acc(id="basf", name="BASF", sector="Chemicals · Germany", am="alex", fit=60, timing=55, reach=35,
 why_now="Sold its coatings business to Carlyle (now Surventis, BASF keeps 40%), completed on 30 Jun 2026.",
 signals=[dict(date="2026-06-30", type="Division sale", strength="strong", text="Coatings transaction with Carlyle closes at an enterprise value of €7.7bn; the business becomes Surventis, with BASF keeping a 40% stake.", src="https://www.basf.com/global/en/media/news-releases/2026/07/p-26-113", src_t="BASF")],
 offers=[dict(id="separate", score=3, why="Any shared services with Surventis must be unwound."), dict(id="optimise", score=2, why="Very large in-house IT.")],
 talk=["Which network services does Surventis still use from BASF?"], way_in="Nurture; Surventis itself may be the better account.")
acc(id="upm", name="UPM-Kymmene", sector="Forest industry · Finland", am="alex", fit=50, timing=70, reach=40,
 why_now="Completed the demerger of its plywood business as Wisa Group on 30 Oct 2026. The separation is done; the remaining group may resize.",
 signals=[dict(date="2026-11-02", type="Demerger", strength="strong", text="Wisa Group, the former UPM plywood business, starts trading on Nasdaq Helsinki after UPM completed the demerger.", src="https://www.marketscreener.com/news/wisa-group-to-begin-trading-on-nasdaq-helsinki-after-upm-kymmene-demerger-ce785fd8dc89fe20", src_t="MarketScreener")],
 offers=[dict(id="optimise", score=3, why="Network contracts sized for the pre-demerger group.")],
 talk=["Has the network been resized now that plywood has left?"], way_in="Nurture. Wisa Group is a new account to research.")
acc(id="airbus", name="Airbus", sector="Aerospace · France/Netherlands", am="sam", fit=78, timing=45, reach=30,
 why_now="Combining its space business with Thales and Leonardo in Project Bromo, a new company of about 25,000 people. EU approval is expected in the second half of 2027.",
 signals=[dict(date="2026-06-23", type="Joint venture", strength="moderate", text="The partners are about to file for EU approval of Project Bromo; Leonardo expects the green light by the second half of 2027.", src="https://en.startmag.it/spazio-e-difesa/airbus-leonardo-and-thales-accelerate-bromo-heads-towards-eu-review/", src_t="Startmag"),
          dict(date="2025-10-23", type="Joint venture", strength="moderate", text="Airbus, Leonardo and Thales agree to merge their satellite businesses: Airbus 35%, Leonardo and Thales 32.5% each; about €6.5bn in annual revenue.", src="https://news.bloomberglaw.com/antitrust/airbus-leonardo-thales-seal-deal-to-merge-satellite-operations", src_t="Bloomberg Law")],
 offers=[dict(id="integrate", score=4, why="Three companies' space units joined into one."), dict(id="secure", score=4, why="Defence-grade security across the new company.")],
 talk=["How will the new space company's network be built from three parents' networks?"], way_in="Long horizon; nurture with a point of view on joint-venture networks.")
acc(id="vesuvius", name="Vesuvius", sector="Industrial materials · UK", am="sam", fit=70, timing=80, reach=45, hold=True, hold_short="takeover talks aren't final yet",
 hold_why="In the middle of takeover talks: RHI Magnesita has until about 30 Nov 2026 to make a firm offer. Wait until there is a deal (or no deal); a firm deal would make it an integration conversation.",
 why_now="RHI Magnesita's possible £1.37bn offer is still being negotiated; the deadline for a firm offer was extended again on 24 Nov 2026.",
 signals=[dict(date="2026-11-24", type="Offer period", strength="strong", text="Deadline for RHI Magnesita to make a firm offer extended by a week; due diligence largely complete, terms in final drafting.", src=AJ+"brief-vesuvius-grants-rhi-magnesita-more-time-takeover-offer", src_t="AJ Bell / Alliance News"),
          dict(date="2026-10-27", type="Offer period", strength="moderate", text="August proposal valued at 551p per share (about £1.37bn); deadline extended by a month after 'reasonable' progress.", src=AJ+"vesuvius-says-rhi-bid-deadline-extended-after-reasonable-progress", src_t="AJ Bell / Alliance News")],
 offers=[dict(id="integrate", score=4, why="If the deal goes ahead, two groups' plants combine.")],
 talk=[], way_in="Hold. Re-check after the offer deadline.")
json.dump(dict(raw_list=raw_list, hygiene=hygiene, accounts=A), open("data/accounts.json", "w"), indent=1, ensure_ascii=False)
print(len(raw_list), "rows,", len(A), "accounts")

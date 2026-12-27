# GTM Study Prompt Template

A reusable prompt for briefing an AI research tool (ideally one with web search or a deep-research mode) to build a GTM strategy, executive deck and backup document. It is the generalised version of the prompt used for the Telecom Leader small-hospital study.

## How to use it

1. Replace every `{PLACEHOLDER}` in the main prompt. The table below lists them.
2. Keep values in `[square brackets]` as defaults, or change them.
3. Run the main prompt. Review the research before the tool writes the plan.
4. Run the follow-up prompts in order. Prompts 1–8 catch the errors that went into the Telecom Leader study's first draft (see `GTM_STUDY_MANUAL.md`, Section 9); prompts 9 and 10 add and check the charts and diagrams.

| Placeholder | Meaning | Telecom Leader example |
|---|---|---|
| `{COMPANY}` | Company entering the market | Telecom Leader (a leading Indian telecom provider) |
| `{SEGMENT}` | Target customer segment and size limit | Private hospitals with fewer than 100 beds |
| `{COUNTRY}` | Market | India |
| `{PRODUCT}` | Product assumed available | Hospital Information Management System (HIMS) |
| `{MODULES}` | Assumed product scope | Registration/OPD, IPD, billing, pharmacy, lab, insurance desk, EMR, ABDM integration, dashboards |
| `{UNIT}` | Pricing and sizing unit | Bed |
| `{ASSETS}` | Company assets to test | Fibre and fixed wireless connectivity, cloud, devices and financing, retail and SMB reach, group health assets |
| `{OFFICIAL_SOURCES}` | Regulators and official datasets | National Health Authority, ABDM registries, PM-JAY data, NABH, IRDAI |
| `{INDUSTRY_SOURCES}` | Industry bodies and consultancies | FICCI, CII, NATHEALTH, KPMG, EY, CRISIL, Redseer |
| `{COMPETITORS}` | Known competitors to start from | KareXpert, Insta by Practo, Birlamedisoft, Suvarna, public options |
| `{CURRENCY}` | Currency and units | INR (lakh, crore) |
| `{FY}` | Plan years | FY28–FY32 |
| `{EXAMPLE_SMALL}`, `{EXAMPLE_LARGE}` | Customer sizes for the ROI case | 30 beds, 75 beds |

---

## Main prompt

```text
ROLE
You are a senior go-to-market strategist who has launched and scaled B2B products for {SEGMENT} in {COUNTRY}. You have sold to owner-run businesses in smaller cities and built partner-led distribution. You are advising the leadership of {COMPANY}. Write as a consultant making recommendations, not as an analyst describing a market.

CONTEXT
- {COMPANY} wants to build a scalable business serving {SEGMENT} in {COUNTRY}.
- Assume {COMPANY} has a {PRODUCT} that is ready to sell. State the modules you assume it has (e.g. {MODULES}). Treat anything beyond that as a build-or-partner decision.
- Test {COMPANY}'s right to win; don't assume it. Research which of its assets genuinely help in this segment and which do not. Candidates include {ASSETS}. Include investments the wider group has made in adjacent companies.

OBJECTIVE
Recommend how {COMPANY} should enter, scale and win in this segment, as a business plan that leadership could approve and fund.

PHASE 1: RESEARCH (complete before writing)
Use current, {COUNTRY}-specific sources (prefer the last two years). Start with official sources: {OFFICIAL_SOURCES}. Then industry reports ({INDUSTRY_SOURCES}) and company disclosures. Open every page you take a number from; do not cite search snippets. Log the date of every figure.
Answer:
1. How many potential customers exist, split by size band, ownership, type, region and payer mix? Estimate at least two ways (provider count; capacity ÷ average size) and add a floor check from a registry or scheme. Show the range.
2. How digital are they today (nothing, basic tools, legacy products, modern products)? What do they spend a year?
3. Who competes (start with {COMPETITORS}, plus local vendors, free or government options, and "do nothing")? For each: who it serves, deployment, price points, how it sells, strengths, weaknesses.
4. Which regulatory and payer forces speed up or slow down adoption? For each, what must the customer now do?
5. How have comparable businesses scaled with similar customers in {COUNTRY}, what failed, and what does that imply?
Where data is missing, build an estimate, label it as an assumption, and show the logic.

PHASE 2: BUSINESS PLAN
Make explicit choices. For each major choice (segment, pricing metric, lead channel, implementation model), name the option you rejected and why.

1. Market opportunity
- Divide the market into 4–6 segments that can each be targeted on their own. Size each: customer count, average size, digital maturity, software wallet and adjacent wallet a year.
- Value the market as TAM, SAM and SOM, today and in the final plan year. Check each wallet against an independent market price, not only against our own price list.
- Name the beachhead, the wave-2 segment and the segments we will not chase, with reasons.

2. Customer proposition
- Rank the top pain points by persona (economic buyer, daily users, finance, other users, end customers) by severity and willingness to pay.
- Build a per-customer ROI case for a typical {EXAMPLE_SMALL} and {EXAMPLE_LARGE} customer: each benefit line with its driver, total benefit, total cost (software + bundle + onboarding spread over 3 years), return, return at half the benefit, payback.
- Write a one-line positioning statement and say how we differ from the top 3 alternatives.

3. Business model
- Choose a pricing metric (per {UNIT}, per user, per module, per transaction, or a mix), with a table of rejected options.
- Give price points in {CURRENCY}, benchmarked against competitors and against ability to pay.
- Package 3 tiers; the recommended tier must contain the module that solves the top pain.
- Commercial terms: fees, prepay, minimums, price lock, bundle, financing, partner commission with clawback, value-added services.
- Unit economics per customer, launch year and steady state, by channel: ARPA, gross margin, CAC, net implementation cost, payback, churn, 5-year LTV, LTV:CAC. State the guardrails first.

4. Go-to-market strategy
- Ideal customer profile; beachhead region(s) named, with selection criteria.
- Channels ranked by cost and reach, with economics for each. Give one comparable that scaled through a similar channel.
- Sales playbook from lead to value review; who decides; cycle length.
- Partnerships to sign first, with the value each side gets.
- Onboarding journey day by day, with an owner and a "done when" test for each step.
- Implementation model (in-house / partners / hybrid), capacity maths (go-lives per implementer a year vs new customers a year), quality control, support model.

5. Scale-up plan
- Pilot, scale and national phases: dates, customers live, regions, channels, team size, and measurable gate criteria.
- KPIs: leading and lagging.
- Five-year financials ({FY}): customers, revenue lines, gross profit, each cost line, EBITDA, cumulative cash, contribution margin. Build every fixed cost from people × loaded cost + non-people costs.
- Conservative, base and aggressive scenarios; one-at-a-time sensitivity on new customers, price, churn, acquisition cost AND fixed costs.
- Funding tranches by gate that sum to peak funding.
- Top 5 risks with likelihood, impact, early warning and mitigation.
- First 90 days.

DELIVERABLES
If you cannot create files, write the deck slide by slide and the backup document as structured sections.

A. Executive deck: [12–15] slides, presentable in [20] minutes
- Slide 1 after the cover: the answer first, 3–5 recommendations each with one number, and the decision asked for.
- Every slide: an action title (a full sentence with the takeaway), 3–5 supporting points, a suggested visual and the data it shows, a source line.
- End with roadmap, financials, risks and the decision.

B. Backup document: [8–12] pages, 12 sections
1 Purpose and conventions · 2 Assumptions register (every model input; columns: # | Assumption | Value | Source or rationale | Confidence) · 3 Market sizing · 4 Adoption and forces · 5 Competition and right to win · 6 Pains and value case · 7 Pricing and terms · 8 Unit economics · 9 GTM, onboarding and implementation · 10 Projections, fixed-cost build-up, scenarios, sensitivity, funding gates, KPIs · 11 Risks · 12 Sources with links and dates.
Each section starts with a sentence that states its answer and key number.

C. Visuals: one or two per backup section, reused on the slides
- For each visual give: an action title (a full sentence with the finding), the type, the data and its source, and the slide it supports.
- Data charts: dot range for market estimates; bars on one axis for TAM / SAM / SOM; bubble chart for segments; waterfall for the customer value case; price lines over the market range; channel bars against guardrails; 100% stacked bars for channel mix; scenario lines; revenue and EBITDA as two panels; cumulative cash with the low point marked; tornado for sensitivity.
- Diagrams: mind map for pains by persona; three-column chain from forces to product requirements; decision trees for the right to win and the pricing metric; driver trees for the ROI case and unit economics; process flows for the sales playbook and onboarding; channel map; roadmap (Gantt) with funding gates; likelihood × impact grid for risks. Write diagrams as Mermaid code.
- Rules: never two y-axes; draw charts from the model's numbers; label data directly; red and blue only for loss and gain, with signs printed; label judgement-based positions "illustrative"; about 12 boxes at most per diagram.

QUALITY BAR
- Specific to {COUNTRY} and practical; no generic advice.
- Every number cites a source or is labelled as an assumption; numbers match between deck and document.
- Use {CURRENCY} and the stated fiscal years.
- Spend the depth on commercial viability and scalability, not on describing the market.
- Before finishing, check: Are choices and trade-offs explicit? Do unit economics meet the guardrails? Do tranches sum to peak funding? Can the cost lines pay for the headcount? Would a CXO know what to approve, fund and do next?
```

---

## Follow-up prompts

Run these after the first draft. Each one targets an error that a reviewer is likely to find.

**1. Verify sources**
```text
Open every source cited in the deck and backup document. For each figure, confirm the page states it in the same context (same programme, same year, same unit). List any figure you could not confirm, any that was misattributed, and correct both files.
```

**2. Complete the assumptions register**
```text
List every input in the financial model. Confirm each has a row in the assumptions register with value, source or rationale, and confidence. Add missing rows (sizing wallets and fixed costs are the usual gaps). Rate any judgement-based input Low unless it has a build-up.
```

**3. Build up fixed costs**
```text
For product and engineering, G&A and partner programme, and brand: show the team and non-people costs each line pays for in the first and last plan year (people × loaded cost per person + tools, audits, certification). State what must be true for those costs to hold.
```

**4. Stress-test**
```text
Run conservative, base and aggressive scenarios, and a one-at-a-time sensitivity on new customers (±30%), price (±15%), churn (±4 points), fixed costs (±20%) and acquisition cost (±25%). Report final-year EBITDA and peak funding for each. Rank the drivers and say which the pilot must test.
```

**5. Reconcile**
```text
Check that every headline figure is identical across the deck, the backup document and the cover email. Check that funding tranches sum to peak funding, that roadmap headcount is affordable within the cost lines, and that implementation capacity covers peak-year new customers. Fix every mismatch and list what changed.
```

**6. Check circular logic**
```text
Find any figure that is justified only by our own assumptions (for example, a market wallet set from our own price list). Add an independent benchmark for each, or downgrade its confidence.
```

**7. Change an input safely**
```text
Change [input] from [old] to [new]. Rerun the model. List every output that changed (old → new) and every slide and document section where it appears. Update them all, add a dated revision note, write down what must be true for the new value to hold, and add a risk if those conditions fail.
```

**8. Draft the cover email**
```text
Draft a brief, formal email sharing the deck and backup document with [recipient]. Give the recommendation in two sentences with headline numbers. State plainly that the figures rest on public sources and labelled estimates, could not be verified within the timeline and without internal data, and are listed with confidence levels for validation in the pilot. Ask for an online meeting slot.
```

**9. Add charts and diagrams**
```text
Using the model's latest run, propose a visuals plan: for each backup section (2–11), one message sentence and the chart or diagram that carries it (see GTM_STUDY_MANUAL.md, Section 1.4). Then write the chart code (Python with matplotlib, reading the numbers from the model) and the diagrams as Mermaid code. Give every visual an action title, a subtitle with measure, unit and source, and a caption that says "model output" or names the source.
```

**10. Check the visuals**
```text
Check every chart and diagram against the text and the model: does each number match the latest model run? Does each title state a finding the visual actually shows? Is any chart using two y-axes, colour alone to carry meaning, or a number on every point? Is any 2×2 grid built on judgement without the label "illustrative"? Is any diagram over about 12 boxes? List and fix every problem.
```

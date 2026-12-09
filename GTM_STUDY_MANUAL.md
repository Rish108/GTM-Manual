# GTM Study Manual

**A practitioner's manual for building a go-to-market (GTM) strategy, business plan and backup document**

Version 1.0 · December 2026 · Worked example: Reliance Jio entering India's small-hospital software market (hospitals with fewer than 100 beds)

---

## Summary

A GTM study answers one question for a decision-maker: **where should we play, how will we win, and is it worth the money?** This manual sets out the method used to build the Jio small-hospital study, so that the same method can be reused for any company, product or segment.

The method rests on three ideas:

1. **Answer first, then prove it.** The executive deck states the recommendation and the decision asked for. The backup document holds every assumption, calculation and source, so that a reviewer can test the answer.
2. **One model, one set of numbers.** Every figure in the deck and the backup document comes from a single financial model (`model/gtm_model.py`). When an input changes, rerun the model and update every place the number appears.
3. **Make choices and show the trade-offs.** A strategy is a set of choices: one beachhead segment, one pricing metric, one lead channel. For each, name the option you rejected and why.

The manual has five working parts:

| Part | What it gives you | Where |
|---|---|---|
| 15 GTM principles | The rules behind every choice in the study | Section 2 |
| 10-step workflow | The order of work, from brief to delivery | Section 3 |
| Backup document blueprint | All 12 sections: purpose, required tables, methods, worked example, pitfalls | Section 4 |
| Executive deck blueprint | The 15-slide storyline and how it maps to the backup document | Section 5 |
| Formulas, dependency map, checklist, lessons learned | The tools that keep the numbers right and consistent | Sections 6–9 |

Files in this repository:

| File | Use |
|---|---|
| `GTM_STUDY_MANUAL.md` | This manual |
| `TEMPLATES.md` | Blank tables for every section of the backup document |
| `PROMPT_TEMPLATE.md` | A reusable prompt to brief an AI research tool, plus follow-up prompts for checking the work |
| `model/gtm_model.py` | The financial model: sizing, customer ROI, five-year projection, unit economics, scenarios, sensitivity |

**How to read the sources in this manual.** The principles and methods are practitioner guidance: they come from experience, not from a single published source, and are marked as such where it matters. Every factual figure in the worked example (market counts, regulations, prices, company facts) is cited in Section 12. Every figure produced by the model is marked "model output".

---

## Contents

1. [How to use this manual](#1-how-to-use-this-manual)
2. [The 15 GTM principles](#2-the-15-gtm-principles)
3. [The workflow, step by step](#3-the-workflow-step-by-step)
4. [Backup document blueprint, section by section](#4-backup-document-blueprint-section-by-section)
5. [Executive deck blueprint](#5-executive-deck-blueprint)
6. [Formula sheet and definitions](#6-formula-sheet-and-definitions)
7. [Dependency map: what to update when an input changes](#7-dependency-map-what-to-update-when-an-input-changes)
8. [Quality checklist before you submit](#8-quality-checklist-before-you-submit)
9. [Lessons learned from the Jio case](#9-lessons-learned-from-the-jio-case)
10. [Assumptions behind this manual](#10-assumptions-behind-this-manual)
11. [Worked example at a glance](#11-worked-example-at-a-glance)
12. [Sources](#12-sources)

---

## 1. How to use this manual

### 1.1 When to use it

Use this manual for any study that must recommend how a company should enter, scale and win in a market, and that a leadership team will fund or reject. Typical uses:

- A case-study round in a strategy, product or GTM interview.
- A market-entry or new-segment business case inside a company.
- A product launch plan that needs pricing, channels and a five-year financial view.
- An investment memo for a new line of business.

It is built for business-to-business (B2B) markets with many small customers, such as clinics, shops, schools, transport operators or small manufacturers. Section 10 explains how to adapt it for enterprise sales, consumer markets and heavily regulated products.

### 1.2 What you will produce

| Output | Purpose | Typical size |
|---|---|---|
| Executive deck | States the recommendation and the decision asked for; presentable in about 20 minutes | 12–15 slides |
| Backup document | Holds every assumption, calculation and source so the deck can be tested | 8–12 pages target (the Jio document grew to about 25 pages; see Section 9) |
| Financial model | The single source of every number | One script or spreadsheet |
| Cover email | Shares the files, states limits on the data and asks for a meeting | 150–250 words |

### 1.3 The order of work

Research first, then the model, then the storyline, then the deck and the backup document, then verification. Do not open a slide template before you have the numbers: a polished layout with thin content is the most common failure in case studies (practitioner guidance; no single source).

---

## 2. The 15 GTM principles

Each principle has the same layout: what it means, why it matters, how to apply it, how it was applied in the Jio case, and a check you can run on your own work. These principles are practitioner guidance (no single source). Where a principle relies on a fact, the fact is cited.

### Principle 1: Answer first

**What it means.** Open with the recommendation and the decision you want, then give the evidence. Every slide title is a full sentence that states the "so what" (an *action title*), not a topic label.

**Why it matters.** Decision-makers read the first page and the titles. If the answer is buried, the study fails even when the analysis is right.

**How to apply it.**
- Write the executive summary first, as 3–5 recommendations, each with its headline number.
- Write all slide titles before any slide body. Read only the titles: they should tell the whole story.
- Start each section of the backup document with a sentence that gives that section's answer and its key number.

**Jio example.** Executive summary title: "Enter through insured nursing homes, win on claims, and scale through local partners." Each of the five summary rows carries one number: 11,100 hospitals in the beachhead, a 4.2× customer return, ₹850 per bed a month, 60% of new hospitals through partners, ₹248 crore revenue in FY32 (model output).

**Check.** Cover the slide bodies and read the titles aloud. Does a listener know what you recommend and why?

### Principle 2: Make choices and name what you rejected

**What it means.** For every major decision (segment, pricing metric, channel, implementation model), state the option you chose, the option you rejected, and the reason.

**Why it matters.** A list of everything the company *could* do is not a strategy. Evaluators test judgement, and judgement shows in trade-offs.

**How to apply it.** Use a three-column table: Option · Verdict · Reason. Keep at least one rejected option for every choice.

**Jio example.** Pricing metric: per bed per month was chosen. Per user (penalises adding staff), per transaction (unpredictable bills), one-time licence (cash barrier) and advertising-funded free software (small revenue pool, data-trust risk) were rejected, each with a reason.

**Check.** Can you point to a rejected option for segment, pricing, channel and implementation?

### Principle 3: Test the right to win, don't assume it

**What it means.** List the company's assets and check which ones actually help in this market, and which gaps it must close. A strong parent brand is not a right to win in a new segment by default.

**Why it matters.** The most common challenge from a panel is "why would *you* win this?" A study that assumes the answer looks naive.

**How to apply it.**
- Make two lists: "assets that help" (with evidence) and "gaps to close" (with the fix).
- For each asset, explain *how* it changes the customer's decision or your costs. If it changes neither, it is not an advantage.
- Look for assets inside the wider group, such as investments in adjacent companies.

**Jio example.** Assets: 28.6 million fixed-broadband premises including 14 million on AirFiber (June 2026 quarter), about 52 crore customers, a Reliance investment in the hospital-software company KareXpert (520+ hospitals), and the JioHealthHub consumer app holding ABHA health records (sources in Section 12). Gaps: no healthcare sales skills, no implementation capacity, and patient-data trust. Conclusion: partner for the product, own the customer, win on distribution and bundling.

**Check.** For each claimed advantage, can you name the customer behaviour or cost line it changes?

### Principle 4: Sell the customer's economics, not the product

**What it means.** Build the value proposition from the customer's profit and loss, not from a feature list. Show the money gained per year against the cost, for a typical small and a typical large customer.

**Why it matters.** Owners of small businesses buy on payback. A return figure, with its maths visible, is the strongest sales and evaluation tool.

**How to apply it.**
- Find where the customer loses money today (leakage, delays, waste, staff time).
- Convert each loss into a yearly figure with a stated driver.
- Divide total benefit by total cost (software, bundle, onboarding spread over 3 years).
- Stress-test: show the return at half the benefit.

**Jio example.** A 30-bed hospital gains about ₹15.2 lakh a year for an all-in cost of ₹3.6 lakh, a 4.2× return with payback in under 3 months; at half the benefit it is still 2.1× (model output; drivers in the assumptions register).

**Check.** Would the offer still pay back within a year if every benefit were half your estimate?

### Principle 5: Pick one beachhead before you scale

**What it means.** Start with the one segment where the pain is sharpest, the value shows fastest and customers can be reached in clusters. Expand only after that segment works.

**Why it matters.** Small teams cannot serve every segment well at launch. A clear beachhead focuses product, sales scripts and partner training.

**How to apply it.**
- Segment on two or three dimensions that change buying behaviour (size, payer mix, digital maturity).
- Score each segment on pain, ability to pay, reachability and competition.
- Name one beachhead, one "wave 2" segment, and segments you will *not* chase.

**Jio example.** Five segments. Beachhead: insured nursing homes with 10–50 beds (about 11,100), because claims losses are largest, they already file scheme claims online, and they cluster in towns. Wave 2: cash-led nursing homes. Not a target: micro units under 10 beds, where a government clinic app costs ₹299 a month (PIB, June 2026).

**Check.** Can you say in one sentence why the beachhead goes first, and which segment you are deliberately ignoring?

### Principle 6: In fragmented markets, distribution is the strategy

**What it means.** When there are tens of thousands of small customers, the cost and reach of selling and installing decide who wins, more than product features.

**Why it matters.** Direct field sales to small customers is usually too expensive. Local partners who already visit the customer can sell and implement at lower cost.

**How to apply it.**
- Rank channels by cost per customer and by reach.
- Design a partner programme: who, what they earn, certification, quality control, clawback.
- Keep direct sales for larger customers and reference accounts.
- Look for analogues: how did software for similar small businesses scale in this country?

**Jio example.** Certified partners (local IT firms, accounting-software resellers, equipment dealers, accreditation consultants) bring 60% of new hospitals by FY31. Analogue: Marg ERP reached more than 10 lakh users through 850+ partner and support centres (SoftwareSuggest).

**Check.** Do you know the cost of acquiring one customer in each channel, and which channel brings most of the volume?

### Principle 7: Unit economics before the P&L

**What it means.** Prove that one customer is profitable before you project thousands. Compute revenue per account (ARPA), gross margin, customer acquisition cost (CAC), payback, lifetime value (LTV) and churn, by channel.

**Why it matters.** A five-year P&L can look good while each customer loses money. Unit economics expose that.

**How to apply it.**
- Set guardrails before you look at results, for example payback of 12 months or less, LTV:CAC of at least 3×, churn of 12% a year or less (common small-business software benchmarks; practitioner guidance).
- Show launch-year and steady-state unit economics separately.
- Show every channel, and explain any channel that misses a guardrail.

**Jio example.** FY30: ARPA ₹2.79 lakh, gross margin 62%, all-in acquisition cost ₹90,200, payback about 6.3 months, LTV:CAC 8.8×. Direct sales misses the payback guardrail in FY28 (13 months) but is kept because larger hospitals pay 2–3× more (model output).

**Check.** Does every channel meet the guardrails by the steady-state year? If not, have you explained why it stays?

### Principle 8: Price on the metric that tracks customer value

**What it means.** Charge per unit that grows with the customer's revenue and with the value they get, such as beds, outlets, vehicles or seats that earn money.

**Why it matters.** The right metric makes pricing feel fair to small and large customers and grows revenue as customers grow.

**How to apply it.**
- List the candidate metrics and test each against fairness, predictability, ease of billing and growth.
- Benchmark against market prices and against the customer's ability to pay.
- Package three tiers: an entry tier, a recommended tier with the key value module, and an advanced tier.

**Jio example.** ₹500 / ₹850 / ₹1,250 per bed a month. The recommended Growth tier carries the insurance and claims desk, the module tied to the biggest pain. A 30-bed hospital pays ₹3.1 lakh a year, at the low end of the ₹3–12 lakh market range for 25–100 beds (OneCity, 2026).

**Check.** Does the recommended tier contain the feature that solves the top-ranked pain?

### Principle 9: Triangulate every big number and show the range

**What it means.** Estimate key numbers, especially the market size, in at least two independent ways, then pick a base case and show the range.

**Why it matters.** A single-method estimate is easy to attack. Two methods that roughly agree are hard to attack.

**How to apply it.**
- Method A: count of providers × share in scope.
- Method B: capacity (beds, seats, outlets) × share in scope ÷ average size.
- Method C: a floor check from a registry, scheme or network list.
- State the base case and why you chose it.

**Jio example.** Method A gave 39,750; Method B gave 25,250; the floor check (PM-JAY private empanelment, 14,194) supported the lower bound. Base case: 35,000 (range 25,000–40,000) (model output from NIPFP and CDDEP data).

**Check.** Could a reviewer rebuild your market size from the table alone?

### Principle 10: Separate facts, estimates and assumptions, and rate your confidence

**What it means.** Every number is one of three things: a sourced fact, an estimate derived from facts, or an assumption. Label each, and give each assumption a confidence rating.

**Why it matters.** Case studies are built under time and data limits. Being explicit about what is assumed turns a weakness into a test plan, and protects your credibility.

**How to apply it.**
- Keep an assumptions register: number · assumption · value · source or rationale · confidence (High / Medium / Low).
- Put **every model input** in the register, including cost lines and wallet sizes, not just the obvious ones.
- Rate an assumption Low unless you have a source or a build-up behind it.
- Link the pilot's targets to the Low-confidence assumptions, so the pilot tests them.

**Jio example.** 30 assumptions; 14 rated Low (mostly hospital economics, digital maturity and fixed costs). The pilot gates test the riskiest ones: go-live time, share of bills raised in the system, claim turnaround and retention.

**Check.** Is every input of the model listed in the register? (In the Jio case, two inputs were missing at first; see Section 9.)

### Principle 11: Explain why now

**What it means.** Show the external changes that make this the right moment: regulation, payer behaviour, technology, competitor moves.

**Why it matters.** "Why now" turns a reasonable idea into an urgent one, and explains why the market has not already been won.

**How to apply it.** Use a table: Force · What it requires of the customer · Status · Effect on demand. Prefer official sources.

**Jio example.**
- Insurers must decide cashless requests within 1 hour and discharge within 3 hours (IRDAI master circular, May 2024; ThePrint).
- All insurers are on the National Health Claims Exchange, but hospitals have been slow to join (GI Council chairman, Financial Express, December 2025).
- Private hospitals received 66% of PM-JAY's ₹1.29 lakh crore treatment value (NHA annual report via Drishti IAS).
- A government outpatient app at ₹299 a month covers clinics, leaving in-patient hospitals as the open gap (PIB, June 2026).

**Check.** Does each force change what the customer must do, and therefore what they will buy?

### Principle 12: Implementation is part of go-to-market

**What it means.** Plan who installs, trains and supports every customer, and how many customers that capacity can handle each year.

**Why it matters.** In small-business software, a failed go-live becomes a lost customer and a bad reference. Capacity limits growth as much as demand does.

**How to apply it.**
- Write the onboarding journey day by day, with an owner and a "done when" test for each step.
- Do the capacity maths: customers per implementer per year × implementers = maximum new customers.
- Decide the model: in-house, partners, or hybrid, and say how quality is controlled.

**Jio example.** 14-day go-live (21 days with insurance links). One implementer handles about 25 go-lives a year, so 2,600 new hospitals a year need about 104 implementers across about 120 partner firms. Jio's own go-live team runs the first 50 go-lives to write the playbook.

**Check.** Does your peak-year volume fit inside your implementation capacity?

### Principle 13: Release funding in stages, against measurable gates

**What it means.** Ask for the first tranche only, inside a total envelope. Release each later tranche when the previous phase meets stated targets.

**Why it matters.** Leaders fund pilots more easily than full plans. Gates turn uncertain assumptions into checkpoints.

**How to apply it.**
- Split the plan into pilot, scale and national phases.
- For each phase: period, customers live, regions, channels, team, tranche, and gate criteria.
- Make the tranches add up to the model's peak funding.

**Jio example (revised plan).** ₹25 crore for the pilot, ₹35 crore for scale, ₹30 crore for national: ₹90 crore in total, equal to base-case peak funding (model output).

**Check.** Do the tranches sum to peak funding, and is every gate criterion measurable?

### Principle 14: Stress-test the plan and find the real levers

**What it means.** Run conservative, base and aggressive scenarios, and a one-at-a-time sensitivity on every major driver, **including fixed costs**.

**Why it matters.** Evaluators want to know what breaks the plan. Sensitivity shows which assumptions deserve the most attention.

**How to apply it.**
- Scenarios: change volume, price, churn and acquisition cost together.
- Sensitivity: change one driver at a time by a stated range and record the effect on final-year EBITDA and peak funding.
- Rank drivers by impact and say which ones the pilot must test.

**Jio example.** FY32 EBITDA (base ₹83.1 crore) ranges from ₹44 to ₹122 crore for ±30% new hospitals, ₹62–104 crore for ±15% price, ₹72–95 crore for ±4 points of churn, ₹76–90 crore for ±20% fixed costs, and ₹79–87 crore for ±25% acquisition cost (model output). Volume and price are the levers that matter.

**Check.** Is every cost and revenue driver above 10% of the total in your sensitivity table?

### Principle 15: One model, one set of numbers, reconciled everywhere

**What it means.** All numbers come from one model. The deck, the backup document and the email quote the same rounded figures. Headcount, costs and capacity agree with each other.

**Why it matters.** One mismatched number lets a reviewer doubt every other number.

**How to apply it.**
- Keep the model in code or one spreadsheet, under version control.
- Keep a dependency map (Section 7) of where each output appears.
- After any change, search the deck and the document for the old figure.
- Reconcile non-financial numbers too: staff counts should be affordable within the cost lines.

**Jio example.** When fixed costs were halved, four slides and four document sections changed, and the roadmap staff numbers were cut from about 45 / 150 / 350 to about 30 / 80 / 150 to stay affordable.

**Check.** Search for every headline number in both files: does each appear with the same value?

---

## 3. The workflow, step by step

| Step | What you do | Output | Tool |
|---|---|---|---|
| 0 | Clarify the brief | Answers to up to three questions | Conversation |
| 1 | Refine the brief into a research-and-build prompt | Prompt | `PROMPT_TEMPLATE.md` |
| 2 | Research | Sourced facts, logged as you go | Web, official sources |
| 3 | Build the model | All numbers | `model/gtm_model.py` |
| 4 | Write the storyline | Titles only | Text editor |
| 5 | Build the deck | 12–15 slides | Slides tool |
| 6 | Build the backup document | 12 sections | Document tool |
| 7 | Verify | Checklist passed | Section 8 |
| 8 | Deliver | Link plus Word and PDF copies, cover email | Email |
| 9 | Iterate | Updated model, deck and document | Section 7 |

### Step 0: Clarify the brief

Ask only questions whose answers change the structure or accuracy of the output. Good questions:

- **Output:** deck, document, or both? How many slides or pages? Presentation length?
- **Data:** can the research tool search the web, or must it rely on estimates?
- **Audience and use:** interview panel, internal leadership, investors? Public or private sharing?

Do not ask questions you can answer by research.

### Step 1: Refine the brief

Turn the original assignment into a structured prompt with: role, context, objective, a research phase with named sources, the plan sections, deliverable specifications and a quality bar. `PROMPT_TEMPLATE.md` holds the reusable version. The key upgrades over a typical assignment text are:

- A separate research phase before writing.
- An instruction to test the company's right to win.
- "For each major choice, name the option you reject and why."
- Required numbers for every section (customer ROI, price points, unit-economics thresholds, phase gates, three scenarios).
- A self-check before finishing.

### Step 2: Research

**Source hierarchy** (practitioner guidance):

1. Official and regulatory sources: ministries, regulators, national health or industry authorities, scheme dashboards, gazette notifications.
2. Industry bodies and consultancy reports.
3. Company disclosures: annual reports, results, prospectuses, investor presentations.
4. Credible press: business newspapers, trade journals.
5. Vendor websites and marketplaces, for prices and product scope only, labelled as such.

**Rules:**
- **Open the page you cite.** A search snippet can misattribute a figure (see Section 9, lesson 1).
- Log each fact with its date, source name and link as you go.
- Prefer the last two years; state the date of every figure.
- When data is missing, build an estimate, label it, and show the logic.

**Research questions to answer (generic):**
1. How many potential customers exist, by size, ownership, region and payer mix? Use two methods.
2. How digital are they today, and what do they spend?
3. Who competes, at what price, through what channel, with what strengths and weaknesses?
4. Which regulatory or payer forces push or pull adoption?
5. How did comparable businesses scale (or fail) with similar customers in this country?
6. Which of the company's own assets genuinely help?

### Step 3: Build the model

Build the model before the slides. `model/gtm_model.py` covers:

1. Market sizing (triangulation, segments, wallets, TAM / SAM / SOM).
2. Customer ROI for a typical small and large customer.
3. Five-year projection (customers, revenue, gross profit, costs, EBITDA, cumulative cash).
4. Unit economics by channel.
5. Scenarios and sensitivity.

Every input goes into the assumptions register. Change inputs in one place only.

### Step 4: Write the storyline

Write the 12–15 slide titles as full sentences, in one grammatical style. Read them in order. Fix the story before designing anything. Avoid dramatic or reframing titles ("It's not X, it's Y"); a title introduces the slide's point plainly.

### Step 5: Build the deck

See Section 5. One idea per slide. Turn lists into tables, cards, big numbers or charts. Put a source line on every slide that shows facts.

### Step 6: Build the backup document

See Section 4. Start the document with its outline (headings only), then fill one section at a time. Lead every section with its answer.

### Step 7: Verify

Run the checklist in Section 8. For high-stakes work, ask someone who did not build the study to review it, or reread it as a demanding outsider would.

### Step 8: Deliver

- Share links **and** attach Word and PDF copies, because links can fail or be private to your account (see Section 9, lesson 6).
- In the cover email: list the files, give the recommendation in two sentences, state the limits on the data plainly (public sources, no internal data, assumptions to be validated in the pilot), and ask for a meeting slot.

### Step 9: Iterate

When an input changes, rerun the model, then use the dependency map in Section 7 to update every affected slide and section. Add a dated revision note at the top of the backup document.

---

## 4. Backup document blueprint, section by section

The backup document has 12 sections. For each section below: **purpose**, **lead sentence pattern**, **required contents**, **method**, **worked example**, **pitfalls** and **done when**. Blank tables for every section are in `TEMPLATES.md`.

### Document header

- Title, date, author.
- A dated revision note whenever numbers change: what changed and which sections are affected.

### Section 1: Purpose and conventions

**Purpose.** Tell the reader what the document is for, what it recommends, and how to read its numbers.

**Lead sentence pattern.** "This document holds the workings behind the executive deck. The recommendation is to [enter / segment / win] by [choice]; the base case reaches [customers] and [revenue] by [year], with peak funding of [amount]."

**Required contents.**
- A link to the deck.
- The recommendation in one or two sentences, with headline numbers.
- Conventions: currency and units (for India: lakh = 100,000; crore = 10 million), fiscal-year definition, whether prices include tax, definitions of key terms ("small hospital", "core market"), working names, research date.
- Revision notes.

**Pitfalls.** Introductions that describe the document instead of stating the answer; undefined units.

**Done when.** A reader knows the answer and the conventions after reading five lines.

### Section 2: Assumptions register

**Purpose.** List every input the plan depends on, with its value, source or logic, and confidence.

**Lead sentence pattern.** "[N] assumptions drive the plan. [M] are low confidence, mostly about [areas], and the pilot is designed to test them first."

**Required contents.** One table: # · Assumption · Value · Source or rationale · Confidence (High / Medium / Low). Group the rows: market, customer economics, the company's business (pricing, margins, churn, acquisition, implementation, volumes, fixed costs, sizing wallets).

**Method.**
- Go through the model's input block line by line. Every input becomes a row.
- **High:** an official or primary source states it directly. **Medium:** derived from sources, or a benchmark with a clear build-up. **Low:** judgement, or a source of weak quality.
- For cost lines, give the build-up (people × loaded cost + non-people costs), not just a range.

**Worked example.** 30 rows, 14 rated Low. Examples:
- "Share of private hospitals with fewer than 100 beds: 91%; NIPFP WP 254: 857 of 10,012 ROHINI hospitals have more than 100 beds; Medium."
- "Billing leakage recovered: 1% of revenue; vendors cite 3–8% leakage with disconnected billing, of which we assume about a third is recovered; Low."
- "Fixed costs: product and engineering ₹17.5–27.5 crore, G&A and partner programme ₹5–9 crore; top-down, implying about 35 rising to 50 staff; Low."

**Pitfalls.**
- Leaving model inputs out of the register (the Jio sizing wallets and the fixed-cost build-up were missing or thin at first).
- Rating judgement-based inputs as Medium.
- Writing "team estimate" with no logic.

**Done when.** Every input in the model has a row, and every Low row is linked to a pilot test or a sensitivity line.

### Section 3: Market sizing

**Purpose.** Count the customers, split them into segments, and value the market as TAM, SAM and SOM.

**Lead sentence pattern.** "[Country] has about [N] [customers] in scope; [n] of them form the core market. No single registry counts them by size, so we triangulate."

**Required contents.**
1. **Triangulation table:** Method · Logic · Result, for at least two methods plus a floor check, and the chosen base case with its range.
2. **Segment table:** Segment · Customers · Average size · Digital maturity split · Software wallet · Adjacent wallet · Role in the plan.
3. **Wallet build-up:**
   - Software wallet: what each segment would pay a year for the full product, checked against your own price list and against independent market price ranges.
   - Adjacent wallet: the spend around the product (connectivity, devices, services), with a bottom-up check.
4. **Market value table:** TAM · SAM · SOM, today and in the final plan year.

**Method.**
- `Method A = total providers × share in scope`
- `Method B = total capacity × share of capacity in scope ÷ average size`
- `Average size = Σ(band count × band midpoint) ÷ Σ(band count)`
- `Segment count = base count × band share × segment share`
- `TAM = Σ segment count × (software wallet + adjacent wallet)`
- `SAM = Σ (in-scope segments) count × (1 − share locked into modern competitors) × (software wallet + bundled service)`
- `SOM = the plan's final-year revenue` (from the projection, not from wallets)
- Grow wallets by an annual price increase to reach the final plan year.

**Worked example.**

| Method | Logic | Result |
|---|---|---|
| A. Hospital count | 43,486 private hospitals × 91% under 100 beds | 39,750 |
| B. Bed count | 1.18 million private beds × 65% in small hospitals ÷ 30.4 average beds | 25,250 |
| C. Floor check | 14,194 private hospitals empanelled under PM-JAY | at least ~13,000 with scheme business |
| Base case | Between A and B, nearer A | 35,000 (25,000–40,000) |

Segments: insured nursing homes 11,110 (beachhead); cash-led nursing homes 13,580; established 50–100 bed hospitals 4,950; micro under 10 beds 5,360 (not a target); small chains about 1,780 sites (overlapping). Software wallet for the beachhead: ₹2.4 lakh a year, equal to the Growth tier for 27 beds less a 10% discount, and inside the market range. TAM ₹1,408 crore today (₹903 crore software + ₹505 crore adjacent), ₹1,797 crore in FY32; SAM ₹859 crore today, ₹1,096 crore in FY32; SOM ₹248 crore in FY32 (model output; inputs cited in Section 12).

**Pitfalls.**
- Circular sizing: valuing the software wallet with your own price list alone. Always add an independent market check.
- Adjacent wallets with no build-up.
- Treating TAM as the target. The target is SOM, built bottom-up from customers and revenue per customer.

**Done when.** A reviewer can rebuild the base case and each segment count from the tables.

### Section 4: Digital adoption and the forces behind it

**Purpose.** Show how far the market has adopted the product category today, and which forces will push adoption.

**Lead sentence pattern.** "[Who] is driving adoption: [force 1] and [force 2] now set deadlines and formats that [non-adopters] struggle to meet."

**Required contents.**
- An adoption estimate (share using nothing, basic tools, legacy products, modern products), with the signals behind it.
- Current spend ranges.
- A forces table: Force · What it asks of the customer · Status · Effect on demand.
- The size of the money flow the forces touch (for example, insurance claims paid in a year).

**Method.** Prefer regulators and official dashboards. For each force, write what the customer must now *do*; that is what creates demand.

**Worked example.** IRDAI's 1-hour cashless and 3-hour discharge rule; the National Health Claims Exchange; the GI Council common empanelment (about 1,000 hospitals joined, 6,000+ registered by December 2025, NABH entry level as minimum); PM-JAY volumes; ABDM registries (4.17 lakh facilities on the registry, July 2025); the Digital Health Incentive Scheme (treated as upside until its current terms are confirmed); the ₹299 outpatient app. In FY25 insurers settled 3.26 crore health claims worth about ₹94,248 crore, with cashless at 66% of claim value (sources in Section 12).

**Pitfalls.**
- Attributing a statistic to the wrong programme. The Jio study first linked "about 1,000 joined, 6,000+ registered" to the claims exchange; the source tied it to the common empanelment.
- Counting incentive schemes in the base case.

**Done when.** Each force names a concrete customer action and has a dated source.

### Section 5: Competition and right to win

**Purpose.** Map the alternatives the customer has today (including doing nothing), and test whether the company can win.

**Lead sentence pattern.** "The market is [fragmented / concentrated]: [evidence]. No player [combines X, Y and Z], so the company should [stance]."

**Required contents.**
- A competitor table: Player · Who it serves · Deployment and price · How it sells · Strengths · Weaknesses for this segment. Include government or free alternatives and "do nothing / paper".
- A right-to-win table: Asset or gap · Evidence · How it helps or hurts · What to do.

**Method.**
- Price signals from public listings, labelled "listing price".
- Note a company's investments in adjacent firms: they can turn a competitor into a partner.
- Count competitors where possible (for example, the number of products listed on a marketplace) to show fragmentation.

**Worked example.** About 180 cloud hospital-management products listed on one marketplace; local vendors at ₹1,500–7,000 a month; Insta by Practo at 1,250+ centres in 22+ countries, listed at about US$25 per user a month; legacy on-premise suites at ₹15–40 lakh one-time; the ₹299 government outpatient app. KareXpert, with a Reliance investment and 520+ hospitals, was treated as the likely product partner rather than a rival (sources in Section 12).

**Pitfalls.** Listing competitors without saying what gap each leaves open; assuming the parent brand is enough.

**Done when.** The section ends with a clear stance (build, partner or buy; where to compete; where not to).

### Section 6: Customer pain points and the value case

**Purpose.** Show who in the customer organisation feels which pain, how severe it is, and what the solution is worth in money.

**Lead sentence pattern.** "A [typical customer] gains about [₹ benefit] a year for an all-in cost of [₹ cost], a [N×] return with payback in [months]; even at half the benefit the return is [N×]."

**Required contents.**
- A pains-by-persona table: Who feels it · Biggest pain · Severity · Willingness to pay · What the solution changes. Include the economic buyer, daily users and indirect parties.
- A return-on-investment table for a small and a large customer: each benefit line, how it is calculated, total benefit, each cost line, return, return at half benefit, payback.

**Method.**
- Customer revenue = units × utilisation × 365 × revenue per unit-day × other-revenue uplift.
- Benefit lines are percentages of revenue, or of the part of revenue affected (for example, insured revenue), or staff time × cost.
- Cost = software + bundle + onboarding spread over 3 years.

**Worked example.**

| ₹ lakh a year | 30 beds | 75 beds |
|---|---|---|
| Billing leakage recovered (1% of revenue) | 5.6 | 23.5 |
| Fewer claim deductions (1.5 points of insured revenue) | 3.0 | 17.6 |
| Faster claim cash (15 days at 12%) | 1.0 | 5.8 |
| Staff time freed (1.5 / 3 FTE) | 4.5 | 9.0 |
| Pharmacy expiry and pilferage | 1.1 | 4.7 |
| **Total benefit** | **15.2** | **60.6** |
| **Total cost** | **3.6** | **8.2** |
| Return / at half benefit | 4.2× / 2.1× | 7.4× / 3.7× |

(Model output; drivers rated Low in the register.)

**Pitfalls.** Benefits with no driver; ignoring the economic buyer's view; presenting a soft benefit (patient experience) as money.

**Done when.** The return holds above 2× at half the benefit, and every line has a stated driver.

### Section 7: Pricing, packaging and commercial terms

**Purpose.** Set the pricing metric, price points, tiers and commercial terms.

**Lead sentence pattern.** "Price per [unit] per month in [N] tiers, from [₹] to [₹]. A typical customer on the recommended tier pays [₹] a year, [position] in the market range, and gets [key module] that cheaper tools lack."

**Required contents.**
- A pricing-metric decision table (Option · Verdict · Reason).
- A price benchmark table (Benchmark · Price · Source).
- A tier table: Tier · List price · Onboarding fee · What it includes · Expected share of sales.
- A "what typical customers pay" table.
- Commercial terms: minimums, prepay discount, price lock, bundle, financing, partner commission and clawback, value-added services.

**Method.** Anchor the recommended tier against both an independent market range and the customer ROI. The recommended tier holds the module that addresses the top pain.

**Worked example.** Essential ₹500, Growth ₹850, Advanced ₹1,250 per bed a month; onboarding ₹25,000–50,000; minimum 10 beds; 10% off for annual prepay; price fixed for 3 years; connectivity bundle ₹2,999 a month; partners earn 20% of year-1 fees with clawback if the customer leaves within 6 months.

**Pitfalls.** Per-user pricing in markets where adding staff is the goal; tiers that put the key value module in the top tier only.

**Done when.** The typical bill sits inside the market range and below one-third of the customer's yearly benefit.

### Section 8: Unit economics

**Purpose.** Prove a single customer is profitable, by channel, in the launch year and at steady state.

**Lead sentence pattern.** "By [steady-state year] each customer repays its all-in acquisition cost of [₹] in about [months] and returns [N×] that cost in gross profit over five years. The launch year is weaker ([payback], [ratio]) because [reason]."

**Required contents.**
- A measures table: ARPA · gross margin · blended CAC · net implementation cost · all-in acquisition cost · payback · churn · 5-year LTV · LTV:CAC, for launch year and steady state, with guardrails.
- A channel table: share of new customers over time · CAC · all-in cost · payback · LTV:CAC.
- One line on net revenue retention.

**Method.** See Section 6 formulas. Net implementation cost = implementation cost − onboarding fee collected.

**Worked example.** FY28 payback 9.9 months, LTV:CAC 5.0×; FY30 payback about 6.3 months, LTV:CAC 8.8×; net revenue retention about 95%. Channels in FY30: partners ₹88,600 all-in (6.1 months), ecosystem referrals ₹60,300 (4.2 months), direct ₹1.21 lakh (8.4 months) (model output).

**Pitfalls.** Leaving implementation cost out of CAC; reporting only blended figures; using undiscounted lifetime value with no time limit (cap it at 5 years).

**Done when.** Every channel is shown, guardrails are stated, and any miss is explained.

### Section 9: Go-to-market, onboarding and implementation

**Purpose.** Define who you sell to first, through which channels, with which playbook, and how each customer goes live.

**Lead sentence pattern.** "Sell through [lead channel], use [ecosystem] to open doors, and keep [direct sales] for [larger customers]. Every customer goes live in [N] days on one playbook."

**Required contents.**
1. **Ideal customer profile and beachhead:** a one-sentence profile; named pilot clusters (regions); selection criteria; a note that clusters are to be confirmed with data in the first 30 days.
2. **Channels table:** Rank · Channel · Who · Role · Economics.
3. **An analogue:** how a comparable product scaled with similar customers.
4. **Sales playbook:** numbered steps from lead to value review, with cycle length and the decision-maker.
5. **Partnerships to sign first:** Partner · What we get · What they get.
6. **Onboarding journey:** Day · Step · Owner · Done when.
7. **Implementation model:** who does what, the capacity maths, quality controls, the support model.

**Method.** Implementers needed = new customers a year ÷ go-lives per implementer a year.

**Worked example.** Ideal customer: an owner-run hospital with 10–50 beds, at least 30% of revenue from schemes or insurers, on paper or billing-only software, in a town with Jio coverage. Pilot clusters: Pune–Nashik, Lucknow–Kanpur, Hyderabad–Warangal. Playbook entry point: a free 2-hour claims audit on the last 30 discharges. 14-day go-live with a 3-day parallel run. About 25 go-lives per implementer a year.

**Pitfalls.** Channels with no economics; no capacity maths; an onboarding plan with no owners.

**Done when.** Peak-year volume fits inside implementation capacity, and each onboarding step has an owner and a completion test.

### Section 10: Five-year projections, scenarios and sensitivity

**Purpose.** Show the financial case: revenue, costs, EBITDA, cash need, and how robust they are.

**Lead sentence pattern.** "In the base case the company reaches [customers] and [revenue] by [year]. EBITDA turns positive in [year]; peak funding is [amount] in [year]; cumulative cash turns positive in [year]. [Drivers] move the result most."

**Required contents.**
1. **Base-case P&L table**, years as columns: customers at start, new, lost, at end; ARPA; subscription, onboarding and value-added revenue; total revenue; gross profit; sales and marketing; implementation; product and engineering; G&A; EBITDA; cumulative cash; contribution margin; memo lines for revenue booked elsewhere (for example, the bundle).
2. **Fixed-cost build-up:** for each fixed line, the team and non-people costs it pays for in the first and last year, and the conditions that must hold.
3. **Scenarios table:** drivers and results for conservative, base and aggressive.
4. **Sensitivity table:** each driver's low and high case and the final-year EBITDA for each. Include fixed costs.
5. **Funding gates table:** Gate · Period · Release · What it buys · Criteria for the next tranche. Tranches sum to peak funding.
6. **KPIs:** leading indicators (pipeline, conversion, days to go-live, usage, module adoption) and lagging indicators (customers live, recurring revenue, retention, churn, contribution margin, NPS).

**Method.** Run `model/gtm_model.py`. Customers lost = churn × opening base + (churn ÷ 2) × new customers. Onboarding fees carry no margin when they offset implementation costs.

**Worked example (revised plan, model output).**

| ₹ crore | FY28 | FY29 | FY30 | FY31 | FY32 |
|---|---|---|---|---|---|
| Hospitals at year end | 555 | 1,898 | 3,799 | 5,794 | 7,755 |
| Total revenue | 8.7 | 39.3 | 94.2 | 166.3 | 247.6 |
| Gross profit | 3.5 | 20.2 | 54.1 | 102.4 | 158.8 |
| Operating costs | 38.5 | 55.0 | 65.9 | 71.8 | 75.7 |
| EBITDA | −35.0 | −34.8 | −11.8 | 30.6 | 83.1 |
| Cumulative cash | −43.0 | −77.8 | −89.6 | −59.0 | 24.0 |

Scenarios in FY32: conservative 4,300 hospitals and ₹10 crore EBITDA (peak funding ₹123 crore); base 7,755 and ₹83 crore (₹90 crore); aggressive 11,294 and ₹156 crore (₹75 crore). Funding gates: ₹25 / ₹35 / ₹30 crore.

**Pitfalls.**
- Fixed costs as a one-line guess with no team build-up.
- Sensitivity that omits fixed costs.
- Roadmap headcount that the cost lines cannot pay for.
- Tranches that do not sum to peak funding.

**Done when.** Every line reconciles to the model, fixed costs have a build-up, sensitivity covers all major drivers, and tranches equal peak funding.

### Section 11: Risks and mitigations

**Purpose.** Name what could break the plan, how you would see it early, and what you would do.

**Lead sentence pattern.** "The [two] risks most likely to break the plan are [risk A] and [risk B]; both are tested in the pilot before larger funding is released."

**Required contents.** A risk table: Risk · Likelihood · Impact · Early warning · Mitigation. Cover demand and willingness to pay, delivery capacity, retention, partner dependence, data and compliance, payer or regulatory change, and any new risk a revision creates.

**Worked example.** Seven risks, including the one added when fixed costs were halved: "the halved fixed-cost base leaves product and partner teams too thin", with early warnings (integration releases slip, partner backlog, ageing support tickets) and mitigations (roadmap service levels from the product partner, shared-services agreements).

**Pitfalls.** Generic risks with no early-warning signal; mitigations that are not actions.

**Done when.** Each risk has a measurable early warning and a concrete mitigation.

### Section 12: Sources

**Purpose.** Let a reviewer check every fact.

**Required contents.** Grouped lists (market and economics; regulation and payers; adoption, prices and competitors; the company and comparables). Each entry: descriptive title, link, date. Mark any source that could not be opened, and say what still needs confirming.

**Pitfalls.** Citing search results you did not open; missing dates; hiding sources that could not be verified.

**Done when.** Every fact in the document traces to a listed source, and unverified items are flagged.

---

## 5. Executive deck blueprint

**Format.** 12–15 slides, 16:9, presentable in about 20 minutes. Action titles. One idea per slide. A source line on every slide with facts. Dark cover and closing slide, light content slides, one accent-coloured "why now" slide.

| # | Slide | Title pattern | Content | Backup section |
|---|---|---|---|---|
| 1 | Cover | "Building [company]'s [segment] business" | Subtitle, date, conventions | 1 |
| 2 | Executive summary | "[Enter through X], [win on Y], and [scale through Z]" | 5 recommendation rows, each with one number; the decision asked | All |
| 3 | Market opportunity | "About [N] [customers] have [criterion], [share] of all [customers]" | Big number, size-band bars, TAM / SAM / SOM bars | 3 |
| 4 | Why now | "[Force] is [changing], and [customers] that cannot [act] will [lose]" | Four fact cards, one gap statement | 4 |
| 5 | Segments | "[N] segments; [beachhead] is the beachhead" | Segment table with role in the plan | 3 |
| 6 | Customer problem and value | "[Customers] lose most at [X]; fixing that returns about [N×]" | Pains table plus the ROI stack | 6 |
| 7 | Competition and positioning | "Competitors are [many but small]; none [combines X, Y, Z]" | Alternatives table, positioning statement | 5 |
| 8 | Right to win | "[Company]'s edge is [A, B]; it must add [C, D]" | What it brings vs what it must build | 5 |
| 9 | Offer | "One [metric] subscription in [N] tiers, with [bundle] in the box" | Tier cards, terms, typical bill | 7 |
| 10 | Unit economics | "Each customer repays its acquisition cost in about [N] months" | KPI tiles, channel table, guardrails | 8 |
| 11 | Go-to-market | "Start in [N] clusters, sell through [channel], and use [ecosystem] for leads" | 2×2: where, channels, how we sell, partnerships | 9 |
| 12 | Onboarding and implementation | "Each customer goes live in [N] days; [partners] do the work and [company] owns quality" | Day-by-day journey, who does what, capacity | 9 |
| 13 | Roadmap | "Three phases, with funding released only when each gate is met" | Phase cards with gates, KPI strip | 10 |
| 14 | Financials | "Base case: [customers] and [revenue] in [year]; EBITDA turns positive in [year]" | Revenue bars, EBITDA and customer rows, scenarios, sensitivity | 10 |
| 15 | Risks and decision | "Approve [₹] for the pilot now, within a [₹] plan released gate by gate" | Top risks, first 90 days, the decision | 10, 11 |

**Design rules (practitioner guidance).** Body text never below 24 px on a 1920 × 1080 slide; four or five type sizes; one dark, one light and one or two accent colours; text contrast of at least 4.5:1; colour never carries meaning alone (add the word); tables instead of long bullet lists; no paragraph text on slides.

---

## 6. Formula sheet and definitions

| Term | Formula or definition |
|---|---|
| TAM (total addressable market) | Σ customers in all segments × (software wallet + adjacent wallet) |
| SAM (serviceable available market) | Σ customers in served segments × (1 − share locked in) × (software wallet + bundled service) |
| SOM (serviceable obtainable market) | The plan's final-year revenue, built bottom-up |
| ARPA (average revenue per account) | Blended price per unit × (1 − average discount) × average units × 12; grows by price increases and upgrades |
| Gross margin | (Subscription revenue − hosting, support, licence or royalty, messaging) ÷ subscription revenue |
| CAC (customer acquisition cost) | Σ channel CAC × channel share; falls each year with referrals and brand |
| Net implementation cost | Implementation cost per customer − onboarding fee collected |
| All-in acquisition cost | CAC + net implementation cost |
| Payback (months) | All-in acquisition cost ÷ (ARPA ÷ 12 × gross margin) |
| 5-year LTV | Σ over 5 years of ARPA × gross margin × share of customers still active, with ARPA growth |
| LTV : CAC | 5-year LTV ÷ all-in acquisition cost |
| Logo churn | Share of customers who leave in a year |
| Net revenue retention | (1 + ARPA growth) × (1 − churn) |
| Customers lost in a year | churn × opening customers + (churn ÷ 2) × new customers |
| Contribution margin | Gross profit − acquisition spend − implementation cost |
| EBITDA | Gross profit − sales and marketing − implementation − product and engineering − G&A |
| Peak funding | The lowest point of cumulative cash, including pre-launch spend |
| Customer revenue (ROI case) | Units × utilisation × 365 × revenue per unit-day × other-revenue uplift |
| Customer return (ROI) | Total yearly benefit ÷ (software + bundle + onboarding ÷ 3) |
| Implementers needed | New customers a year ÷ go-lives per implementer a year |
| Market-size method A | Total providers × share in scope |
| Market-size method B | Total capacity × share of capacity in scope ÷ average size |

---

## 7. Dependency map: what to update when an input changes

When you change a model input, rerun the model, then update every place below that shows an affected output. This map came from the Jio revision that halved fixed costs, which changed four slides and four document sections.

| Model output | Deck slides | Backup sections |
|---|---|---|
| Market counts, segments | 2, 3, 5 | 1, 2, 3 |
| TAM / SAM / SOM | 3 | 3 |
| Customer ROI | 2, 6 | 2, 6 |
| Price points, tiers | 2, 9 | 2, 7 |
| Unit economics | 10 | 2, 8 |
| Customers live by year | 2, 13, 14 | 9, 10 |
| Revenue by year | 2, 3, 14 | 1, 3, 10 |
| EBITDA, first positive year | 2, 14 | 1, 10 |
| Peak funding, tranches | 2, 13, 15 | 1, 10 |
| Fixed costs, headcount | 13, 14 | 2, 10, 11 |
| Sensitivity results | 14 | 10 |
| Any revision | — | Header revision note |

**Procedure.**
1. Rerun the model and save its output.
2. List every headline figure that changed (old → new).
3. Search the deck and the document for each old figure, and replace it.
4. Check knock-on items that are not numbers: titles ("the first EBITDA-positive year"), risk tables, staffing, the cover email.
5. Add a dated revision note.
6. Regenerate the Word and PDF copies.

---

## 8. Quality checklist before you submit

**Answer and story**
- [ ] The executive summary states 3–5 recommendations, each with a number, and the decision asked for.
- [ ] Slide titles alone tell the story.
- [ ] Every backup section starts with its answer.

**Choices**
- [ ] Segment, pricing metric, channel and implementation model each name a rejected option.
- [ ] The beachhead and the segments you will not chase are explicit.

**Evidence**
- [ ] Every fact has a dated source that you opened.
- [ ] Market size uses at least two methods and shows a range.
- [ ] Every model input is in the assumptions register, with a confidence rating.
- [ ] Low-confidence assumptions are linked to pilot tests.

**Numbers**
- [ ] All numbers come from the one model run.
- [ ] Deck, document and email quote the same figures.
- [ ] Unit economics meet the guardrails by steady state, or misses are explained.
- [ ] Sensitivity covers volume, price, churn, acquisition cost **and fixed costs**.
- [ ] Funding tranches sum to peak funding.
- [ ] Headcount on the roadmap is affordable within the cost lines.
- [ ] Implementation capacity covers peak-year new customers.

**Honesty**
- [ ] Limits on the data are stated plainly (public sources, no internal data, time limits).
- [ ] Incentives and unconfirmed schemes are left out of the base case.
- [ ] Unverified sources are flagged.

**Delivery**
- [ ] Links work for the reader, and Word and PDF copies are attached.
- [ ] Prices state whether tax is included; units and fiscal years are defined.
- [ ] Length fits the brief (if not, say why).

---

## 9. Lessons learned from the Jio case

Each lesson records what happened, why it mattered, and the rule it produced. Lessons 1–8 are findings from reviewing the Jio study; they are this manual's own record, not external sources.

| # | What happened | Why it mattered | Rule |
|---|---|---|---|
| 1 | A search snippet linked "about 1,000 hospitals joined, 6,000+ registered" to the claims exchange; opening the article showed it referred to the insurers' common empanelment. | A misattributed fact on a "why now" slide undermines the whole argument. | Open every page you cite. Do not cite snippets. |
| 2 | The sizing wallets were inputs to TAM and SAM but were not in the assumptions register, and had no build-up. | A reviewer asked how they were calculated; there was no written logic. | Every model input gets a register row and a build-up. |
| 3 | Fixed costs (product and engineering; G&A and partner programme) were one register row labelled "team estimate", rated Medium. | They were 72–87% of operating costs: the biggest cost block had the weakest support. | Build fixed costs from people × loaded cost + non-people costs; rate judgement Low. |
| 4 | The sensitivity table left out fixed costs. | At ±20%, fixed costs swung FY32 EBITDA by ₹29 crore and peak funding by ₹78 crore, more than acquisition cost did. | Include every cost line above 10% of operating costs in the sensitivity. |
| 5 | The roadmap showed about 350 staff by FY30, which the cost lines could not pay for. | Non-financial numbers must reconcile with the P&L. | Reconcile headcount with cost lines after every change. |
| 6 | The backup document was only reachable through a side panel; the reader could not reopen it. | A deliverable the reader cannot open is a failed deliverable. | Always share a direct link and attach Word and PDF copies. |
| 7 | The software wallet was set partly from the company's own price list. | Circular logic: the price list "proved" the market that justified the price list. | Pair every internal benchmark with an independent one. |
| 8 | Halving fixed costs changed the funding ask from ₹170 crore to ₹90 crore and needed new conditions (partner funds core development; shared services for back office). | A big change to inputs changes what must be true. | When you change an assumption, write down the conditions that make the new value realistic, and add a risk if they fail. |
| 9 | The backup document reached about 25 pages against an 8–12 page target, mostly because of wide tables. | Long documents are skimmed. | Keep the main document to target; move long tables to an appendix tab. |

---

## 10. Assumptions behind this manual

The guidance in this manual rests on these assumptions. If one is wrong for your study, adjust as shown.

| Assumption | If it is wrong | How to adjust |
|---|---|---|
| The market has many small business customers (thousands to tens of thousands). | For enterprise markets with tens or hundreds of large customers, partner-led distribution and per-unit self-serve pricing matter less. | Use account-based selling, longer sales cycles, named-account lists instead of segment counts, and deal-level economics. |
| The product already exists, or is assumed available. | If the company must build it, product cost and time to market dominate. | Add a build-vs-buy-vs-partner section, a product roadmap and development costs; push revenue out by the build time. |
| Public data is the main evidence and internal data is unavailable. | With internal data, many Low assumptions become Medium or High. | Replace estimates with internal figures and re-rate confidence; keep the register. |
| Customers buy on measurable money gains. | In consumer markets or for mandated purchases, the value case is about convenience, brand or compliance. | Replace the ROI case with willingness-to-pay research, adoption curves or compliance deadlines. |
| The evaluator wants a recommendation and a funded plan. | If the brief asks for options only, a single recommendation may overreach. | Present two or three options with criteria, then a recommendation. |
| Fiscal years, currency and unit conventions follow India. | Elsewhere, lakh and crore confuse readers. | Use millions and billions and the local fiscal year; keep the conventions block in Section 1. |

---

## 11. Worked example at a glance

Jio small-hospital study, revised plan of 23 November 2026 (fixed costs halved). Figures are model outputs unless a source is named.

| Item | Value |
|---|---|
| Target market | Private hospitals with fewer than 100 beds in India |
| Customers in scope | About 35,000 (range 25,000–40,000); core market 29,600 with 10–100 beds |
| Beachhead | About 11,100 insured nursing homes with 10–50 beds |
| TAM / SAM / SOM (FY32) | ₹1,797 crore / ₹1,096 crore / ₹248 crore |
| Customer return | 4.2× for 30 beds (2.1× at half benefit); 7.4× for 75 beds |
| Pricing | ₹500 / ₹850 / ₹1,250 per bed a month; Growth tier recommended |
| Unit economics (FY30) | ARPA ₹2.79 lakh; gross margin 62%; payback about 6.3 months; LTV:CAC 8.8× |
| Lead channel | Certified local partners, 60% of new hospitals by FY31 |
| Go-live | 14 days (21 with insurance links) |
| FY32 base case | 7,755 hospitals; ₹248 crore revenue; ₹83 crore EBITDA |
| First EBITDA-positive year | FY31 |
| Peak funding | ₹90 crore (FY30); tranches ₹25 / ₹35 / ₹30 crore |
| Fixed costs | Product and engineering ₹17.5–27.5 crore; G&A and partner programme ₹5–9 crore a year |
| Jio business team | About 30 / 80 / 150 people by the end of the pilot, scale and national phases |

---

## 12. Sources

Sources behind the factual figures in the worked example. All were used for the Jio study in November 2026. Practitioner guidance in this manual has no single source and is marked as such in the text.

**Market size and hospital economics**
- [NIPFP Working Paper 254: private hospitals by bed size, ROHINI data](https://www.nipfp.org.in/media/medialibrary/2019/02/WP_254_2019.pdf) (2019)
- [Institut Montaigne: Private healthcare in India, citing 43,486 private hospitals and 1.18 million beds](https://www.institutmontaigne.org/en/expressions/private-healthcare-india-boons-and-banes)

**Regulation, schemes and payers**
- [ThePrint: IRDAI master circular, 1-hour cashless and 3-hour discharge](https://theprint.in/economy/cashless-claims-within-an-hour-and-discharge-from-hospital-in-3-hours-says-irdais-master-circular/2107998) (May 2024)
- [Financial Express interview with the GI Council chairman on NHCX and common empanelment](https://www.magzter.com/ar/stories/newspaper/Financial-Express-Hyderabad/CLAIMS-EXCHANGE-WILL-END-INSURERHOSPITAL-FRICTION) (8 December 2025)
- [GI Council: Common Empanelment Process for hospitals](https://commonpanel.gicouncil.in/CEP_Hospital_03042026.pdf) (April 2026)
- [PIB Fact Check on PM-JAY empanelled hospitals, via LatestLY](https://www.latestly.com/social-viral/fact-check/is-the-number-of-empanelled-hospitals-under-ayushman-bharat-dropping-pib-fact-check-calls-news-report-headline-misleading-7044116.html) (August 2025)
- [Drishti IAS summary of the NHA Annual Report 2024–25](https://www.drishtiias.com/daily-updates/daily-news-analysis/ayushman-bharat-and-universal-health-coverage/print_manually) (October 2025)
- [The Week (PTI): ABDM figures given to the Lok Sabha](https://www.theweek.in/wire-updates/national/2025/08/01/del53-lsq-health-record.html) (1 August 2025)
- [PIB: launch of e-Sushrut@Clinic](https://pib.gov.in/PressReleasePage.aspx?PRID=2278996) (29 June 2026)
- [IndiaMedToday on the IRDAI FY25 annual report](https://indiamedtoday.com/record-health-insurance-claims-settled-in-fy25-average-payout-per-claim-declines/) (January 2026)
- [KNN India: FY25 health claims](https://knnindia.co.in/news/newsdetails/sectors/others/health-insurance-payouts-rise-slower-than-claims-allude-to-inefficiencies-in-settlement-irdai-data)

**Prices and competitors**
- [OneCity: hospital management software cost in India](https://onecity.co.in/blog/hospital-management-software-cost-india/) (June 2026)
- [Techjockey: cloud hospital management software listings](https://www.techjockey.com/category/hospital-management-software/cloud?page=6)
- [Insta by Practo company page](https://www.linkedin.com/showcase/insta-by-practo)
- [SaaSworthy: Insta HMS price per user](https://www.saasworthy.com/product/clinizy-care/pricing)
- [GetApp: KareXpert](https://www.getapp.sg/software/2049133/smart-hospital)
- [YourStory: Reliance (RIIHL) investment in KareXpert](https://yourstory.com/companies/karexpert/amp)

**The company and comparables**
- [TelecomTalk: Jio fixed broadband 28.6 million, AirFiber 14 million](https://telecomtalk.info/jioairfiber-crosses-14million-drives-75broadband-additions/1009792/) (June 2026 quarter)
- [5paisa: Jio Platforms customers from the DRHP](https://www.5paisa.com/blog/jio-platforms-by-the-numbers-5244-crore-customers-2685-crore-5g-users-and-its-network-scale) (2026)
- [JioHealthHub](https://healthhub.jio.com/healthhub/)
- [SoftwareSuggest: Marg ERP users and partner centres](https://www.softwaresuggest.com/marg-pharma-distribution)
- [Inc42: HealthPlix revenue, FY25](https://inc42.com/company/healthplix/overview/)

**Not verified.** The Digital Health Incentive Scheme's terms after Corrigendum 6 (November 2025) could not be confirmed; the plan treats the scheme as upside only.

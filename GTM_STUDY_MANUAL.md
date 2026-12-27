# GTM Study Manual

**A practitioner's manual for building a go-to-market (GTM) strategy, business plan and backup document**

Version 1.1 · December 2026 · Worked example: Telecom Leader (a placeholder for a leading Indian telecom provider) entering India's small-hospital software market (hospitals with fewer than 100 beds)

Version 1.1 adds 14 data charts drawn from the financial model and 26 diagrams (process flows, decision trees, mind maps, 2×2 grids and roadmaps). Section 1.4 explains which visual to use for which job; Section 13 lists them all.

---

## Summary

A GTM study answers one question for a decision-maker: **where should we play, how will we win, and is it worth the money?** This manual sets out the method used to build the Telecom Leader small-hospital study, so that the same method can be reused for any company, product or segment.

The method rests on three ideas:

1. **Answer first, then prove it.** The executive deck states the recommendation and the decision asked for. The backup document holds every assumption, calculation and source, so that a reviewer can test the answer.
2. **One model, one set of numbers.** Every figure in the deck and the backup document comes from a single financial model (`model/gtm_model.py`). When an input changes, rerun the model and update every place the number appears.
3. **Make choices and show the trade-offs.** A strategy is a set of choices: one beachhead segment, one pricing metric, one lead channel. For each, name the option you rejected and why.

The manual has six working parts:

| Part | What it gives you | Where |
|---|---|---|
| 15 GTM principles | The rules behind every choice in the study | Section 2 |
| 10-step workflow | The order of work, from brief to delivery | Section 3 |
| Backup document blueprint | All 12 sections: purpose, required tables, methods, worked example, pitfalls | Section 4 |
| Executive deck blueprint | The 15-slide storyline and how it maps to the backup document | Section 5 |
| Formulas, dependency map, checklist, lessons learned | The tools that keep the numbers right and consistent | Sections 6–9 |
| Visual toolkit | Which chart or diagram to use for which job, with 14 charts and 26 diagrams from the Telecom Leader case | Sections 1.4, 4 and 13 |

The map below shows how the parts fit together.

<!-- diagram: d01_manual_map -->
```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#0f4a96", "primaryTextColor": "#ffffff", "cScale0": "#0f4a96", "cScaleLabel0": "#ffffff", "cScale1": "#257de0", "cScaleLabel1": "#ffffff", "cScale2": "#84b9f3", "cScaleLabel2": "#191919", "cScale3": "#1b64be", "cScaleLabel3": "#ffffff", "cScale4": "#c9dcf5", "cScaleLabel4": "#191919", "cScale5": "#5a9be8", "cScaleLabel5": "#191919", "cScale6": "#0f4a96", "cScaleLabel6": "#ffffff", "cScale7": "#257de0", "cScaleLabel7": "#ffffff", "cScale8": "#84b9f3", "cScaleLabel8": "#191919", "cScale9": "#1b64be", "cScaleLabel9": "#ffffff", "cScale10": "#c9dcf5", "cScaleLabel10": "#191919", "cScale11": "#5a9be8", "cScaleLabel11": "#191919"}}}%%
mindmap
  root((GTM study))
    Principles
      15 rules behind every choice
    Workflow
      10 steps from brief to delivery
    Financial model
      One source for every number
      Charts drawn from the model
    Backup document
      12 sections
      Assumptions register
    Executive deck
      15 slides with action titles
    Controls
      Formula sheet
      Dependency map
      Quality checklist
```
<!-- /diagram -->

*Diagram 1. The parts of a GTM study, and where this manual covers each one.*

Files in this repository:

| File | Use |
|---|---|
| `GTM_STUDY_MANUAL.md` | This manual |
| `TEMPLATES.md` | Blank tables for every section of the backup document |
| `PROMPT_TEMPLATE.md` | A reusable prompt to brief an AI research tool, plus follow-up prompts for checking the work |
| `model/gtm_model.py` | The financial model: sizing, customer ROI, five-year projection, unit economics, scenarios, sensitivity |
| `model/make_charts.py` | Draws the 14 data charts in `assets/charts/` from the model, so every chart matches the numbers |
| `assets/diagrams/` | The 26 diagrams as editable Mermaid text (`.mmd`), with PNG copies for slides and Word |
| `tools/sync_diagrams.py` | Copies each `.mmd` file into this manual and, if asked, redraws the PNG copies |

**How to read the sources in this manual.** The principles and methods are practitioner guidance: they come from experience, not from a single published source, and are marked as such where it matters. Every factual figure in the worked example (market counts, regulations, prices, company facts) is cited in Section 12. Every figure produced by the model is marked "model output".

**How to read the visuals.** *Figures* are data charts drawn by `model/make_charts.py` from the worked-example model, so their numbers are model outputs. *Diagrams* are process flows, decision trees, mind maps, 2×2 grids and roadmaps written in Mermaid, a text format that GitHub draws as a picture inside Markdown files ([GitHub Docs: Creating diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)). Diagrams show method and logic; any number in a diagram comes from the model or from a source in Section 12. If your viewer shows code instead of a picture, open the PNG copy in `assets/diagrams/`.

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
9. [Lessons learned from the Telecom Leader case](#9-lessons-learned-from-the-telecom-leader-case)
10. [Assumptions behind this manual](#10-assumptions-behind-this-manual)
11. [Worked example at a glance](#11-worked-example-at-a-glance)
12. [Sources](#12-sources)
13. [List of figures and diagrams](#13-list-of-figures-and-diagrams)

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
| Backup document | Holds every assumption, calculation and source so the deck can be tested | 8–12 pages target (the Telecom Leader document grew to about 25 pages; see Section 9) |
| Financial model | The single source of every number | One script or spreadsheet |
| Charts and diagrams | Carry the key numbers and the logic, on slides and in the document | One or two per document section (Section 1.4) |
| Cover email | Shares the files, states limits on the data and asks for a meeting | 150–250 words |

### 1.3 The order of work

Research first, then the model, then the storyline, then the deck and the backup document, then verification. Do not open a slide template before you have the numbers: a polished layout with thin content is the most common failure in case studies (practitioner guidance; no single source).

<!-- diagram: d02_order_of_work -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart LR
  R["Research<br/>sourced, dated facts"] --> M["Model<br/>every number"]
  M --> S["Storyline<br/>titles only"]
  S --> D["Executive deck"]
  S --> B["Backup document"]
  D --> V{{"Verify"}}
  B --> V
  V -- passes --> X["Deliver<br/>links + Word + PDF"]
  V -- fails --> M
  X -. an input changes .-> M
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class M key
  class R,S,D,B,X,V soft
```
<!-- /diagram -->

*Diagram 2. The order of work. The model sits at the centre: a failed check or a changed input sends you back to it, never straight to the slides.*

### 1.4 Visual toolkit: which chart or diagram for which job

A GTM study persuades with a few numbers and a few structures. Choose each visual for the job it does, not for how it looks. The rules below are practitioner guidance; the chart rules follow a standard data-visualisation method (one axis per chart, colours in a fixed order, labels on the data, titles that state the finding).

**Data charts.** Draw them from the model with `model/make_charts.py`; never draw them by hand.

| Job | Chart | Why this form | Example |
|---|---|---|---|
| Show where several estimates land, and the range you use | Dots over a shaded range | Shows agreement and spread at once; a single bar would hide the uncertainty | Figure 1 |
| Compare counts across ordered size bands | Horizontal bars; out-of-scope band in grey | Lengths are easy to compare; grey marks "not a target" without a new colour | Figure 2 |
| Show TAM, SAM and SOM | Three bars on one axis | Nested circles mislead because readers judge area poorly; bars on one scale do not | Figure 3 |
| Choose a beachhead | Bubble chart: count × wallet, bubble area = serviceable market | Shows the trade-off between many small customers and fewer large ones | Figure 4 |
| Build up a customer value case | Waterfall | Each benefit adds visibly; the cost and the net gain close the story | Figure 5 |
| Position price against the market | Price lines over a shaded market range | Shows where each tier sits at every customer size | Figure 6 |
| Test unit economics by channel | Paired bars with the guardrail drawn, one panel per measure | Launch year vs steady state, each against its threshold | Figure 7 |
| Show a mix shifting over time | 100% stacked bars | Shares add to 100% each year | Figure 8 |
| Check capacity | Bars, with the formula in the subtitle | One number a year; the driver is visible | Figure 9 |
| Compare scenarios over time | Lines named at their ends | No legend to decode | Figure 10 |
| Show revenue and profit | Two panels, each with its own axis | One chart with two y-axes invents correlations; losses in red and profits in blue, with the sign printed | Figure 11 |
| Show the funding need | Cumulative cash line with the low point marked | The low point is the peak funding | Figure 12 |
| Show cost structure | Stacked bars with totals | Shows which cost line grows | Figure 13 |
| Rank what moves the result | Tornado chart, widest bar on top | Tells the pilot what to test first | Figure 14 |

**Diagrams ("smart art").** Write them as Mermaid text in `assets/diagrams/`, then run `python tools/sync_diagrams.py` to copy them into the manual.

| Job | Diagram | Mermaid type | Examples |
|---|---|---|---|
| Show the parts of a whole | Mind map | `mindmap` | Diagrams 1, 3, 12 |
| Show a process | Process flow, in rows of at most five steps | `flowchart` | Diagrams 2, 4, 17, 18, 24, 25 |
| Show a ranking or hierarchy | Stacked levels | `flowchart TB` | Diagram 5 |
| Show how a document or argument is built | Grouped blocks | `flowchart LR` with `subgraph` | Diagrams 6, 22 |
| Show how parts feed a result | Driver tree | `flowchart` with groups | Diagrams 8, 13, 15, 23 |
| Show a rule for choosing | Decision tree | `flowchart TD` with decision shapes | Diagrams 7, 10, 14 |
| Show cause and effect across steps | Three-column chain | `flowchart LR` with `subgraph` | Diagram 9 |
| Show positions on two criteria | 2×2 grid | `quadrantChart` | Diagrams 11, 21 |
| Show who does what | Role and channel map | `flowchart LR` | Diagram 16 |
| Show phases on a calendar | Roadmap | `gantt` | Diagram 19 |
| Show gates and release conditions | Gated flow | `flowchart TB` | Diagram 20 |
| Show how a piece of work evolved | Grouped timeline | `flowchart LR` with `subgraph` | Diagram 26 |

**Rules for every visual** (practitioner guidance):

1. **The title states the finding** as a sentence ("Every channel clears the guardrails by FY30"); the subtitle states the measure, the unit and the source.
2. **One message, one axis.** Two measures on different scales go in two panels, never on one chart with two y-axes.
3. **Colour by job.** One blue for a single series; blue, orange, aqua and yellow, in that order, for categories; grey for out of scope; red and blue only for loss and gain, with the sign printed so colour never carries meaning alone.
4. **Label the data directly.** Use a legend only when labels would collide. Do not print a number on every point.
5. **Say where each number comes from.** Mark model outputs as such; label judgement-based positions (for example, a 2×2 grid) "illustrative".
6. **Draw charts from the model.** When an input changes, rerun `python model/make_charts.py` and every chart updates.
7. **Keep diagrams small and as text.** About 12 boxes at most and five per row; text files can be edited, reviewed and versioned like code.
8. **Every visual earns its place.** If a sentence says it as well, drop the visual.

**How the files are produced.**

```bash
pip install matplotlib
python model/make_charts.py              # redraws assets/charts/*.png from the model
python tools/sync_diagrams.py            # copies assets/diagrams/*.mmd into this manual
python tools/sync_diagrams.py --render   # also redraws the diagram PNGs (needs Node.js and mermaid-cli)
```

---

## 2. The 15 GTM principles

Each principle has the same layout: what it means, why it matters, how to apply it, how it was applied in the Telecom Leader case, and a check you can run on your own work. These principles are practitioner guidance (no single source). Where a principle relies on a fact, the fact is cited.

<!-- diagram: d03_principles_map -->
```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#0f4a96", "primaryTextColor": "#ffffff", "cScale0": "#0f4a96", "cScaleLabel0": "#ffffff", "cScale1": "#257de0", "cScaleLabel1": "#ffffff", "cScale2": "#84b9f3", "cScaleLabel2": "#191919", "cScale3": "#1b64be", "cScaleLabel3": "#ffffff", "cScale4": "#c9dcf5", "cScaleLabel4": "#191919", "cScale5": "#5a9be8", "cScaleLabel5": "#191919", "cScale6": "#0f4a96", "cScaleLabel6": "#ffffff", "cScale7": "#257de0", "cScaleLabel7": "#ffffff", "cScale8": "#84b9f3", "cScaleLabel8": "#191919", "cScale9": "#1b64be", "cScaleLabel9": "#ffffff", "cScale10": "#c9dcf5", "cScaleLabel10": "#191919", "cScale11": "#5a9be8", "cScaleLabel11": "#191919"}}}%%
mindmap
  root((15 GTM principles))
    Story and choices
      1 Answer first
      2 Make choices, name what you rejected
      11 Explain why now
    Customer and market
      3 Test the right to win
      4 Sell the customer's economics
      5 One beachhead first
      9 Triangulate big numbers
    Business model
      7 Unit economics before the P&L
      8 Price on the value metric
    Distribution and delivery
      6 Distribution is the strategy
      12 Implementation is part of GTM
      13 Release funding in stages
    Rigour
      10 Separate facts, estimates, assumptions
      14 Stress-test the plan
      15 One model, reconciled everywhere
```
<!-- /diagram -->

*Diagram 3. The 15 principles grouped by the question they answer. The grouping is this manual's framing (practitioner guidance).*

### Principle 1: Answer first

**What it means.** Open with the recommendation and the decision you want, then give the evidence. Every slide title is a full sentence that states the "so what" (an *action title*), not a topic label.

**Why it matters.** Decision-makers read the first page and the titles. If the answer is buried, the study fails even when the analysis is right.

**How to apply it.**
- Write the executive summary first, as 3–5 recommendations, each with its headline number.
- Write all slide titles before any slide body. Read only the titles: they should tell the whole story.
- Start each section of the backup document with a sentence that gives that section's answer and its key number.

**Telecom Leader example.** Executive summary title: "Enter through insured nursing homes, win on claims, and scale through local partners." Each of the five summary rows carries one number: 11,100 hospitals in the beachhead, a 4.2× customer return, ₹850 per bed a month, 60% of new hospitals through partners, ₹248 crore revenue in FY32 (model output).

**Check.** Cover the slide bodies and read the titles aloud. Does a listener know what you recommend and why?

### Principle 2: Make choices and name what you rejected

**What it means.** For every major decision (segment, pricing metric, channel, implementation model), state the option you chose, the option you rejected, and the reason.

**Why it matters.** A list of everything the company *could* do is not a strategy. Evaluators test judgement, and judgement shows in trade-offs.

**How to apply it.** Use a three-column table: Option · Verdict · Reason. Keep at least one rejected option for every choice.

**Telecom Leader example.** Pricing metric: per bed per month was chosen. Per user (penalises adding staff), per transaction (unpredictable bills), one-time licence (cash barrier) and advertising-funded free software (small revenue pool, data-trust risk) were rejected, each with a reason.

**Check.** Can you point to a rejected option for segment, pricing, channel and implementation?

### Principle 3: Test the right to win, don't assume it

**What it means.** List the company's assets and check which ones actually help in this market, and which gaps it must close. A strong parent brand is not a right to win in a new segment by default.

**Why it matters.** The most common challenge from a panel is "why would *you* win this?" A study that assumes the answer looks naive.

**How to apply it.**
- Make two lists: "assets that help" (with evidence) and "gaps to close" (with the fix).
- For each asset, explain *how* it changes the customer's decision or your costs. If it changes neither, it is not an advantage.
- Look for assets inside the wider group, such as investments in adjacent companies.

**Telecom Leader example.** Assets: 28.6 million fixed-broadband premises including 14 million on fixed wireless (June 2026 quarter), about 52 crore customers, a parent-group investment in the hospital-software company KareXpert (520+ hospitals), and Telecom Leader's consumer health app holding ABHA health records (sources in Section 12). Gaps: no healthcare sales skills, no implementation capacity, and patient-data trust. Conclusion: partner for the product, own the customer, win on distribution and bundling.

**Check.** For each claimed advantage, can you name the customer behaviour or cost line it changes?

### Principle 4: Sell the customer's economics, not the product

**What it means.** Build the value proposition from the customer's profit and loss, not from a feature list. Show the money gained per year against the cost, for a typical small and a typical large customer.

**Why it matters.** Owners of small businesses buy on payback. A return figure, with its maths visible, is the strongest sales and evaluation tool.

**How to apply it.**
- Find where the customer loses money today (leakage, delays, waste, staff time).
- Convert each loss into a yearly figure with a stated driver.
- Divide total benefit by total cost (software, bundle, onboarding spread over 3 years).
- Stress-test: show the return at half the benefit.

**Telecom Leader example.** A 30-bed hospital gains about ₹15.2 lakh a year for an all-in cost of ₹3.6 lakh, a 4.2× return with payback in under 3 months; at half the benefit it is still 2.1× (model output; drivers in the assumptions register).

**Check.** Would the offer still pay back within a year if every benefit were half your estimate?

### Principle 5: Pick one beachhead before you scale

**What it means.** Start with the one segment where the pain is sharpest, the value shows fastest and customers can be reached in clusters. Expand only after that segment works.

**Why it matters.** Small teams cannot serve every segment well at launch. A clear beachhead focuses product, sales scripts and partner training.

**How to apply it.**
- Segment on two or three dimensions that change buying behaviour (size, payer mix, digital maturity).
- Score each segment on pain, ability to pay, reachability and competition.
- Name one beachhead, one "wave 2" segment, and segments you will *not* chase.

**Telecom Leader example.** Five segments. Beachhead: insured nursing homes with 10–50 beds (about 11,100), because claims losses are largest, they already file scheme claims online, and they cluster in towns. Wave 2: cash-led nursing homes. Not a target: micro units under 10 beds, where a government clinic app costs ₹299 a month (PIB, June 2026).

**Check.** Can you say in one sentence why the beachhead goes first, and which segment you are deliberately ignoring?

### Principle 6: In fragmented markets, distribution is the strategy

**What it means.** When there are tens of thousands of small customers, the cost and reach of selling and installing decide who wins, more than product features.

**Why it matters.** Direct field sales to small customers is usually too expensive. Local partners who already visit the customer can sell and implement at lower cost.

**How to apply it.**
- Rank channels by cost per customer and by reach.
- Design a partner programme: who, what they earn, certification, quality control, clawback.
- Keep direct sales for larger customers and reference accounts.
- Look for analogues: how did software for similar small businesses scale in this country?

**Telecom Leader example.** Certified partners (local IT firms, accounting-software resellers, equipment dealers, accreditation consultants) bring 60% of new hospitals by FY31. Analogue: Marg ERP reached more than 10 lakh users through 850+ partner and support centres (SoftwareSuggest).

**Check.** Do you know the cost of acquiring one customer in each channel, and which channel brings most of the volume?

### Principle 7: Unit economics before the P&L

**What it means.** Prove that one customer is profitable before you project thousands. Compute revenue per account (ARPA), gross margin, customer acquisition cost (CAC), payback, lifetime value (LTV) and churn, by channel.

**Why it matters.** A five-year P&L can look good while each customer loses money. Unit economics expose that.

**How to apply it.**
- Set guardrails before you look at results, for example payback of 12 months or less, LTV:CAC of at least 3×, churn of 12% a year or less (common small-business software benchmarks; practitioner guidance).
- Show launch-year and steady-state unit economics separately.
- Show every channel, and explain any channel that misses a guardrail.

**Telecom Leader example.** FY30: ARPA ₹2.79 lakh, gross margin 62%, all-in acquisition cost ₹90,200, payback about 6.3 months, LTV:CAC 8.8×. Direct sales misses the payback guardrail in FY28 (13 months) but is kept because larger hospitals pay 2–3× more (model output).

**Check.** Does every channel meet the guardrails by the steady-state year? If not, have you explained why it stays?

### Principle 8: Price on the metric that tracks customer value

**What it means.** Charge per unit that grows with the customer's revenue and with the value they get, such as beds, outlets, vehicles or seats that earn money.

**Why it matters.** The right metric makes pricing feel fair to small and large customers and grows revenue as customers grow.

**How to apply it.**
- List the candidate metrics and test each against fairness, predictability, ease of billing and growth.
- Benchmark against market prices and against the customer's ability to pay.
- Package three tiers: an entry tier, a recommended tier with the key value module, and an advanced tier.

**Telecom Leader example.** ₹500 / ₹850 / ₹1,250 per bed a month. The recommended Growth tier carries the insurance and claims desk, the module tied to the biggest pain. A 30-bed hospital pays ₹3.1 lakh a year, at the low end of the ₹3–12 lakh market range for 25–100 beds (OneCity, 2026).

**Check.** Does the recommended tier contain the feature that solves the top-ranked pain?

### Principle 9: Triangulate every big number and show the range

**What it means.** Estimate key numbers, especially the market size, in at least two independent ways, then pick a base case and show the range.

**Why it matters.** A single-method estimate is easy to attack. Two methods that roughly agree are hard to attack.

**How to apply it.**
- Method A: count of providers × share in scope.
- Method B: capacity (beds, seats, outlets) × share in scope ÷ average size.
- Method C: a floor check from a registry, scheme or network list.
- State the base case and why you chose it.

**Telecom Leader example.** Method A gave 39,750; Method B gave 25,250; the floor check (PM-JAY private empanelment, 14,194) supported the lower bound. Base case: 35,000 (range 25,000–40,000) (model output from NIPFP and CDDEP data).

**Check.** Could a reviewer rebuild your market size from the table alone?

### Principle 10: Separate facts, estimates and assumptions, and rate your confidence

**What it means.** Every number is one of three things: a sourced fact, an estimate derived from facts, or an assumption. Label each, and give each assumption a confidence rating.

**Why it matters.** Case studies are built under time and data limits. Being explicit about what is assumed turns a weakness into a test plan, and protects your credibility.

**How to apply it.**
- Keep an assumptions register: number · assumption · value · source or rationale · confidence (High / Medium / Low).
- Put **every model input** in the register, including cost lines and wallet sizes, not just the obvious ones.
- Rate an assumption Low unless you have a source or a build-up behind it.
- Link the pilot's targets to the Low-confidence assumptions, so the pilot tests them.

**Telecom Leader example.** 30 assumptions; 14 rated Low (mostly hospital economics, digital maturity and fixed costs). The pilot gates test the riskiest ones: go-live time, share of bills raised in the system, claim turnaround and retention.

**Check.** Is every input of the model listed in the register? (In the Telecom Leader case, two inputs were missing at first; see Section 9.)

### Principle 11: Explain why now

**What it means.** Show the external changes that make this the right moment: regulation, payer behaviour, technology, competitor moves.

**Why it matters.** "Why now" turns a reasonable idea into an urgent one, and explains why the market has not already been won.

**How to apply it.** Use a table: Force · What it requires of the customer · Status · Effect on demand. Prefer official sources.

**Telecom Leader example.**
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

**Telecom Leader example.** 14-day go-live (21 days with insurance links). One implementer handles about 25 go-lives a year, so 2,600 new hospitals a year need about 104 implementers across about 120 partner firms. Telecom Leader's own go-live team runs the first 50 go-lives to write the playbook.

**Check.** Does your peak-year volume fit inside your implementation capacity?

### Principle 13: Release funding in stages, against measurable gates

**What it means.** Ask for the first tranche only, inside a total envelope. Release each later tranche when the previous phase meets stated targets.

**Why it matters.** Leaders fund pilots more easily than full plans. Gates turn uncertain assumptions into checkpoints.

**How to apply it.**
- Split the plan into pilot, scale and national phases.
- For each phase: period, customers live, regions, channels, team, tranche, and gate criteria.
- Make the tranches add up to the model's peak funding.

**Telecom Leader example (revised plan).** ₹25 crore for the pilot, ₹35 crore for scale, ₹30 crore for national: ₹90 crore in total, equal to base-case peak funding (model output).

**Check.** Do the tranches sum to peak funding, and is every gate criterion measurable?

### Principle 14: Stress-test the plan and find the real levers

**What it means.** Run conservative, base and aggressive scenarios, and a one-at-a-time sensitivity on every major driver, **including fixed costs**.

**Why it matters.** Evaluators want to know what breaks the plan. Sensitivity shows which assumptions deserve the most attention.

**How to apply it.**
- Scenarios: change volume, price, churn and acquisition cost together.
- Sensitivity: change one driver at a time by a stated range and record the effect on final-year EBITDA and peak funding.
- Rank drivers by impact and say which ones the pilot must test.

**Telecom Leader example.** FY32 EBITDA (base ₹83.1 crore) ranges from ₹44 to ₹122 crore for ±30% new hospitals, ₹62–104 crore for ±15% price, ₹72–95 crore for ±4 points of churn, ₹76–90 crore for ±20% fixed costs, and ₹79–87 crore for ±25% acquisition cost (model output). Volume and price are the levers that matter.

**Check.** Is every cost and revenue driver above 10% of the total in your sensitivity table?

### Principle 15: One model, one set of numbers, reconciled everywhere

**What it means.** All numbers come from one model. The deck, the backup document and the email quote the same rounded figures. Headcount, costs and capacity agree with each other.

**Why it matters.** One mismatched number lets a reviewer doubt every other number.

**How to apply it.**
- Keep the model in code or one spreadsheet, under version control.
- Keep a dependency map (Section 7) of where each output appears.
- After any change, search the deck and the document for the old figure.
- Reconcile non-financial numbers too: staff counts should be affordable within the cost lines.

**Telecom Leader example.** When fixed costs were halved, four slides and four document sections changed, and the roadmap staff numbers were cut from about 45 / 150 / 350 to about 30 / 80 / 150 to stay affordable.

**Check.** Search for every headline number in both files: does each appear with the same value?

---

## 3. The workflow, step by step

| Step | What you do | Output | Tool |
|---|---|---|---|
| 0 | Clarify the brief | Answers to up to three questions | Conversation |
| 1 | Refine the brief into a research-and-build prompt | Prompt | `PROMPT_TEMPLATE.md` |
| 2 | Research | Sourced facts, logged as you go | Web, official sources |
| 3 | Build the model | All numbers and charts | `model/gtm_model.py`, `model/make_charts.py` |
| 4 | Write the storyline | Titles only | Text editor |
| 5 | Build the deck | 12–15 slides | Slides tool |
| 6 | Build the backup document | 12 sections | Document tool |
| 7 | Verify | Checklist passed | Section 8 |
| 8 | Deliver | Link plus Word and PDF copies, cover email | Email |
| 9 | Iterate | Updated model, deck and document | Section 7 |

<!-- diagram: d04_workflow -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart LR
  subgraph F["Frame"]
    direction TB
    S0["0 · Clarify the brief<br/>up to 3 questions"] --> S1["1 · Refine the brief<br/>into a prompt"]
  end
  subgraph E["Build the evidence"]
    direction TB
    S2["2 · Research<br/>log source and date"] --> S3["3 · Build the model<br/>all numbers"]
  end
  subgraph O["Build the outputs"]
    direction TB
    S4["4 · Storyline<br/>titles only"] --> S5["5 · Deck"] --> S6["6 · Backup document"]
  end
  subgraph C["Control and ship"]
    direction TB
    S7{{"7 · Verify<br/>fails: back to step 3"}} --> S8["8 · Deliver"] --> S9["9 · Iterate<br/>input changes: back to step 3"]
  end
  F --> E --> O --> C
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class S3 key
  class S0,S1,S2,S4,S5,S6,S7,S8,S9 soft
```
<!-- /diagram -->

*Diagram 4. The workflow in four stages. A failed check (step 7) or a changed input (step 9) sends you back to the model in step 3.*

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

<!-- diagram: d05_source_hierarchy -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart TB
  L1["1 · Official and regulatory sources<br/>ministries, regulators, scheme dashboards, gazettes"]
  L2["2 · Industry bodies and consultancy reports"]
  L3["3 · Company disclosures<br/>annual reports, results, prospectuses"]
  L4["4 · Credible press and trade journals"]
  L5["5 · Vendor websites and marketplaces<br/>prices and product scope only, labelled as vendor claims"]
  L1 --> L2 --> L3 --> L4 --> L5
  classDef t1 fill:#0f4a96,stroke:#0f4a96,color:#ffffff
  classDef t2 fill:#1b64be,stroke:#1b64be,color:#ffffff
  classDef t3 fill:#257de0,stroke:#257de0,color:#ffffff
  classDef t4 fill:#84b9f3,stroke:#84b9f3,color:#191919
  classDef t5 fill:#eef3fb,stroke:#84b9f3,color:#191919
  class L1 t1
  class L2 t2
  class L3 t3
  class L4 t4
  class L5 t5
```
<!-- /diagram -->

*Diagram 5. Source hierarchy. Use the highest level available, and label anything from level 5 as a vendor claim (practitioner guidance).*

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

Every input goes into the assumptions register. Change inputs in one place only. Then run `model/make_charts.py`, which draws every chart from the same model run (Section 1.4).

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

Sections 2–11 also have a **Visuals** entry: the chart or diagram that best carries that section, shown with the Telecom Leader version.

<!-- diagram: d06_document_architecture -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart LR
  MODEL[("Financial model<br/>gtm_model.py")]
  subgraph A["Foundations"]
    direction TB
    s1["1 Purpose and conventions"] --- s2["2 Assumptions register"]
  end
  subgraph B["Where to play"]
    direction TB
    s3["3 Market sizing"] --- s4["4 Adoption forces"] --- s5["5 Competition and<br/>right to win"]
  end
  subgraph C["How to win"]
    direction TB
    s6["6 Pains and value case"] --- s7["7 Pricing and packaging"] --- s8["8 Unit economics"] --- s9["9 GTM, onboarding,<br/>implementation"]
  end
  subgraph D["Is it worth it"]
    direction TB
    s10["10 Projections, scenarios,<br/>sensitivity"] --- s11["11 Risks and mitigations"]
  end
  SRC["12 Sources<br/>back every fact"]
  MODEL ==> A
  A --> B --> C --> D
  SRC -.-> D
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class MODEL,SRC key
  class s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11 soft
```
<!-- /diagram -->

*Diagram 6. How the 12 sections build the argument: foundations, where to play, how to win, and whether it is worth it. The model feeds the numbers; Section 12 backs every fact.*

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

**Visuals.** Rate every row with one rule (Diagram 7) and show the register as a table, not a chart. In the Telecom Leader case, 14 of the 30 rows were Low and 16 Medium; none was High, because no input was stated directly by an official source. A count of Low rows in the lead sentence does more than a chart would.

<!-- diagram: d07_confidence_rating -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart TD
  A["Model input"] --> Q1{{"Stated directly by an<br/>official or primary source?"}}
  Q1 -- yes --> H["High"]
  Q1 -- no --> Q2{{"Derived from sources, or a<br/>benchmark with a clear build-up?"}}
  Q2 -- yes --> M["Medium"]
  Q2 -- no --> L["Low<br/>judgement or weak source"]
  H --> U1["Use as stated;<br/>cite with date"]
  M --> U2["Show the build-up;<br/>vary it in scenarios"]
  L --> U3["Link to a pilot test<br/>and a sensitivity row"]
  classDef hi fill:#0f4a96,stroke:#0f4a96,color:#ffffff
  classDef md fill:#84b9f3,stroke:#84b9f3,color:#191919
  classDef lo fill:#fdecec,stroke:#ec4647,color:#191919
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class H hi
  class M md
  class L lo
  class A,U1,U2,U3,Q1,Q2 soft
```
<!-- /diagram -->

*Diagram 7. How to rate an assumption, and what each rating obliges you to do (rating rules from the method above).*

**Pitfalls.**
- Leaving model inputs out of the register (the Telecom Leader sizing wallets and the fixed-cost build-up were missing or thin at first).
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

**Visuals.** A driver flow for the logic (Diagram 8), then four charts: the triangulation (Figure 1), the size bands (Figure 2), TAM / SAM / SOM (Figure 3) and the segment map that supports the beachhead (Figure 4).

<!-- diagram: d08_sizing_logic -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart TB
  subgraph T["1 · Triangulate the count"]
    direction LR
    A["Method A<br/>providers × share in scope<br/>39,764"]
    B["Method B<br/>capacity × share ÷ average size<br/>25,259"]
    F["Floor check<br/>PM-JAY private hospitals<br/>14,194 at least"]
    A ~~~ B ~~~ F
  end
  subgraph S["2 · Fix the base and segment it"]
    direction LR
    R["Range<br/>25,000–40,000"] --> BC["Base case<br/>35,000"] --> SB["Size bands<br/>core market 29,644"] --> SG["Segments S1–S4<br/>count × wallet"]
  end
  subgraph V["3 · Value it, FY32"]
    direction LR
    TAM["TAM<br/>₹1,797 cr"] --> SAM["SAM<br/>₹1,096 cr"] --> SOM["SOM<br/>₹248 cr, built bottom-up"]
  end
  T --> S --> V
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class BC,SOM key
  class A,B,F,R,SB,SG,TAM,SAM soft
```
<!-- /diagram -->

*Diagram 8. From two counting methods to TAM, SAM and SOM, with the Telecom Leader figures (model output).*

![Dot chart of three market-size estimates against the range used](assets/charts/01_market_triangulation.png)

*Figure 1. Method A, Method B and the floor check bracket the base case of 35,000 hospitals (model output; inputs from NIPFP, Institut Montaigne and the PIB fact check, Section 12).*

![Bar chart of hospitals by bed-size band](assets/charts/02_size_bands.png)

*Figure 2. Hospitals by bed band, base case. Hospitals under 10 beds are grey because they are not a target (model output from NIPFP bed-size shares).*

![Bar chart of TAM, SAM and SOM in FY32](assets/charts/03_tam_sam_som.png)

*Figure 3. TAM, SAM and SOM in FY32 on one axis. SOM is the plan's revenue, built bottom-up, not a share assumed top-down (model output).*

![Bubble chart of segments by count and software wallet](assets/charts/04_segment_map.png)

*Figure 4. Segments by number of hospitals and software wallet; bubble area is today's serviceable market. Insured and cash-led nursing homes are similar in count; the insured group has the higher wallet, and its claims pain (Section 6) makes it the beachhead (model output; wallets are Low-confidence assumptions).*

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

**Visuals.** A three-column chain (Diagram 9): force → what the customer must now do → what the product must have. It turns a list of regulations into product requirements and sales hooks. On the deck, use four fact cards.

<!-- diagram: d09_adoption_forces -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart LR
  subgraph F["Force"]
    f1["IRDAI: 1-hour cashless,<br/>3-hour discharge"]
    f2["NHCX: one claims gateway,<br/>standard format"]
    f3["PM-JAY: online pre-auth<br/>and claims"]
    f4["ABDM: facility registry,<br/>ABHA-linked records"]
  end
  subgraph D["What the hospital must now do"]
    d1["Complete digital files at<br/>admission and discharge"]
    d2["Send claims in the<br/>standard digital format"]
    d3["Work in NHA's online system<br/>and package rates"]
    d4["List on the registry; use<br/>certified software"]
  end
  subgraph P["What the product must have"]
    p1["Insurance desk with<br/>pre-auth checklists"]
    p2["Ready NHCX connector"]
    p3["PM-JAY package masters<br/>and claim checks"]
    p4["ABDM-certified records"]
  end
  f1 --> d1 --> p1
  f2 --> d2 --> p2
  f3 --> d3 --> p3
  f4 --> d4 --> p4
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  class f1,f2,f3,f4,d1,d2,d3,d4 soft
  class p1,p2,p3,p4 key
```
<!-- /diagram -->

*Diagram 9. Payer and regulator forces turned into product requirements (Telecom Leader example; each force is cited in Section 12).*

**Pitfalls.**
- Attributing a statistic to the wrong programme. The Telecom Leader study first linked "about 1,000 joined, 6,000+ registered" to the claims exchange; the source tied it to the common empanelment.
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

**Worked example.** About 180 cloud hospital-management products listed on one marketplace; local vendors at ₹1,500–7,000 a month; Insta by Practo at 1,250+ centres in 22+ countries, listed at about US$25 per user a month; legacy on-premise suites at ₹15–40 lakh one-time; the ₹299 government outpatient app. KareXpert, with a parent-group investment and 520+ hospitals, was treated as the likely product partner rather than a rival (sources in Section 12).

**Visuals.** A decision tree to test each asset and gap (Diagram 10), and a 2×2 positioning grid (Diagram 11). Label the grid "illustrative" unless the positions come from measured data.

<!-- diagram: d10_right_to_win -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart TD
  A["A company asset<br/>e.g. network reach, brand, an investee product"] --> Q1{{"Does the customer value it?"}}
  Q1 -- no --> X["Not relevant<br/>leave it out of the pitch"]
  Q1 -- yes --> Q2{{"Does it lower the customer's cost<br/>or raise value vs alternatives?"}}
  Q2 -- no --> T["Table stakes<br/>needed, not a reason to win"]
  Q2 -- yes --> Q3{{"Hard for rivals to copy<br/>within about two years?"}}
  Q3 -- no --> TA["Temporary edge<br/>move fast"]
  Q3 -- yes --> W["Right to win<br/>lead with it"]
  G["A capability gap<br/>e.g. sector sales skills"] --> Q4{{"Core to winning<br/>and slow to build?"}}
  Q4 -- yes --> P["Partner or buy"]
  Q4 -- no --> BLD["Build or hire"]
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  classDef neutral fill:#f5f5f5,stroke:#c2c2c2,color:#191919
  class W key
  class A,G,T,TA,P,BLD,Q1,Q2,Q3,Q4 soft
  class X neutral
```
<!-- /diagram -->

*Diagram 10. Testing the right to win: which assets are real advantages, and which gaps to fill by partnering, buying or building (practitioner guidance).*

<!-- diagram: d11_positioning_quadrant -->
```mermaid
%%{init: {"themeVariables": {"quadrant1Fill": "#dbe8fa", "quadrant2Fill": "#eef3fb", "quadrant3Fill": "#f7f9fc", "quadrant4Fill": "#eef3fb", "quadrant1TextFill": "#191919", "quadrant2TextFill": "#191919", "quadrant3TextFill": "#191919", "quadrant4TextFill": "#191919", "quadrantPointFill": "#257de0", "quadrantPointTextFill": "#191919", "quadrantXAxisTextFill": "#666666", "quadrantYAxisTextFill": "#666666", "quadrantTitleFill": "#191919", "quadrantInternalBorderStrokeFill": "#c2c2c2", "quadrantExternalBorderStrokeFill": "#c2c2c2"}}}%%
quadrantChart
  title Illustrative positioning, small-hospital software
  x-axis Little local reach --> Wide local reach and support
  y-axis Thin insurance workflow --> Deep insurance workflow
  quadrant-1 Target position
  quadrant-2 Strong product, narrow reach
  quadrant-3 Easy to buy, easy to replace
  quadrant-4 Reach without claims depth
  Local vendors: [0.40, 0.35]
  Insta by Practo: [0.22, 0.72]
  KareXpert: [0.30, 0.86]
  Legacy on-premise: [0.14, 0.58]
  e-Sushrut at Clinic: [0.62, 0.10]
  Telecom Leader target: [0.84, 0.80]
```
<!-- /diagram -->

*Diagram 11. Illustrative positioning of the alternatives on local reach and depth of insurance workflow. Positions are the author's judgement from the competition table, not measured scores.*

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

**Visuals.** A persona mind map for the pains (Diagram 12), a driver tree for the value case (Diagram 13) and a waterfall for the result (Figure 5).

<!-- diagram: d12_persona_pains -->
```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#0f4a96", "primaryTextColor": "#ffffff", "cScale0": "#0f4a96", "cScaleLabel0": "#ffffff", "cScale1": "#257de0", "cScaleLabel1": "#ffffff", "cScale2": "#84b9f3", "cScaleLabel2": "#191919", "cScale3": "#1b64be", "cScaleLabel3": "#ffffff", "cScale4": "#c9dcf5", "cScaleLabel4": "#191919", "cScale5": "#5a9be8", "cScaleLabel5": "#191919", "cScale6": "#0f4a96", "cScaleLabel6": "#ffffff", "cScale7": "#257de0", "cScaleLabel7": "#ffffff", "cScale8": "#84b9f3", "cScaleLabel8": "#191919", "cScale9": "#1b64be", "cScaleLabel9": "#ffffff", "cScale10": "#c9dcf5", "cScaleLabel10": "#191919", "cScale11": "#5a9be8", "cScaleLabel11": "#191919"}}}%%
mindmap
  root((Small hospital))
    Owner-doctor
      No daily view of revenue
      Services go unbilled
    Billing and insurance desk
      50+ TPA rate cards
      Claim deductions
      Slow pre-authorisation
    Accountant
      GST errors
      Doctor payout disputes
    Pharmacist
      Stock-outs and expiry losses
      Consumables missing from bills
    Nurses
      Handwritten charts
      Ward indents never billed
    Patients
      Long discharge waits
      Disputed bills
```
<!-- /diagram -->

*Diagram 12. Who feels which pain in a small hospital (Telecom Leader backup document, Section 6; severity to be tested in pilot interviews).*

<!-- diagram: d13_roi_logic -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart LR
  subgraph DR["Drivers"]
    direction TB
    REV["Hospital revenue<br/>beds × occupancy × 365<br/>× revenue per bed-day × uplift"]
    INS["Insured revenue<br/>revenue × insured share"]
    STAFF["Staff freed<br/>1.5 FTE × ₹3 lakh"]
    REV ~~~ INS ~~~ STAFF
  end
  subgraph BL["Benefit lines"]
    direction TB
    L1["Billing leakage recovered<br/>1.0% of revenue"]
    L2["Fewer claim deductions<br/>1.5% of insured revenue"]
    L3["Faster claim cash<br/>15 days × 12% cost of capital"]
    L4["Staff time"]
    L5["Pharmacy losses avoided<br/>20% share × 1%"]
    L1 ~~~ L2 ~~~ L3 ~~~ L4 ~~~ L5
  end
  DR --> BL
  BL --> BEN["Total yearly benefit"]
  BEN --> ROI{{"Return = benefit ÷ all-in cost<br/>all-in = software + bundle + onboarding ÷ 3<br/>passes if ≥ 2× at half the benefit"}}
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class BEN,ROI key
  class REV,INS,STAFF,L1,L2,L3,L4,L5 soft
```
<!-- /diagram -->

*Diagram 13. How each benefit line is calculated and how the return is tested (Telecom Leader inputs; most are Low-confidence assumptions).*

![Waterfall of the 30-bed hospital value case](assets/charts/05_roi_waterfall_30_beds.png)

*Figure 5. The 30-bed value case as a waterfall: five benefit lines, the all-in cost and the net gain (model output).*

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

**Visuals.** A decision tree for the pricing metric (Diagram 14) and a price-against-market chart (Figure 6).

<!-- diagram: d14_pricing_metric -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart TD
  Q{{"What grows when the customer gets more value?"}}
  Q -- "capacity: beds, rooms, seats" --> U["Price per unit of capacity<br/>predictable; scales with size"]
  Q -- users --> US["Price per user<br/>risk: penalises adding staff"]
  Q -- transactions --> TX["Price per transaction<br/>risk: unpredictable bills"]
  Q -- "no clear driver" --> FL["Flat tiers by size band"]
  U --> C1{{"Typical bill inside the independent market range,<br/>and at most one-third of the customer's yearly benefit?"}}
  US --> C1
  TX --> C1
  FL --> C1
  C1 -- yes --> T["Set 3 tiers; put the key value<br/>module in the middle tier"]
  C1 -- no --> RE["Re-price or re-package,<br/>then test again"]
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  classDef warn fill:#fdecec,stroke:#ec4647,color:#191919
  class U,T key
  class FL,Q,C1 soft
  class US,TX,RE warn
```
<!-- /diagram -->

*Diagram 14. Choosing the pricing metric, then testing the typical bill against the market and the customer's benefit (practitioner guidance).*

![Line chart of annual price by hospital size for three tiers against the market range](assets/charts/06_pricing_vs_market.png)

*Figure 6. Annual list price by hospital size for the three tiers, against the market range for cloud hospital software (OneCity, 2026). The dot is a 30-bed hospital on the Growth tier (model output).*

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

**Visuals.** A driver tree shows how payback and LTV:CAC are built (Diagram 15); paired bars by channel, with the guardrails drawn, show the test (Figure 7).

<!-- diagram: d15_unit_economics_tree -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart LR
  subgraph IN["Inputs"]
    direction TB
    ARPA["ARPA"]
    GM["Gross margin"]
    CH["Churn"]
    CAC["CAC<br/>Σ channel CAC × share"]
    IMP["Net implementation<br/>cost − onboarding fee"]
  end
  subgraph MID["Building blocks"]
    direction TB
    MGP["Monthly gross profit<br/>ARPA ÷ 12 × margin"]
    LTV["5-year LTV<br/>Σ ARPA × margin × share still active"]
    AIA["All-in acquisition cost<br/>CAC + net implementation"]
  end
  subgraph OUT["Tests"]
    direction TB
    PB{{"Payback<br/>all-in ÷ monthly gross profit<br/>guardrail ≤ 12 months"}}
    LC{{"LTV : CAC<br/>LTV ÷ all-in<br/>guardrail ≥ 3×"}}
  end
  ARPA --> MGP
  GM --> MGP
  ARPA --> LTV
  GM --> LTV
  CH --> LTV
  CAC --> AIA
  IMP --> AIA
  MGP --> PB
  AIA --> PB
  LTV --> LC
  AIA --> LC
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class PB,LC key
  class ARPA,GM,CAC,IMP,MGP,AIA,LTV,CH soft
```
<!-- /diagram -->

*Diagram 15. How payback and LTV:CAC are built from five inputs, with the guardrails (formulas in Section 6).*

![Paired bar charts of payback and LTV to CAC by channel](assets/charts/07_unit_economics_by_channel.png)

*Figure 7. Payback and LTV:CAC by channel at launch (FY28) and steady state (FY30), against the guardrails. Direct sales misses the 12-month payback only in FY28 (model output).*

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

**Worked example.** Ideal customer: an owner-run hospital with 10–50 beds, at least 30% of revenue from schemes or insurers, on paper or billing-only software, in a town with Telecom Leader coverage. Pilot clusters: Pune–Nashik, Lucknow–Kanpur, Hyderabad–Warangal. Playbook entry point: a free 2-hour claims audit on the last 30 discharges. 14-day go-live with a 3-day parallel run. About 25 go-lives per implementer a year.

**Visuals.** A channel map (Diagram 16), the sales playbook (Diagram 17), the onboarding journey (Diagram 18), the channel mix over time (Figure 8) and the capacity check (Figure 9).

<!-- diagram: d16_channel_model -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart LR
  J["Telecom Leader<br/>product, cloud, claims and ABDM links,<br/>second- and third-line support, playbook, quality"]
  P["Certified partners<br/>local IT firms, Marg and Tally resellers,<br/>equipment dealers, NABH consultants"]
  E["Ecosystem<br/>AHPI, IMA and nursing-home associations,<br/>insurers and TPAs, State Health Agencies"]
  DS["Telecom Leader direct sales<br/>enterprise and SME teams<br/>with a hospital specialist"]
  IS["Inside sales and digital"]
  H1["Nursing homes<br/>10–50 beds"]
  H2["Hospitals 50–100 beds<br/>and chains"]
  H3["Existing customers"]
  J --> P -- "sell, implement, first-line help<br/>20% of year-1 fees + fee per go-live" --> H1
  J --> E -- "trusted introductions,<br/>camps, member pricing" --> H1
  J --> DS --> H2
  J --> IS -- "renewals, upgrades" --> H3
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class J key
  class P,E,DS,IS,H1,H2,H3 soft
```
<!-- /diagram -->

*Diagram 16. Who does what in the hybrid channel model, with the partner economics (Telecom Leader backup document, Section 9).*

<!-- diagram: d17_sales_playbook -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart TB
  subgraph W["Win the meeting"]
    direction LR
    S1["1 · Lead<br/>partner, association event<br/>or insurer camp"] --> S2["2 · Free 2-hour claims audit<br/>last 30 discharges"] --> S3["3 · Demo on the<br/>hospital's own data"]
  end
  subgraph C["Close and prove"]
    direction LR
    S4["4 · Proposal<br/>tier, bundle, 14-day go-live"] --> S5["5 · Owner-doctor signs<br/>cycle 4–6 weeks"] --> S6["6 · Value review<br/>at day 45"]
  end
  W --> C
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class S2 key
  class S1,S3,S4,S5,S6 soft
```
<!-- /diagram -->

*Diagram 17. The six-step sales playbook. The free claims audit (blue) turns a product demo into a conversation about money.*

<!-- diagram: d18_onboarding_journey -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart TB
  subgraph G["Go-live in 14 days"]
    direction LR
    A["Day 0<br/>contract, KYC,<br/>partner assigned"] --> B["Days 1–3<br/>connectivity, devices<br/>Telecom Leader field team"] --> C["Days 3–7<br/>set-up, data migration<br/>partner"] --> D["Days 7–10<br/>role-based training<br/>partner"] --> E["Days 10–14<br/>3-day parallel run,<br/>go-live"]
  end
  subgraph AD["Adoption, days 14–90"]
    direction LR
    F["Days 14–45<br/>hypercare; target 90%<br/>of bills in the system"] --> H["Day 45<br/>value review<br/>with the owner"] --> I["Day 90<br/>upgrade review<br/>inside sales"]
  end
  G --> AD
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class E,H key
  class A,B,C,D,F,I soft
```
<!-- /diagram -->

*Diagram 18. Onboarding: go-live in 14 days, then adoption to day 90, with an owner for each step.*

![Stacked bar chart of new hospitals by channel and year](assets/charts/08_channel_mix.png)

*Figure 8. Share of new hospitals by channel. Certified partners rise from 45% to 60% (model input).*

![Bar chart of implementers needed by year](assets/charts/09_implementation_capacity.png)

*Figure 9. Implementers needed each year at 25 go-lives per implementer: about 100 at full pace, spread across about 120 partner firms (model output).*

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

**Visuals.** Five charts and two diagrams: hospitals by scenario (Figure 10), revenue and EBITDA in separate panels (Figure 11), cumulative cash with the funding peak (Figure 12), the cost mix (Figure 13), the tornado (Figure 14), the roadmap (Diagram 19) and the funding gates (Diagram 20).

![Line chart of hospitals live by scenario](assets/charts/10_hospitals_by_scenario.png)

*Figure 10. Hospitals live at year end in three scenarios (model output).*

![Two bar charts: revenue and EBITDA by year](assets/charts/11_revenue_and_ebitda.png)

*Figure 11. Revenue and EBITDA in two panels, each with its own axis; never on one chart with two y-axes (model output).*

![Line chart of cumulative cash by scenario](assets/charts/12_cumulative_cash.png)

*Figure 12. Cumulative cash, including ₹8 crore of pre-launch spend. The low point, ₹90 crore in FY30, is the peak funding and equals the three tranches (model output).*

![Stacked bar chart of operating costs by line](assets/charts/13_operating_cost_mix.png)

*Figure 13. Operating costs by line, with fixed costs (product and engineering; G&A and partner programme) after halving (model output).*

![Tornado chart of FY32 EBITDA sensitivity](assets/charts/14_sensitivity_tornado.png)

*Figure 14. FY32 EBITDA when one driver moves, sorted by swing. Volume and price matter most, so the pilot should test them first (model output).*

<!-- diagram: d19_roadmap_gantt -->
```mermaid
%%{init: {"gantt": {"leftPadding": 90, "fontSize": 13, "sectionFontSize": 13, "barHeight": 26}, "themeVariables": {"taskBkgColor": "#257de0", "taskBorderColor": "#1b64be", "taskTextColor": "#ffffff", "taskTextLightColor": "#ffffff", "taskTextOutsideColor": "#191919", "taskTextDarkColor": "#191919", "sectionBkgColor": "#f7f9fc", "altSectionBkgColor": "#ffffff", "sectionBkgColor2": "#eef3fb", "gridColor": "#e7e7e7", "titleColor": "#191919"}}}%%
gantt
  title Funding released gate by gate
  dateFormat YYYY-MM-DD
  axisFormat %b %Y
  tickInterval 6month
  todayMarker off
  section Pilot
  ₹25 cr, 150 hospitals :g1, 2026-12-01, 2027-09-30
  Gate 1 review :milestone, m1, 2027-09-30, 0d
  section Scale
  ₹35 cr, 1,200 hospitals :g2, 2027-10-01, 2028-09-30
  Gate 2 review :milestone, m2, 2028-09-30, 0d
  section National
  ₹30 cr, 3,800 hospitals :g3, 2028-10-01, 2030-03-31
  section Result
  EBITDA positive, FY31 :e1, 2030-04-01, 2031-03-31
```
<!-- /diagram -->

*Diagram 19. Roadmap with funding released gate by gate (Telecom Leader backup document, Section 10).*

<!-- diagram: d20_funding_gates -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart TB
  G1["Gate 1 · Pilot · ₹25 cr<br/>Dec 2026 – Sep 2027"] --> C1("Release test<br/>median go-live ≤ 21 days<br/>3-month retention ≥ 95%<br/>NPS ≥ 40, CAC ≤ ₹1.2 lakh")
  C1 -- met --> G2["Gate 2 · Scale · ₹35 cr<br/>Oct 2027 – Sep 2028"]
  G2 --> C2("Release test<br/>partners bring ≥ 50% of new<br/>payback ≤ 12 months<br/>churn ≤ 12%, gross margin ≥ 55%")
  C2 -- met --> G3["Gate 3 · National · ₹30 cr<br/>Oct 2028 – Mar 2030"]
  G3 --> R["Base case: EBITDA positive in FY31,<br/>cumulative cash positive in FY32"]
  C1 -- missed --> FIX["Fix the offer or stop,<br/>before more money is released"]
  C2 -- missed --> FIX
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  classDef warn fill:#fdecec,stroke:#ec4647,color:#191919
  class G1,G2,G3 key
  class C1,C2,R soft
  class FIX warn
```
<!-- /diagram -->

*Diagram 20. The release tests between gates. A missed test stops new money until the offer is fixed.*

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

**Worked example.** Eight risks, including the one added when fixed costs were halved: "the halved fixed-cost base leaves product and partner teams too thin", with early warnings (integration releases slip, partner backlog, ageing support tickets) and mitigations (roadmap service levels from the product partner, shared-services agreements).

**Visuals.** A likelihood-and-impact grid (Diagram 21). Plot the ratings from the risk table; do not invent precision.

<!-- diagram: d21_risk_matrix -->
```mermaid
%%{init: {"themeVariables": {"quadrant1Fill": "#dbe8fa", "quadrant2Fill": "#eef3fb", "quadrant3Fill": "#f7f9fc", "quadrant4Fill": "#eef3fb", "quadrant1TextFill": "#191919", "quadrant2TextFill": "#191919", "quadrant3TextFill": "#191919", "quadrant4TextFill": "#191919", "quadrantPointFill": "#257de0", "quadrantPointTextFill": "#191919", "quadrantXAxisTextFill": "#666666", "quadrantYAxisTextFill": "#666666", "quadrantTitleFill": "#191919", "quadrantInternalBorderStrokeFill": "#c2c2c2", "quadrantExternalBorderStrokeFill": "#c2c2c2"}}}%%
quadrantChart
  title Risks by likelihood and impact
  x-axis Low likelihood --> High likelihood
  y-axis Low impact --> High impact
  quadrant-1 Test in pilot first
  quadrant-2 Mitigate by design
  quadrant-3 Monitor
  quadrant-4 Prepare a response
  Price resistance: [0.85, 0.85]
  Implementation capacity: [0.58, 0.94]
  Usage fades: [0.68, 0.74]
  Partner dependence: [0.34, 0.86]
  Thin fixed costs: [0.42, 0.66]
  Data trust: [0.14, 0.76]
  Payer friction: [0.55, 0.45]
  Policy changes: [0.55, 0.16]
```
<!-- /diagram -->

*Diagram 21. The eight Telecom Leader risks by likelihood and impact. Ratings come from the backup document's risk table; positions within a rating band are spread out for legibility only.*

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

<!-- diagram: d22_deck_storyline -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart LR
  subgraph A1["Answer"]
    s1["1 Cover"] --> s2["2 Executive summary"]
  end
  subgraph A2["Where to play"]
    s3["3 Market"] --> s4["4 Why now"] --> s5["5 Segments"]
  end
  subgraph A3["How to win"]
    s6["6 Problem and value"] --> s7["7 Competition"] --> s8["8 Right to win"] --> s9["9 Offer"]
  end
  subgraph A4["How it works and pays"]
    s10["10 Unit economics"] --> s11["11 Go-to-market"] --> s12["12 Onboarding"] --> s13["13 Roadmap"] --> s14["14 Financials"]
  end
  subgraph A5["Decision"]
    s15["15 Risks and the ask"]
  end
  A1 --> A2 --> A3 --> A4 --> A5
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class s2,s15 key
  class s1,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14 soft
```
<!-- /diagram -->

*Diagram 22. The 15-slide storyline in five acts: the answer, where to play, how to win, how it works and pays, and the decision.*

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

**Visuals for each slide.** The PNG files in `assets/charts/` and `assets/diagrams/` can be placed straight onto slides.

| Slide | Visual |
|---|---|
| 3 Market opportunity | Figure 3, with Figure 2 or Figure 1 as support |
| 4 Why now | Diagram 9, shown as four fact cards |
| 5 Segments | Figure 4 |
| 6 Customer problem and value | Figure 5; Diagram 12 for the pains |
| 7 Competition | Diagram 11 (labelled illustrative) |
| 8 Right to win | The outcome of Diagram 10 as two columns: what the company brings, what it must add |
| 9 Offer | Figure 6 |
| 10 Unit economics | Figure 7 |
| 11 Go-to-market | Diagram 16; Figure 8 |
| 12 Onboarding and implementation | Diagram 18; Figure 9 |
| 13 Roadmap | Diagram 19 or Diagram 20 |
| 14 Financials | Figures 10, 11 and 12; Figure 14 for sensitivity |
| 15 Risks and decision | Diagram 21 |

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

Diagram 23 shows how these formulas chain from volume to EBITDA and peak funding; Diagram 15 shows the unit-economics chain.

<!-- diagram: d23_revenue_ebitda_tree -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart TB
  subgraph V["Volume"]
    direction LR
    NEW["New customers"] --> LIVE["Customers live<br/>opening + new − lost"]
    CH["Churn"] --> LIVE
  end
  subgraph RV["Revenue"]
    direction LR
    SUB["Subscription<br/>average live × ARPA"] ~~~ VAS["Value-added services"] ~~~ ONB["Onboarding fees<br/>in revenue, not in gross profit"]
  end
  GP["Gross profit<br/>subscription × margin + services × margin"]
  subgraph C["Operating costs"]
    direction LR
    SM["Sales and marketing<br/>new × CAC + brand"] ~~~ IM["Implementation<br/>new × cost per go-live"] ~~~ FX["Product, engineering, G&A"]
  end
  EB["EBITDA<br/>gross profit − operating costs"]
  CASH["Cumulative cash<br/>lowest point = peak funding"]
  V --> RV --> GP --> EB
  C --> EB
  EB --> CASH
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  classDef warn fill:#fdecec,stroke:#ec4647,color:#191919
  class EB,CASH key
  class NEW,LIVE,SUB,ONB,VAS,CH,GP soft
  class SM,IM,FX warn
```
<!-- /diagram -->

*Diagram 23. How the formulas chain from volume to EBITDA and peak funding (the structure of `model/gtm_model.py`).*

**Modelling note.** In the Telecom Leader model, onboarding fees count as revenue but not as gross profit, while implementation is charged at full cost. The P&L is therefore more conservative than the unit economics, which net the fee against implementation cost. At full pace the difference is about ₹8 crore of EBITDA a year (model output). Decide this treatment deliberately in your own model and state it in Section 1 of the backup document.

---

## 7. Dependency map: what to update when an input changes

When you change a model input, rerun the model, then update every place below that shows an affected output. This map came from the Telecom Leader revision that halved fixed costs, which changed four slides and four document sections.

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
| Charts (Figures 1–14) | Any slide that shows them | Any section that shows them; rerun `model/make_charts.py` |
| Diagrams that carry numbers (8, 13, 19, 20) | 3, 6, 13 | 3, 6, 10; edit the `.mmd` file, then run `tools/sync_diagrams.py` |
| Any revision | — | Header revision note |

**Procedure.**
1. Rerun the model and `model/make_charts.py`, and save the output.
2. List every headline figure that changed (old → new).
3. Search the deck and the document for each old figure, and replace it.
4. Check knock-on items that are not numbers: titles ("the first EBITDA-positive year"), risk tables, staffing, the cover email.
5. Add a dated revision note.
6. Regenerate the Word and PDF copies, and the diagram PNGs (`python tools/sync_diagrams.py --render`).

<!-- diagram: d24_change_procedure -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart TB
  subgraph R1["Recompute"]
    direction LR
    A["An input changes"] --> B["Rerun gtm_model.py<br/>and make_charts.py"] --> C["List changed figures<br/>old → new"]
  end
  subgraph R2["Propagate"]
    direction LR
    D["Search deck and document<br/>for each old figure"] --> E["Check knock-ons that are not<br/>numbers: titles, risks,<br/>staffing, cover email"]
  end
  subgraph R3["Record and reissue"]
    direction LR
    F["Add a dated<br/>revision note"] --> G["Regenerate Word and PDF<br/>copies and diagrams"]
  end
  R1 --> R2 --> R3
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class B key
  class A,C,D,E,F,G soft
```
<!-- /diagram -->

*Diagram 24. The change procedure in three stages: recompute, propagate, record and reissue.*

---

## 8. Quality checklist before you submit

Run the checklist as five passes, each with a single question in mind (Diagram 25).

<!-- diagram: d25_review_passes -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart TB
  subgraph X["Five review passes"]
    direction LR
    P1["1 · Story<br/>read only the titles"] --> P2["2 · Numbers<br/>every figure ties<br/>to the model"] --> P3["3 · Sources<br/>open every<br/>cited page"]
    P3 --> P4["4 · Honesty<br/>assumptions and<br/>limits stated"] --> P5["5 · Outsider<br/>a reviewer who<br/>did not build it"]
  end
  X --> OK["Submit"]
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class OK key
  class P1,P2,P3,P4,P5 soft
```
<!-- /diagram -->

*Diagram 25. Five review passes before you submit (practitioner guidance).*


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

**Visuals**
- [ ] Every chart title states the finding; the subtitle gives the measure, the unit and the source.
- [ ] Charts are drawn from the same model run as the text, not by hand.
- [ ] No chart has two y-axes; gains and losses carry a printed sign, not colour alone.
- [ ] Judgement-based positions (2×2 grids) are labelled "illustrative".
- [ ] Each diagram has about 12 boxes at most and reads without the text around it.

**Delivery**
- [ ] Links work for the reader, and Word and PDF copies are attached.
- [ ] Prices state whether tax is included; units and fiscal years are defined.
- [ ] Length fits the brief (if not, say why).

---

## 9. Lessons learned from the Telecom Leader case

Each lesson records what happened, why it mattered, and the rule it produced. Lessons 1–8 are findings from reviewing the Telecom Leader study; they are this manual's own record, not external sources.

<!-- diagram: d26_case_timeline -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart LR
  subgraph B["Build"]
    direction TB
    b1["Brief<br/>assignment refined into a<br/>research-and-build prompt"] --> b2["First version<br/>15-slide deck, 12-section<br/>document, financial model"]
  end
  subgraph F["Fix"]
    direction TB
    f1["Source check<br/>a figure credited to NHCX was<br/>corrected after opening the page"] --> f2["Access<br/>a shared link failed, so Word<br/>and PDF copies were attached"] --> f3["Register gaps<br/>sizing wallets added<br/>with full build-ups"] --> f4["Cost review<br/>fixed costs halved, with build-up,<br/>sensitivity and a new risk"]
  end
  subgraph K["Codify"]
    direction TB
    k1["This toolkit<br/>manual, model, charts,<br/>diagrams, templates, prompts"]
  end
  B --> F --> K
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class k1 key
  class b1,b2,f1,f2,f3,f4 soft
```
<!-- /diagram -->

*Diagram 26. How the Telecom Leader study evolved: the first build, four fixes and this toolkit. Lessons 1–9 below record what each fix taught.*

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
| Readers open the manual on GitHub, which draws Mermaid diagrams. | Other Markdown viewers may show the diagram code instead of the picture; GitHub's Mermaid version can also lag the newest syntax. | Open the PNG copies in `assets/diagrams/`, or use a viewer with Mermaid support. The diagrams use diagram types available since Mermaid 10 and were checked with Mermaid 11. |

---

## 11. Worked example at a glance

Telecom Leader small-hospital study, revised plan of 23 November 2026 (fixed costs halved). Figures are model outputs unless a source is named.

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
| Telecom Leader business team | About 30 / 80 / 150 people by the end of the pilot, scale and national phases |

The four charts that carry the case:

<p>
<img src="assets/charts/03_tam_sam_som.png" width="49%" alt="TAM, SAM and SOM in FY32">
<img src="assets/charts/05_roi_waterfall_30_beds.png" width="49%" alt="30-bed hospital value case">
<img src="assets/charts/11_revenue_and_ebitda.png" width="49%" alt="Revenue and EBITDA by year">
<img src="assets/charts/12_cumulative_cash.png" width="49%" alt="Cumulative cash by scenario">
</p>

*Figures 3, 5, 11 and 12: the market, the customer's return, profit, and the funding need (model output).*

---

## 12. Sources

Sources behind the factual figures in the worked example. All were used for the Telecom Leader study in November 2026. Practitioner guidance in this manual has no single source and is marked as such in the text.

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
- [YourStory: the parent group's investment in KareXpert](https://yourstory.com/companies/karexpert/amp)

**The company and comparables**
- [TelecomTalk: Telecom Leader fixed broadband 28.6 million, fixed wireless 14 million](https://telecomtalk.info/jioairfiber-crosses-14million-drives-75broadband-additions/1009792/) (June 2026 quarter)
- [5paisa: Telecom Leader customers from the DRHP](https://www.5paisa.com/blog/jio-platforms-by-the-numbers-5244-crore-customers-2685-crore-5g-users-and-its-network-scale) (2026)
- [Telecom Leader's consumer health app](https://healthhub.jio.com/healthhub/)
- [SoftwareSuggest: Marg ERP users and partner centres](https://www.softwaresuggest.com/marg-pharma-distribution)
- [Inc42: HealthPlix revenue, FY25](https://inc42.com/company/healthplix/overview/)

**Not verified.** The Digital Health Incentive Scheme's terms after Corrigendum 6 (November 2025) could not be confirmed; the plan treats the scheme as upside only.

**Tools used for the visuals**
- [GitHub Docs: Creating diagrams (Mermaid in Markdown files)](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)
- [Mermaid documentation](https://mermaid.js.org/)

---

## 13. List of figures and diagrams

**Figures** (data charts drawn by `model/make_charts.py`; all values are model outputs)

| # | Title | Section | File |
|---|---|---|---|
| 1 | Two sizing methods bracket the market | 4 · Section 3 | `assets/charts/01_market_triangulation.png` |
| 2 | Hospitals by bed-size band | 4 · Section 3 | `assets/charts/02_size_bands.png` |
| 3 | TAM, SAM and SOM in FY32 | 4 · Section 3; 11 | `assets/charts/03_tam_sam_som.png` |
| 4 | Segment map: count, wallet, serviceable market | 4 · Section 3 | `assets/charts/04_segment_map.png` |
| 5 | 30-bed hospital value case (waterfall) | 4 · Section 6; 11 | `assets/charts/05_roi_waterfall_30_beds.png` |
| 6 | Tier prices against the market range | 4 · Section 7 | `assets/charts/06_pricing_vs_market.png` |
| 7 | Unit economics by channel against guardrails | 4 · Section 8 | `assets/charts/07_unit_economics_by_channel.png` |
| 8 | New hospitals by channel | 4 · Section 9 | `assets/charts/08_channel_mix.png` |
| 9 | Implementers needed | 4 · Section 9 | `assets/charts/09_implementation_capacity.png` |
| 10 | Hospitals live by scenario | 4 · Section 10 | `assets/charts/10_hospitals_by_scenario.png` |
| 11 | Revenue and EBITDA | 4 · Section 10; 11 | `assets/charts/11_revenue_and_ebitda.png` |
| 12 | Cumulative cash and peak funding | 4 · Section 10; 11 | `assets/charts/12_cumulative_cash.png` |
| 13 | Operating costs by line | 4 · Section 10 | `assets/charts/13_operating_cost_mix.png` |
| 14 | Sensitivity of FY32 EBITDA (tornado) | 4 · Section 10 | `assets/charts/14_sensitivity_tornado.png` |

**Diagrams** (Mermaid source in `assets/diagrams/*.mmd`, PNG copy alongside)

| # | Title | Type | Section |
|---|---|---|---|
| 1 | Parts of a GTM study | Mind map | Summary |
| 2 | Order of work | Process flow | 1.3 |
| 3 | The 15 principles by group | Mind map | 2 |
| 4 | Workflow in four stages | Process flow | 3 |
| 5 | Source hierarchy | Stacked levels | 3 · Step 2 |
| 6 | How the 12 sections build the argument | Grouped blocks | 4 |
| 7 | Rating an assumption | Decision tree | 4 · Section 2 |
| 8 | Market sizing logic | Driver flow | 4 · Section 3 |
| 9 | Forces to product requirements | Three-column chain | 4 · Section 4 |
| 10 | Testing the right to win | Decision tree | 4 · Section 5 |
| 11 | Competitive positioning (illustrative) | 2×2 grid | 4 · Section 5 |
| 12 | Pains by persona | Mind map | 4 · Section 6 |
| 13 | Customer ROI logic | Driver tree | 4 · Section 6 |
| 14 | Choosing the pricing metric | Decision tree | 4 · Section 7 |
| 15 | Unit-economics driver tree | Driver tree | 4 · Section 8 |
| 16 | Channel model | Role map | 4 · Section 9 |
| 17 | Sales playbook | Process flow | 4 · Section 9 |
| 18 | Onboarding journey | Process flow | 4 · Section 9 |
| 19 | Roadmap with funding gates | Gantt | 4 · Section 10 |
| 20 | Release tests between gates | Gated flow | 4 · Section 10 |
| 21 | Risks by likelihood and impact | 2×2 grid | 4 · Section 11 |
| 22 | Deck storyline in five acts | Grouped blocks | 5 |
| 23 | Volume to EBITDA and peak funding | Driver tree | 6 |
| 24 | Change procedure | Process flow | 7 |
| 25 | Five review passes | Process flow | 8 |
| 26 | How the Telecom Leader study evolved | Grouped timeline | 9 |

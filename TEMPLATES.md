# GTM Study Templates

Blank tables for every section of the backup document described in `GTM_STUDY_MANUAL.md`, Section 4. Copy a block, delete the guidance lines in *italics*, and fill it in. Keep the column order: reviewers learn to scan it.

Near the end you will also find a **visuals plan** and seven **diagram starters** (process flow, decision tree, mind map, 2×2 grid, roadmap, driver tree, cause-and-effect chain). Section 1.4 of the manual says which visual suits which job.

Conventions to fill in once:

| Item | Value |
|---|---|
| Currency and units | *e.g. ₹; 1 lakh = 100,000; 1 crore = 10 million* |
| Fiscal year | *e.g. FY28 = April 2027 to March 2028* |
| Prices include tax? | *Yes / No* |
| Sizing unit | *e.g. bed, outlet, seat, vehicle* |
| Research date | *DD Month YYYY* |
| Working names | *e.g. product or programme names that are not final* |

---

## Header and revision note

```markdown
# [Company] [Segment] Business – Backup Document

[Date] · [Author]

**Revision, [date]:** [what changed]. [Sections affected]; [what did not change].
```

---

## Section 1: Purpose and conventions

```markdown
## 1. Purpose and conventions

This document holds the workings behind the [executive deck](LINK): every assumption, calculation and source behind its numbers. The recommendation is to [enter through …], [sell on …], and [scale through …]. The base case reaches [N customers] and [revenue] in [year], with peak funding of [amount].

- Money is in [currency] ([unit definitions]). Prices [include / exclude] [tax].
- Years are [fiscal year definition].
- "[Term]" means [definition]. "[Core market]" means [definition].
- [Working name] is a working name for the offer.
- Research is as of [date]. Figures marked as estimates are assumptions to test in the pilot.
```

---

## Section 2: Assumptions register

*Lead: "[N] assumptions drive the plan. [M] are low confidence, mostly about [areas], and the pilot is designed to test them first."*

*Confidence: High = an official or primary source states it directly. Medium = derived from sources, or a benchmark with a clear build-up. Low = judgement, or a weak source.*

| # | Assumption | Value | Source or rationale | Confidence |
|---|---|---|---|---|
| **Market** | | | | |
| 1 | Total providers in the country | | | | |
| 2 | Share in the target size range | | | | |
| 3 | Customers in scope (base case and range) | | | | |
| 4 | Size-band split | | | | |
| 5 | Share with the key payer or need (e.g. insured) | | | | |
| 6 | Digital maturity split by segment | | | | |
| 7 | Share in small chains or groups | | | | |
| **Customer economics** | | | | |
| 8 | Revenue of a typical small customer | | | | |
| 9 | Revenue of a typical large customer | | | | |
| 10 | Share of revenue affected by the key pain | | | | |
| 11–15 | Each ROI lever (leakage, deductions, cash cycle, staff time, waste) | | | |
| **The business** | | | | |
| 16 | List price per unit a month, by tier | | | |
| 17 | Tier mix | | | |
| 18 | Average units per customer; average discount | | | |
| 19 | Revenue per customer (ARPA) and its growth | | | |
| 20 | Gross margin path | | | |
| 21 | Annual logo churn path | | | |
| 22 | Acquisition cost by channel | | | |
| 23 | Implementation cost per go-live; onboarding fee collected | | | |
| 24 | New customers a year | | | |
| 25 | Value-added services per customer | | | |
| 26 | Product and engineering cost (with team build-up) | | | |
| 27 | G&A and partner programme cost (with build-up) | | | |
| 28 | Brand and marketing (fixed) | | | |
| 29 | Bundle price and attach rate | | | |
| 30 | Pre-launch spend | | | |
| **Sizing wallets** | | | | |
| 31 | Software wallet per customer a year, by segment | | | |
| 32 | Adjacent wallet per customer a year, by segment | | | |

---

## Section 3: Market sizing

*Lead: "[Country] has about [N] [customers] in scope; [n] of them form the core market. No registry counts them by size, so we triangulate."*

### Triangulation

| Method | Logic | Result |
|---|---|---|
| A. Provider count | [total providers] × [share in scope] | |
| B. Capacity count | [total capacity] × [share in scope] ÷ [average size] | |
| C. Floor check | [registry / scheme / network count] | |
| Base case | [why this point in the range] | [N] (range [low]–[high]) |

### Segments

| Segment | Customers | Avg size | Nothing / basic / legacy / modern | Software wallet a year | Adjacent wallet a year | Role |
|---|---|---|---|---|---|---|
| S1 | | | % / % / % / % | | | *Beachhead / Wave 2 / Direct / Not a target* |
| S2 | | | | | | |
| S3 | | | | | | |
| S4 | | | | | | |
| S5 (overlapping) | | | | | | |

### Software wallet check

| Segment | Avg size | Wallet a year | Implied price per unit a month | Check against our price | Check against market range ([source]) |
|---|---|---|---|---|---|
| | | | | | |

### Adjacent wallet build-up

*Drivers (state each as an assumption): connectivity per month; devices = [fixed] + [1 per N units] × [price] over [years]; services by segment.*

| Segment | Connectivity | Devices | Services | Bottom-up total | Figure used |
|---|---|---|---|---|---|
| | | | | | |

### Market value

| Measure | Definition | Today | Final plan year |
|---|---|---|---|
| TAM | All customers: software + adjacent wallet | | |
| SAM | Served segments, not locked in: software + bundled service | | |
| SOM | Plan revenue, built bottom-up | — | |

---

## Section 4: Adoption and forces

*Lead: "[Who] is driving adoption: [forces] now set deadlines and formats that [non-adopters] struggle to meet."*

Adoption estimate: *[x]% nothing or paper, [y]% basic tools, [z]% legacy products, [w]% modern products. Signals: [source 1], [source 2]. Typical spend: [range] ([source]).*

| Force | What it asks of the customer | Status (date) | Effect on demand |
|---|---|---|---|
| | | | |

*Money flow the forces touch: [e.g. claims paid a year, transactions, tax filings], [source].*

---

## Section 5: Competition and right to win

*Lead: "The market is [fragmented / concentrated]: [evidence]. No player [combines …], so [stance]."*

| Player | Who it serves | Deployment and price | How it sells | Strengths | Weaknesses for this segment |
|---|---|---|---|---|---|
| Do nothing / paper | | | | | |
| Local vendors | | | | | |
| [Leader 1] | | | | | |
| [Leader 2] | | | | | |
| Government / free option | | | | | |

### What the company brings and what it lacks

| Asset or gap | Evidence | How it helps or hurts | What to do |
|---|---|---|---|
| | | | |

---

## Section 6: Customer pains and the value case

*Lead: "A [typical customer] gains about [benefit] a year for an all-in cost of [cost], a [N×] return with payback in [months]; even at half the benefit the return is [N×]."*

### Pains by persona

| Who feels it | Biggest pain | Severity | Willingness to pay | What the solution changes |
|---|---|---|---|---|
| Economic buyer | | | | |
| Main daily user | | | | |
| Finance / admin | | | | |
| Other user | | | | |
| End customer (indirect) | | | | |

### Return on investment, year 1

| Line (per year) | Small customer | Large customer | How it is calculated |
|---|---|---|---|
| Customer revenue | | | units × utilisation × 365 × revenue per unit-day × uplift |
| Benefit 1 | | | |
| Benefit 2 | | | |
| Benefit 3 | | | |
| Benefit 4 | | | |
| Benefit 5 | | | |
| **Total benefit** | | | Sum |
| Software (recommended tier) | | | units × price × 12 |
| Bundle | | | price × 12 |
| Onboarding, spread over 3 years | | | fee ÷ 3 |
| **Total cost** | | | Sum |
| Return | | | benefit ÷ cost |
| Return at half the benefit | | | stress test |
| Payback | | | cost ÷ monthly benefit |

---

## Section 7: Pricing, packaging and terms

### Pricing metric

| Option | Verdict | Reason |
|---|---|---|
| Per [unit] per month | | |
| Per user per month | | |
| Per transaction | | |
| One-time licence | | |
| Free, paid by advertising or third parties | | |

### Benchmarks

| Benchmark | Price | Source |
|---|---|---|
| | | |

### Tiers

| Tier | List price | Onboarding fee | What it includes | Expected share of sales |
|---|---|---|---|---|
| Entry | | | | |
| Recommended | | | *must include the module that solves the top pain* | |
| Advanced | | | | |

### What typical customers pay

| Customer | Tier | Per month | Per year |
|---|---|---|---|
| | | | |

### Commercial terms

- Minimum size: 
- Prepay discount: 
- Price lock: 
- Bundle: 
- Financing: 
- Partner commission and clawback: 
- Value-added services: 

---

## Section 8: Unit economics

| Measure | Launch year | Steady-state year | Guardrail |
|---|---|---|---|
| Revenue per customer a year | | | — |
| Gross margin | | | ≥ [x]% by [year] |
| Blended acquisition cost | | | — |
| Net implementation cost | | | — |
| All-in acquisition cost | | | — |
| Payback | | | ≤ [12] months |
| Annual churn | | | ≤ [12]% |
| 5-year lifetime value | | | — |
| Lifetime value ÷ acquisition cost | | | ≥ [3]× |

| Channel | Share of new customers (launch → steady) | CAC | All-in cost | Payback | LTV : CAC | Launch-year payback |
|---|---|---|---|---|---|---|
| | | | | | | |
| Blended | 100% | | | | | |

---

## Section 9: Go-to-market, onboarding, implementation

- **Ideal customer:** 
- **Pilot clusters (confirm with data in 30 days):** 
- **Selection criteria:** 

| Rank | Channel | Who | Role | Economics |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |

**Analogue:** *[company] scaled to [N] customers through [channel] ([source]).*

### Sales playbook

1. Lead source:
2. Free diagnostic:
3. Demo on the customer's own data:
4. Proposal:
5. Contract (decision-maker; typical cycle):
6. Value review at day [N]:

### Partnerships to sign first

| Partner | What we get | What the partner gets |
|---|---|---|
| | | |

### Onboarding journey

| Day | Step | Owner | Done when |
|---|---|---|---|
| 0 | Contract | | |
| | Connect | | |
| | Set up and migrate data | | |
| | Train | | |
| | Go live | | |
| | Hypercare | | |
| | Value review | | |
| | Upgrade review | | |

### Implementation model

- Who does what (company / partners):
- Capacity: one implementer completes [N] go-lives a year; new customers of [list] need [list] implementers.
- Quality controls:
- Support model:

---

## Section 10: Projections, scenarios, sensitivity, funding

*Lead: "In the base case the company reaches [customers] and [revenue] by [year]. EBITDA turns positive in [year]; peak funding is [amount] in [year]; cumulative cash turns positive in [year]. [Drivers] move the result most."*

### Base case

| Line | Y1 | Y2 | Y3 | Y4 | Y5 |
|---|---|---|---|---|---|
| Customers at start | | | | | |
| New customers | | | | | |
| Customers lost | | | | | |
| Customers at end | | | | | |
| Revenue per customer | | | | | |
| Subscription revenue | | | | | |
| Onboarding fees | | | | | |
| Value-added services | | | | | |
| **Total revenue** | | | | | |
| Gross profit | | | | | |
| Sales and marketing | | | | | |
| Implementation | | | | | |
| Product and engineering | | | | | |
| G&A and partner programme | | | | | |
| **EBITDA** | | | | | |
| Cumulative cash (after pre-launch) | | | | | |
| Contribution margin | | | | | |
| Memo: revenue booked elsewhere | | | | | |

### Fixed-cost build-up

| Cost line | Y1 | Y5 | What it pays for (people × loaded cost + non-people costs) |
|---|---|---|---|
| Product and engineering | | | |
| G&A and partner programme | | | |
| Brand | | | |

What must be true for these costs to hold:
- 
- 

### Scenarios (final year)

| Driver or result | Conservative | Base | Aggressive |
|---|---|---|---|
| New customers, vs base | | 100% | |
| Price, vs base | | — | |
| Churn, vs base | | — | |
| Acquisition cost, vs base | | — | |
| Customers live | | | |
| Revenue | | | |
| EBITDA | | | |
| First EBITDA-positive year | | | |
| Peak funding | | | |
| Cumulative cash at end | | | |

### Sensitivity of final-year EBITDA (base [value])

| Driver | Low case | EBITDA | High case | EBITDA |
|---|---|---|---|---|
| New customers a year | −30% | | +30% | |
| Price per unit | −15% | | +15% | |
| Annual churn | +4 points | | −4 points | |
| Fixed costs | +20% | | −20% | |
| Acquisition cost | +25% | | −25% | |

### Funding gates

| Gate | Period | Release | What it buys | Criteria to release the next tranche |
|---|---|---|---|---|
| 1 Pilot | | | | |
| 2 Scale | | | | |
| 3 National | | | | |
| **Total** | | **= peak funding** | | |

**KPIs, reviewed monthly.** Leading: *pipeline, conversion, days to go-live, usage, module adoption, partner scorecards.* Lagging: *customers live, recurring revenue, net revenue retention, churn, contribution margin, NPS.*

---

## Section 11: Risks and mitigations

*Lead: "The [two] risks most likely to break the plan are [A] and [B]; both are tested in the pilot."*

| Risk | Likelihood | Impact | Early warning | Mitigation |
|---|---|---|---|---|
| Customers will not pay; cheaper rivals undercut | | | | |
| Implementation becomes the bottleneck | | | | |
| Usage fades and customers leave after year 1 | | | | |
| Dependence on, or conflict with, a key partner | | | | |
| Data trust and compliance | | | | |
| Payer or regulatory change | | | | |
| *Any risk created by the latest revision* | | | | |

---

## Section 12: Sources

```markdown
## 12. Sources

All pages were accessed in [month year]. Secondary reports of official data should be checked against the original before external use.

**Market size and customer economics**
- [Title](URL) (date)

**Regulation and payers**
- [Title](URL) (date)

**Adoption, prices and competitors**
- [Title](URL) (date)

**The company and comparables**
- [Title](URL) (date)

**Not verified:** [source or figure], [what still needs confirming].
```

---

## Visuals plan

Fill this in after the storyline and before you draw anything. Each row needs a message; a visual without a message is decoration. See `GTM_STUDY_MANUAL.md`, Section 1.4, for which visual suits which job.

| Backup section | Message the visual must carry (a full sentence) | Visual | Data and source | Slide | Figure or diagram no. |
|---|---|---|---|---|---|
| 2 Assumptions register | *e.g. "14 of 30 assumptions are Low; most concern customer economics"* | *Table; decision tree for ratings* | | — | |
| 3 Market sizing | | *Dot range; size bands; TAM/SAM/SOM bars; segment bubbles* | | 3, 5 | |
| 4 Adoption and forces | | *Three-column chain; fact cards* | | 4 | |
| 5 Competition and right to win | | *Decision tree; 2×2 grid (illustrative)* | | 7, 8 | |
| 6 Pains and value case | | *Persona mind map; ROI driver tree; waterfall* | | 6 | |
| 7 Pricing | | *Metric decision tree; price lines over the market range* | | 9 | |
| 8 Unit economics | | *Driver tree; channel bars with guardrails* | | 10 | |
| 9 GTM and implementation | | *Channel map; playbook flow; onboarding flow; mix bars; capacity bars* | | 11, 12 | |
| 10 Projections and funding | | *Scenario lines; revenue and EBITDA panels; cash line; cost stack; tornado; roadmap; gate flow* | | 13, 14 | |
| 11 Risks | | *Likelihood × impact grid* | | 15 | |

**Chart checklist** (tick for every chart)

- [ ] The title states the finding as a sentence; the subtitle gives the measure, unit and source.
- [ ] One axis; two measures with different scales are split into two panels.
- [ ] Colours follow the job: one blue for one series; blue, orange, aqua, yellow for categories; grey for out of scope; red and blue only for loss and gain, with signs printed.
- [ ] Data labelled directly; a legend only where labels would collide.
- [ ] Drawn from the model run (`python model/make_charts.py`), not by hand.

---

## Diagram starters

Copy a starter from `assets/diagrams/starters/` into `assets/diagrams/`, rename it, and replace the placeholder text. To show it in a Markdown file, write the start marker `<!-- diagram: d27_your_diagram -->` on one line, an empty Mermaid code block on the next lines, and the end marker `<!-- /diagram -->` after it, as in the starters below. Then run `python tools/sync_diagrams.py`, which copies the Mermaid text from the `.mmd` file into the block.

Keep each diagram to about 12 boxes and five per row. Use `<br/>` for a second line inside a box. Put any label that contains punctuation inside double quotes.

**1. Process flow, in rows** (sales playbook, onboarding, change procedure)

<!-- diagram: starters/s01_process_flow -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart TB
  subgraph R1["Stage 1: replace"]
    direction LR
    A["Step 1<br/>owner or detail"] --> B["Step 2<br/>owner or detail"] --> C["Step 3<br/>owner or detail"]
  end
  subgraph R2["Stage 2: replace"]
    direction LR
    D["Step 4<br/>owner or detail"] --> E["Step 5<br/>the outcome"]
  end
  R1 --> R2
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class E key
  class A,B,C,D soft
```
<!-- /diagram -->

**2. Decision tree** (rate an assumption, test the right to win, choose a pricing metric)

<!-- diagram: starters/s02_decision_tree -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart TD
  A["Item to classify"] --> Q1{{"Question 1?"}}
  Q1 -- no --> X["Outcome A<br/>what to do"]
  Q1 -- yes --> Q2{{"Question 2?"}}
  Q2 -- no --> Y["Outcome B<br/>what to do"]
  Q2 -- yes --> Z["Outcome C<br/>what to do"]
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class Z key
  class A,Q1,Q2,X,Y soft
```
<!-- /diagram -->

**3. Mind map** (parts of a whole, pains by persona)

<!-- diagram: starters/s03_mind_map -->
```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#0f4a96", "primaryTextColor": "#ffffff", "cScale0": "#0f4a96", "cScaleLabel0": "#ffffff", "cScale1": "#257de0", "cScaleLabel1": "#ffffff", "cScale2": "#84b9f3", "cScaleLabel2": "#191919", "cScale3": "#1b64be", "cScaleLabel3": "#ffffff", "cScale4": "#c9dcf5", "cScaleLabel4": "#191919", "cScale5": "#5a9be8", "cScaleLabel5": "#191919"}}}%%
mindmap
  root((Topic))
    Branch 1
      Point 1a
      Point 1b
    Branch 2
      Point 2a
    Branch 3
      Point 3a
      Point 3b
    Branch 4
      Point 4a
```
<!-- /diagram -->

**4. 2×2 grid** (competitive positioning, risks). Coordinates run from 0 to 1. Label judgement-based positions "illustrative".

<!-- diagram: starters/s04_two_by_two -->
```mermaid
%%{init: {"themeVariables": {"quadrant1Fill": "#dbe8fa", "quadrant2Fill": "#eef3fb", "quadrant3Fill": "#f7f9fc", "quadrant4Fill": "#eef3fb", "quadrant1TextFill": "#191919", "quadrant2TextFill": "#191919", "quadrant3TextFill": "#191919", "quadrant4TextFill": "#191919", "quadrantPointFill": "#257de0", "quadrantPointTextFill": "#191919", "quadrantXAxisTextFill": "#666666", "quadrantYAxisTextFill": "#666666", "quadrantTitleFill": "#191919", "quadrantInternalBorderStrokeFill": "#c2c2c2", "quadrantExternalBorderStrokeFill": "#c2c2c2"}}}%%
quadrantChart
  title Replace with a title that states the finding
  x-axis Low criterion X --> High criterion X
  y-axis Low criterion Y --> High criterion Y
  quadrant-1 Top right meaning
  quadrant-2 Top left meaning
  quadrant-3 Bottom left meaning
  quadrant-4 Bottom right meaning
  Item A: [0.25, 0.70]
  Item B: [0.60, 0.40]
  Item C: [0.80, 0.85]
```
<!-- /diagram -->

**5. Roadmap with gates** (phases, funding tranches, gate reviews)

<!-- diagram: starters/s05_roadmap_gantt -->
```mermaid
%%{init: {"gantt": {"leftPadding": 90, "fontSize": 13, "sectionFontSize": 13, "barHeight": 26}, "themeVariables": {"taskBkgColor": "#257de0", "taskBorderColor": "#1b64be", "taskTextColor": "#ffffff", "taskTextLightColor": "#ffffff", "taskTextOutsideColor": "#191919", "taskTextDarkColor": "#191919", "sectionBkgColor": "#f7f9fc", "altSectionBkgColor": "#ffffff", "sectionBkgColor2": "#eef3fb", "gridColor": "#e7e7e7", "titleColor": "#191919"}}}%%
gantt
  title Replace with the roadmap title
  dateFormat YYYY-MM-DD
  axisFormat %b %Y
  tickInterval 6month
  todayMarker off
  section Phase 1
  Budget, what it buys :p1, 2027-01-01, 2027-09-30
  Gate 1 review :milestone, m1, 2027-09-30, 0d
  section Phase 2
  Budget, what it buys :p2, 2027-10-01, 2028-09-30
  Gate 2 review :milestone, m2, 2028-09-30, 0d
  section Phase 3
  Budget, what it buys :p3, 2028-10-01, 2029-12-31
```
<!-- /diagram -->

**6. Driver tree** (ROI case, unit economics, revenue to EBITDA). The `~~~` links are invisible; they keep the boxes in a group stacked.

<!-- diagram: starters/s06_driver_tree -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart LR
  subgraph IN["Inputs"]
    direction TB
    I1["Input 1"] ~~~ I2["Input 2"] ~~~ I3["Input 3"]
  end
  subgraph MID["Building blocks"]
    direction TB
    B1["Block 1<br/>formula"] ~~~ B2["Block 2<br/>formula"]
  end
  R{{"Result<br/>formula and guardrail"}}
  IN --> MID --> R
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class R key
  class I1,I2,I3,B1,B2 soft
```
<!-- /diagram -->

**7. Cause-and-effect chain** (forces → customer actions → product requirements)

<!-- diagram: starters/s07_cause_effect_chain -->
```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart LR
  subgraph F["Force"]
    direction TB
    f1["Force 1"]
    f2["Force 2"]
  end
  subgraph D["What the customer must now do"]
    direction TB
    d1["Action 1"]
    d2["Action 2"]
  end
  subgraph P["What the product must have"]
    direction TB
    p1["Requirement 1"]
    p2["Requirement 2"]
  end
  f1 --> d1 --> p1
  f2 --> d2 --> p2
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class p1,p2 key
  class f1,f2,d1,d2 soft
```
<!-- /diagram -->

---

## Deck storyline checklist

| # | Slide | Action title (full sentence) | Key number | Visual | Source line |
|---|---|---|---|---|---|
| 1 | Cover | | | | |
| 2 | Executive summary | | | | |
| 3 | Market opportunity | | | | |
| 4 | Why now | | | | |
| 5 | Segments | | | | |
| 6 | Customer problem and value | | | | |
| 7 | Competition and positioning | | | | |
| 8 | Right to win | | | | |
| 9 | Offer | | | | |
| 10 | Unit economics | | | | |
| 11 | Go-to-market | | | | |
| 12 | Onboarding and implementation | | | | |
| 13 | Roadmap | | | | |
| 14 | Financials | | | | |
| 15 | Risks and decision | | | | |

---

## Cover email

```text
Subject: Case Study Submission – [Topic]

Dear [Name],

Please find attached my submission for the case study on [topic]:
1. Executive presentation ([N] slides): [one line]
2. Backup document: assumptions register, market sizing, unit economics, financial projections and sources

In brief, the plan recommends [two sentences with headline numbers].

Please note that the presentation sets out the structure of my GTM strategy and the reasoning behind each choice. The figures are based on public sources and clearly labelled estimates; given the timeline and the lack of access to internal data, these assumptions could not be independently verified. Each is listed in the backup document with its source and confidence level, and the proposed pilot is designed to validate the most critical ones.

I would welcome the opportunity to present the recommendation in an online meeting. Could you please suggest a convenient time slot? I am available on [days and times].

Yours sincerely,
[Name]
[Phone] | [Email]
```

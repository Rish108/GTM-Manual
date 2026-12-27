# GTM Study Toolkit

A method, templates and a financial model for building go-to-market (GTM) strategies, executive decks and backup documents for B2B market-entry studies.

Built from a worked example: Telecom Leader (a placeholder for a leading Indian telecom provider) entering India's small-hospital (<100 beds) software market, November 2026.

## What's inside

| File | What it is | When to use it |
|---|---|---|
| [`GTM_STUDY_MANUAL.md`](GTM_STUDY_MANUAL.md) | The manual: 15 GTM principles, a 10-step workflow, a section-by-section blueprint of the backup document, the deck storyline, formulas, a dependency map, a quality checklist, lessons learned, and a visual toolkit with 14 charts and 26 diagrams | Read first; keep open while you work |
| [`TEMPLATES.md`](TEMPLATES.md) | Blank tables for all 12 backup-document sections, a visuals plan, seven diagram starters, the deck storyline and the cover email | Copy into your document as you build each section |
| [`PROMPT_TEMPLATE.md`](PROMPT_TEMPLATE.md) | A reusable research-and-build prompt for an AI research tool, plus 10 follow-up prompts for checking the work and adding visuals | At the start, and after the first draft |
| [`model/gtm_model.py`](model/gtm_model.py) | The financial model: market sizing, customer ROI, five-year projection, unit economics, scenarios and sensitivity | Before writing any slide; every number comes from here |
| [`model/make_charts.py`](model/make_charts.py) | Draws the 14 data charts into `assets/charts/` from the model | After every model run |
| [`assets/diagrams/`](assets/diagrams/) | 26 diagrams as Mermaid text (`.mmd`) with PNG copies; `starters/` holds 7 blank templates | Edit the `.mmd` file; drop the PNG onto slides |
| [`tools/sync_diagrams.py`](tools/sync_diagrams.py) | Copies each `.mmd` file into the Markdown files, checks they are in step, and redraws the PNGs | After editing a diagram |

## Quick start

```bash
# Python 3.9+; the model needs no third-party packages
python model/gtm_model.py                    # print the full report for the worked example
python model/gtm_model.py --json out.json    # also save every output as JSON

# Charts (needs matplotlib)
pip install -r requirements.txt
python model/make_charts.py                  # redraw assets/charts/*.png from the model

# Diagrams
python tools/sync_diagrams.py                # copy assets/diagrams/*.mmd into the Markdown files
python tools/sync_diagrams.py --check        # exit 1 if any diagram block is out of date
python tools/sync_diagrams.py --render       # redraw the PNG copies (needs Node.js: npm install -g @mermaid-js/mermaid-cli)
```

GitHub draws the Mermaid diagrams in the Markdown files directly. Other viewers may show the code instead; use the PNG copies in `assets/diagrams/`.

To model a new study:

1. Copy `model/gtm_model.py`.
2. Edit the `CONFIG` block: market counts and size bands, segments and wallets, pricing tiers, plan inputs (new customers, churn, margins, acquisition costs by channel, fixed costs), ROI cases, scenarios and sensitivity ranges.
3. Run it and record every input in the assumptions register (`TEMPLATES.md`, Section 2).
4. Run `model/make_charts.py` (edit titles and labels in it for your study) and adapt the diagrams from `assets/diagrams/starters/`.

## The method in one paragraph

Clarify the brief; refine it into a structured prompt; research with official sources first and open every page you cite; build the model before any slide; write the slide titles as a story; build a 12–15 slide deck that states the answer first; build a 12-section backup document that holds every assumption, calculation and source; run the quality checklist; deliver links plus Word and PDF copies; and, when an input changes, rerun the model and use the dependency map to update every affected slide and section.

## Worked example results (revised plan, fixed costs halved)

| Item | Value |
|---|---|
| Customers in scope | ~35,000 private hospitals under 100 beds (range 25,000–40,000) |
| Beachhead | ~11,100 insured nursing homes, 10–50 beds |
| Customer return | 4.2× for a 30-bed hospital (2.1× at half the benefit) |
| FY32 base case | 7,755 hospitals, ₹248 crore revenue, ₹83 crore EBITDA |
| First EBITDA-positive year | FY31 |
| Peak funding | ₹90 crore, released in tranches of ₹25 / ₹35 / ₹30 crore |

Figures are model outputs; sources for the inputs are listed in the manual, Section 12.

<p>
<img src="assets/charts/03_tam_sam_som.png" width="49%" alt="TAM, SAM and SOM in FY32">
<img src="assets/charts/12_cumulative_cash.png" width="49%" alt="Cumulative cash and peak funding">
</p>

The manual carries 14 charts like these and 26 diagrams; its Section 13 lists them all.

## Licence and use

Personal reference material. The worked example uses public sources and labelled estimates; it is not based on any company's internal data.

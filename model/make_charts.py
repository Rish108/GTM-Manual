"""
make_charts.py - draws the manual's data charts from the financial model.

Every chart reads its numbers from gtm_model.py, so the charts always match the
model. Rerun this script whenever you change CONFIG.

    python model/make_charts.py            # writes PNGs to assets/charts/

Requires matplotlib (pip install matplotlib).

Design rules (from a validated data-visualisation method):
- One axis per chart; no dual axes. Two measures -> two panels.
- Categorical colours in a fixed order: blue, orange, aqua, yellow.
  Validated for colour-vision deficiency; orange, aqua and yellow fall below
  3:1 contrast on white, so every chart that uses them carries direct labels.
- Positive / negative values use a blue / red diverging pair, and the sign is
  always printed, so colour never carries meaning alone.
- Thin bars, hairline solid gridlines, text in neutral inks (never the series colour).
"""

from __future__ import annotations

import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gtm_model as gm  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "charts")

# ---- palette (light mode, validated) ---------------------------------------
BLUE, ORANGE, AQUA, YELLOW = "#257de0", "#f47230", "#00b894", "#f2a600"
RED = "#ec4647"                    # negative pole of the diverging pair
DEEP = "#0f4a96"                   # totals in a waterfall (blue ramp step 650)
LIGHT_BLUE, MID_BLUE = "#84b9f3", "#1b64be"  # ordinal pair: earlier vs later year
GREY = "#a8a8a8"                   # de-emphasised marks
BAND = "#eef3fb"                   # range bands
INK, INK2 = "#191919", "#666666"   # primary and secondary text
GRID, AXIS = "#e7e7e7", "#c2c2c2"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": AXIS,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "axes.titlecolor": INK, "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.facecolor": "white", "axes.spines.top": False, "axes.spines.right": False,
})

CR, L = gm.CR, gm.L


def rupee_cr(x, _=None):
    return f"₹{x:,.0f} cr"


def fmt_signed(v):
    return f"+{v:,.0f}" if v > 0 else f"−{abs(v):,.0f}"


def style(ax, grid="y"):
    ax.grid(axis=grid, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    if grid == "y":
        ax.spines["left"].set_visible(False)
    else:
        ax.spines["bottom"].set_visible(False)


def title(fig, main, sub):
    fig.text(0.02, 0.965, main, fontsize=13, fontweight="bold", color=INK, va="top")
    fig.text(0.02, 0.905, sub, fontsize=9.5, color=INK2, va="top")


def share_words(x):
    """Plain-language share for titles: 0.26 -> 'about a quarter'."""
    words = [(0.1, "a tenth"), (0.2, "a fifth"), (0.25, "a quarter"), (1 / 3, "a third"), (0.5, "half"),
             (2 / 3, "two-thirds"), (0.75, "three-quarters")]
    v, w = min(words, key=lambda vw: abs(x - vw[0]))
    return f"about {w}" if abs(x - v) <= 0.03 else f"{x:.0%}"


def save(fig, name):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=180)
    plt.close(fig)
    print("wrote", os.path.relpath(path))


def main():
    cfg = gm.CONFIG
    mk = gm.size_market(cfg)
    sc = gm.run_scenarios(cfg)
    base = sc["base"]
    years = cfg["meta"]["years"]
    sens = gm.run_sensitivity(cfg)
    ue = [gm.unit_economics(cfg, 0), gm.unit_economics(cfg, 2)]
    roi30 = gm.roi_case(cfg, cfg["roi"]["cases"][0])

    # 01 Market triangulation -------------------------------------------------
    fig, ax = plt.subplots(figsize=(9, 4.2))
    fig.subplots_adjust(left=0.30, right=0.95, top=0.78, bottom=0.14)
    title(fig, "Two sizing methods bracket the market; the base case sits between them",
          "Private hospitals with fewer than 100 beds, India (model output)")
    rows = [("C. Floor check: PM-JAY private\nhospitals (most are small)", 14194),
            ("B. Beds × share in small hospitals\n÷ average size", mk["method_b"]),
            ("A. Private hospitals × share\nunder 100 beds", mk["method_a"])]
    ax.axvspan(25000, 40000, color=BAND, zorder=0)
    ax.vlines(mk["base_count"], -0.45, 2.45, color=BLUE, linewidth=2, zorder=1)
    for i, (lab, v) in enumerate(rows):
        ax.plot(v, i, "o", markersize=9, color=INK if i else GREY, markeredgecolor="white",
                markeredgewidth=2, zorder=3)
        ax.text(v + 900, i, f"{v:,.0f}" + ("  (at least)" if i == 0 else ""), va="center", color=INK, fontsize=9.5)
    ax.text(mk["base_count"], 2.62, f"Base case {mk['base_count']:,}", ha="center", color=INK, fontsize=9.5,
            fontweight="bold")
    ax.text(32500, -0.72, "Range used: 25,000–40,000", ha="center", color=INK2, fontsize=9,
            bbox=dict(facecolor=BAND, edgecolor="none", pad=1))
    ax.set_yticks(range(3), [r[0] for r in rows], fontsize=9.5, color=INK)
    ax.set_xlim(0, 46000)
    ax.set_ylim(-0.95, 2.95)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:,.0f}"))
    style(ax, "x")
    save(fig, "01_market_triangulation.png")

    # 02 Size bands ------------------------------------------------------------
    bands = mk["band_count"]
    labels = ["Under 10 beds", "10–30 beds", "30–50 beds", "50–100 beds"]
    vals = [bands["<10"], bands["10-30"], bands["30-50"], bands["50-100"]]
    fig, ax = plt.subplots(figsize=(9, 3.8))
    fig.subplots_adjust(left=0.17, right=0.93, top=0.76, bottom=0.12)
    title(fig, f"{mk['core_market']:,.0f} of {mk['base_count']:,} small hospitals have 10–100 beds: the core market",
          "Hospitals by bed count, base case (model output from NIPFP bed-size shares)")
    colors = [GREY, BLUE, BLUE, BLUE]
    y = list(range(len(vals)))[::-1]
    ax.barh(y, vals, height=0.42, color=colors)
    for yi, v, lab in zip(y, vals, labels):
        ax.text(v + 200, yi, f"{v:,.0f}", va="center", color=INK, fontsize=9.5)
    ax.text(bands["<10"] + 2300, y[0], "not a target", va="center", color=INK2, fontsize=9)
    ax.set_yticks(y, labels, color=INK)
    ax.set_xlim(0, 19500)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:,.0f}"))
    style(ax, "x")
    save(fig, "02_size_bands.png")

    # 03 TAM / SAM / SOM ---------------------------------------------------------
    som = base["revenue"][-1] / CR
    items = [("TAM", mk["tam_target_cr"], "All 35,000 hospitals: software\n+ connectivity, devices, services"),
             ("SAM", mk["sam_target_cr"], "10–100 beds, not on a modern\ncloud system: software + connectivity"),
             ("SOM", som, f"Jio base-case revenue\n({base['end'][-1]:,.0f} hospitals)")]
    fig, ax = plt.subplots(figsize=(9, 3.8))
    fig.subplots_adjust(left=0.36, right=0.93, top=0.76, bottom=0.12)
    title(fig, f"Jio's {years[-1]} revenue target is {share_words(som / mk['sam_target_cr'])} of the serviceable market",
          "Market value in FY32, ₹ crore a year (model output)")
    y = [2, 1, 0]
    ax.barh(y, [i[1] for i in items], height=0.42, color=[DEEP, BLUE, LIGHT_BLUE])
    for yi, (lab, v, d) in zip(y, items):
        ax.text(v + 25, yi, rupee_cr(v), va="center", color=INK, fontsize=10, fontweight="bold")
    ax.set_yticks(y, [f"{i[0]}  {i[2]}" for i in items], color=INK, fontsize=9)
    ax.set_xlim(0, 2150)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:,.0f}"))
    style(ax, "x")
    save(fig, "03_tam_sam_som.png")

    # 04 Segment map (bubble) ----------------------------------------------------
    segs = mk["segments"]
    fig, ax = plt.subplots(figsize=(9, 4.8))
    fig.subplots_adjust(left=0.1, right=0.95, top=0.80, bottom=0.13)
    title(fig, "The beachhead pairs a large hospital count with a mid-sized software wallet",
          "Segments by number of hospitals and software wallet; bubble area = serviceable market today (model output)")
    names = {"S1": "Micro, <10 beds\n(not a target)", "S2": "Insured nursing homes\n(beachhead)",
             "S3": "Cash-led nursing homes\n(wave 2)", "S4": "50–100 beds\n(direct sales)"}
    for s in segs:
        x, yv = s["count"] / 1000, s["software_wallet"] / L
        size = max(s["sam"] / CR, 15) * 6
        beach = s["id"] == "S2"
        ax.scatter(x, yv, s=size, color=BLUE if beach else GREY, alpha=0.9 if beach else 0.6,
                   edgecolor="white", linewidth=2, zorder=3)
        off = {"S1": (0.5, 0.55), "S2": (-3.6, 1.55), "S3": (0.9, -0.8), "S4": (0.9, 0.1)}[s["id"]]
        ax.text(x + off[0], yv + off[1], names[s["id"]] + (f"\nSAM ₹{s['sam']/CR:,.0f} cr" if s["sam"] else ""),
                fontsize=9, color=INK, fontweight="bold" if beach else "normal", va="center")
    ax.set_xlabel("Hospitals in segment (thousands)")
    ax.set_ylabel("Software wallet, ₹ lakh a year")
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 9)
    style(ax, "both")
    save(fig, "04_segment_map.png")

    # 05 Customer ROI waterfall (30 beds) ---------------------------------------
    steps = list(roi30["lines"].items())
    fig, ax = plt.subplots(figsize=(9, 4.6))
    fig.subplots_adjust(left=0.08, right=0.97, top=0.80, bottom=0.2)
    title(fig, f"A 30-bed hospital gains ₹{roi30['benefit']/L:.1f} lakh a year for ₹{roi30['cost']/L:.1f} lakh: "
               f"a {roi30['roi_x']:.1f}× return",
          "Year-1 value case, ₹ lakh (model output; every driver is a low-confidence assumption to test in the pilot)")
    short = ["Billing leakage\nrecovered", "Fewer claim\ndeductions", "Faster claim\ncash", "Staff time\nfreed",
             "Pharmacy\nlosses avoided"]
    run = 0
    xs, labels = [], []
    for i, ((_, v), lab) in enumerate(zip(steps, short)):
        ax.bar(i, v / L, bottom=run, width=0.5, color=BLUE)
        ax.text(i, run + v / L + 0.25, f"+{v/L:.1f}", ha="center", color=INK, fontsize=9.5)
        run += v / L
        labels.append(lab)
    i += 1
    ax.bar(i, run, width=0.5, color=DEEP)
    ax.text(i, run + 0.25, f"{run:.1f}", ha="center", color=INK, fontsize=10, fontweight="bold")
    labels.append("Total\nbenefit")
    i += 1
    cost = roi30["cost"] / L
    ax.bar(i, cost, bottom=run - cost, width=0.5, color=RED)
    ax.text(i, run + 0.25, f"−{cost:.1f}", ha="center", color=INK, fontsize=9.5)
    labels.append("Jio cost\n(all-in)")
    i += 1
    ax.bar(i, run - cost, width=0.5, color=DEEP)
    ax.text(i, run - cost + 0.25, f"{run - cost:.1f}", ha="center", color=INK, fontsize=10, fontweight="bold")
    labels.append("Net gain")
    ax.set_xticks(range(len(labels)), labels, fontsize=8.8, color=INK)
    ax.set_ylim(0, 17.5)
    style(ax, "y")
    save(fig, "05_roi_waterfall_30_beds.png")

    # 06 Pricing vs market range -------------------------------------------------
    tiers = cfg["pricing"]["tiers"]
    beds = list(range(10, 101, 5))
    fig, ax = plt.subplots(figsize=(9, 4.8))
    fig.subplots_adjust(left=0.09, right=0.76, top=0.80, bottom=0.12)
    g_lo, g_hi = (30 * tiers["Growth"]["per_unit_month"] * 12 / L, 100 * tiers["Growth"]["per_unit_month"] * 12 / L)
    inside = 3 <= g_lo and g_hi <= 12
    title(fig, f"Growth-tier prices for 30–100 beds sit {'inside' if inside else 'outside'} the ₹3–12 lakh market range",
          "Annual list price by hospital size vs market range for cloud hospital software (OneCity, 2026), ₹ lakh.\n"
          "Dot: a 30-bed hospital on the Growth tier")
    ax.fill_between([5, 25], 0.5, 3, color=BAND, zorder=0)
    ax.fill_between([25, 100], 3, 12, color=BAND, zorder=0)
    ax.text(60, 11.3, "Market range, 25–100 beds: ₹3–12 lakh", color=INK2, fontsize=9, ha="center")
    ax.text(6, 3.9, "5–25 beds:\n₹0.5–3 lakh", color=INK2, fontsize=8.5, ha="left", va="bottom")
    for (name, t), col in zip(tiers.items(), [BLUE, ORANGE, AQUA]):
        b = [x for x in beds if name != "Advanced" or x >= 20]
        v = [x * t["per_unit_month"] * 12 / L for x in b]
        ax.plot(b, v, color=col, linewidth=2, solid_capstyle="round")
        ax.text(101.5, v[-1], f"{name} ₹{t['per_unit_month']:,}/bed\n₹{v[-1]:.1f} L at 100 beds",
                va="center", fontsize=8.8, color=INK)
    g30 = 30 * tiers["Growth"]["per_unit_month"] * 12 / L
    ax.plot(30, g30, "o", color=ORANGE, markersize=8, markeredgecolor="white", markeredgewidth=2, zorder=4)
    ax.annotate(f"₹{g30:.2f} L", (30, g30), (44, 3.55), ha="left", va="center", fontsize=9, color=INK,
                arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8, shrinkA=0, shrinkB=5))
    ax.set_xlim(5, 100)
    ax.set_ylim(0, 16)
    ax.set_xlabel("Beds")
    ax.set_ylabel("₹ lakh a year")
    style(ax, "y")
    save(fig, "06_pricing_vs_market.png")

    # 07 Unit economics by channel (two panels) ----------------------------------
    chans = [("partner", "Certified partners"), ("ecosystem", "Ecosystem referrals"), ("direct", "Jio direct sales")]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.4))
    fig.subplots_adjust(left=0.17, right=0.97, top=0.76, bottom=0.12, wspace=0.55)
    names = {"partner": "certified partners", "ecosystem": "ecosystem referrals", "direct": "direct sales"}
    def passes(u, c):
        return u["channels"][c]["payback_months"] <= 12 and u["channels"][c]["ltv_cac"] >= 3
    all_steady = all(passes(ue[1], c) for c, _ in chans)
    launch_miss = [names[c] for c, _ in chans if not passes(ue[0], c)]
    missed = {("payback" if ue[0]["channels"][c]["payback_months"] > 12 else "LTV:CAC")
              for c, _ in chans if not passes(ue[0], c)}
    t7 = (f"Every channel clears the guardrails by {ue[1]['year']}" if all_steady
          else f"Not every channel clears the guardrails by {ue[1]['year']}")
    t7 += (f"; {', '.join(launch_miss)} miss{'es' if len(launch_miss) == 1 else ''} {' and '.join(sorted(missed))} "
           f"only at launch" if launch_miss and all_steady else "")
    title(fig, t7,
          "Unit economics by channel, launch year (FY28) vs steady state (FY30) (model output)")
    for ax, key, guard, lab, fmt in [(axes[0], "payback_months", 12, "Payback, months (guardrail ≤ 12)", "{:.1f}"),
                                     (axes[1], "ltv_cac", 3, "5-year LTV ÷ CAC (guardrail ≥ 3×)", "{:.1f}×")]:
        rows = chans + [("blended", "Blended")]
        for j, (u, col, yoff) in enumerate([(ue[0], LIGHT_BLUE, 0.17), (ue[1], MID_BLUE, -0.17)]):
            for i, (c, _) in enumerate(rows):
                v = u["blended"][key] if c == "blended" else u["channels"][c][key]
                yi = len(rows) - 1 - i + yoff
                ax.barh(yi, v, height=0.3, color=col)
                ax.text(v + (0.25 if key == "payback_months" else 0.2), yi, fmt.format(v), va="center",
                        fontsize=8.5, color=INK)
        ax.axvline(guard, color=INK2, linewidth=1)
        ax.set_yticks(range(len(rows))[::-1], [r[1] for r in rows], color=INK, fontsize=9)
        ax.set_title(lab, fontsize=9.5, color=INK, loc="left")
        ax.set_xlim(0, 15.5 if key == "payback_months" else 15)
        style(ax, "x")
    fig.legend(handles=[Patch(color=LIGHT_BLUE, label="FY28 (launch)"),
                        Patch(color=MID_BLUE, label="FY30 (steady state)")],
               loc="upper right", bbox_to_anchor=(0.98, 0.93), ncol=2, frameon=False, fontsize=8.5)
    save(fig, "07_unit_economics_by_channel.png")

    # 08 Channel mix (100% stacked) ----------------------------------------------
    mix = cfg["plan"]["channel_mix"]
    fig, ax = plt.subplots(figsize=(9, 4.4))
    fig.subplots_adjust(left=0.08, right=0.80, top=0.80, bottom=0.10)
    title(fig, "Partners take over from Jio's own sales force as the business scales",
          "Share of new hospitals by channel (model input)")
    order = [("partner", "Certified partners", BLUE), ("ecosystem", "Ecosystem referrals", ORANGE),
             ("direct", "Jio direct sales", AQUA)]
    for i, m in enumerate(mix):
        bottom = 0
        for key, name, col in order:
            v = m[key] * 100
            ax.bar(i, v, bottom=bottom, width=0.5, color=col, edgecolor="white", linewidth=2)
            ax.text(i, bottom + v / 2, f"{v:.0f}%", ha="center", va="center",
                    color="white" if col == BLUE else INK, fontsize=9, fontweight="bold")
            bottom += v
    last = mix[-1]
    bottom = 0
    for key, name, col in order:
        v = last[key] * 100
        ax.text(len(mix) - 0.6, bottom + v / 2, name, va="center", fontsize=9, color=INK)
        bottom += v
    ax.set_xticks(range(len(years)), years, color=INK)
    ax.set_ylim(0, 100)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:.0f}%"))
    style(ax, "y")
    save(fig, "08_channel_mix.png")

    # 10 Hospitals live by scenario --------------------------------------------
    fig, ax = plt.subplots(figsize=(9, 4.6))
    fig.subplots_adjust(left=0.09, right=0.82, top=0.80, bottom=0.10)
    title(fig, f"The base case reaches {base['end'][-1]:,.0f} hospitals by {years[-1]}, "
               f"{share_words(base['end'][-1] / mk['core_market'])} of the core market",
          "Hospitals live at year end, three scenarios (model output)")
    for name, col in [("base", BLUE), ("conservative", ORANGE), ("aggressive", AQUA)]:
        v = sc[name]["end"]
        ax.plot(years, v, color=col, linewidth=2, marker="o", markersize=5, markeredgecolor="white",
                markeredgewidth=1.5)
        ax.text(4.12, v[-1], f"{name.capitalize()}  {v[-1]:,.0f}", va="center", fontsize=9.5, color=INK)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:,.0f}"))
    ax.set_ylim(0, 12500)
    style(ax, "y")
    save(fig, "10_hospitals_by_scenario.png")

    # 11 Revenue and EBITDA (two panels, one axis each) ---------------------------
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.4))
    fig.subplots_adjust(left=0.07, right=0.98, top=0.76, bottom=0.10, wspace=0.25)
    title(fig, f"Revenue reaches ₹{base['revenue'][-1] / CR:,.0f} crore in {years[-1]}; "
               f"EBITDA turns positive in {base['first_positive_ebitda']}",
          "Base case, ₹ crore (model output)")
    rev = [x / CR for x in base["revenue"]]
    axes[0].bar(years, rev, width=0.5, color=BLUE)
    for x, v in zip(years, rev):
        axes[0].text(x, v + 4, f"{v:,.0f}" if v >= 10 else f"{v:.1f}", ha="center", fontsize=9, color=INK)
    axes[0].set_title("Revenue", fontsize=10, color=INK, loc="left")
    axes[0].set_ylim(0, 280)
    eb = [x / CR for x in base["ebitda"]]
    axes[1].bar(years, eb, width=0.5, color=[RED if v < 0 else BLUE for v in eb])
    for x, v in zip(years, eb):
        axes[1].text(x, v + (3 if v >= 0 else -9), fmt_signed(v), ha="center", fontsize=9, color=INK)
    axes[1].axhline(0, color=AXIS, linewidth=1)
    axes[1].set_title("EBITDA (red = loss, blue = profit)", fontsize=10, color=INK, loc="left")
    axes[1].set_ylim(-55, 100)
    for a in axes:
        style(a, "y")
    save(fig, "11_revenue_and_ebitda.png")

    # 12 Cumulative cash -----------------------------------------------------------
    pre = -cfg["plan"]["prelaunch_cr"]
    xs = ["FY27\n(pre-launch)"] + years
    fig, ax = plt.subplots(figsize=(9, 4.8))
    fig.subplots_adjust(left=0.1, right=0.82, top=0.80, bottom=0.14)
    cc = [x / CR for x in base["cumulative_cash"]]
    low = min(range(len(cc)), key=lambda i: cc[i])
    repaid = next((years[i] for i in range(low, len(cc)) if cc[i] >= 0), None)
    title(fig, f"Base-case funding peaks at ₹{-cc[low]:.0f} crore in {years[low]}"
               + (f" and is repaid in {repaid}" if repaid else " and is not repaid within the plan"),
          "Cumulative cash including pre-launch spend, ₹ crore (model output)")
    ax.axhline(0, color=AXIS, linewidth=1)
    for name, col in [("base", BLUE), ("conservative", ORANGE), ("aggressive", AQUA)]:
        v = [pre] + [x / CR for x in sc[name]["cumulative_cash"]]
        ax.plot(xs, v, color=col, linewidth=2, marker="o", markersize=5, markeredgecolor="white",
                markeredgewidth=1.5)
        ax.text(5.15, v[-1], f"{name.capitalize()}  {fmt_signed(v[-1])}", va="center", fontsize=9.5, color=INK)
    b = [pre] + [x / CR for x in base["cumulative_cash"]]
    trough = min(range(len(b)), key=lambda i: b[i])
    ax.plot(trough, b[trough], "o", markersize=10, color=BLUE, markeredgecolor="white", markeredgewidth=2, zorder=5)
    ax.annotate(f"Base-case peak funding ₹{-b[trough]:.0f} cr", (trough, b[trough]), (trough - 0.25, -150),
                ha="right", fontsize=9.5, color=INK, fontweight="bold",
                arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    ax.set_ylim(-165, 190)
    style(ax, "y")
    save(fig, "12_cumulative_cash.png")

    # 13 Operating cost mix ------------------------------------------------------
    parts = [("sales_marketing", "Sales and marketing", BLUE), ("implementation", "Implementation", ORANGE),
             ("product_engineering", "Product and engineering", AQUA), ("ga_partner", "G&A and partner programme", YELLOW)]
    fig, ax = plt.subplots(figsize=(9, 4.8))
    fig.subplots_adjust(left=0.08, right=0.74, top=0.80, bottom=0.10)
    opex_x = base["opex"][-1] / base["opex"][0]
    rev_x = base["revenue"][-1] / base["revenue"][0]
    title(fig, f"Operating costs grow {opex_x:.1f}× from {years[0]} to {years[-1]} while revenue grows {rev_x:.0f}×",
          "Base-case operating costs by line, ₹ crore (model output; fixed costs halved in the revised plan)")
    for i in range(len(years)):
        bottom = 0
        for key, name, col in parts:
            v = base[key][i] / CR
            ax.bar(i, v, bottom=bottom, width=0.5, color=col, edgecolor="white", linewidth=2)
            bottom += v
        ax.text(i, bottom + 1.5, f"{bottom:.0f}", ha="center", fontsize=9.5, color=INK, fontweight="bold")
    bottom = 0
    for key, name, col in parts:
        v = base[key][-1] / CR
        ax.text(4.35, bottom + v / 2, f"{name}  {v:.1f}", va="center", fontsize=9, color=INK)
        bottom += v
    ax.set_xticks(range(len(years)), years, color=INK)
    ax.set_ylim(0, 88)
    style(ax, "y")
    save(fig, "13_operating_cost_mix.png")

    # 14 Tornado -----------------------------------------------------------------
    rows = sorted(sens["rows"], key=lambda r: abs(r["final_ebitda_high_cr"] - r["final_ebitda_low_cr"]))
    b0 = sens["base_final_ebitda_cr"]
    fig, ax = plt.subplots(figsize=(9, 4.4))
    fig.subplots_adjust(left=0.27, right=0.95, top=0.78, bottom=0.14)
    short = {"New customers a year": "volume", "Price per unit": "price", "Annual churn": "churn",
             "Fixed costs (product, G&A)": "fixed costs", "Acquisition cost": "acquisition cost"}
    top, nxt, least = short[rows[-1]["driver"]], short[rows[-2]["driver"]], short[rows[0]["driver"]]
    title(fig, f"{top.capitalize()} and {nxt} move {years[-1]} EBITDA most; {least} matters least",
          f"FY32 EBITDA, ₹ crore, when one driver changes (base ₹{b0:.0f} crore; model output)")
    ranges = {"New customers a year": "±30%", "Price per unit": "±15%", "Annual churn": "±4 points",
              "Fixed costs (product, G&A)": "±20%", "Acquisition cost": "±25%"}
    for i, r in enumerate(rows):
        lo, hi = r["final_ebitda_low_cr"], r["final_ebitda_high_cr"]
        ax.barh(i, lo - b0, left=b0, height=0.45, color=RED)
        ax.barh(i, hi - b0, left=b0, height=0.45, color=BLUE)
        ax.text(lo - 1.5, i, f"{lo:.0f}", va="center", ha="right", fontsize=9, color=INK)
        ax.text(hi + 1.5, i, f"{hi:.0f}", va="center", ha="left", fontsize=9, color=INK)
    ax.axvline(b0, color=INK2, linewidth=1)
    ax.set_yticks(range(len(rows)), [f"{r['driver'].replace('customers', 'hospitals').replace('unit', 'bed')} "
                                     f"({ranges[r['driver']]})" for r in rows], color=INK, fontsize=9)
    ax.text(b0, len(rows) - 0.35, f"Base {b0:.0f}", ha="center", fontsize=9, color=INK2)
    ax.legend(handles=[Patch(color=RED, label="Worse case"), Patch(color=BLUE, label="Better case")],
              loc="lower right", frameon=False, fontsize=8.5)
    ax.set_xlim(25, 140)
    style(ax, "x")
    ax.spines["left"].set_visible(False)
    save(fig, "14_sensitivity_tornado.png")

    # 09 Implementation capacity -------------------------------------------------
    per = cfg["plan"].get("golives_per_implementer", 25)  # backup doc, section 9
    need = [round(n / per) for n in base["new"]]
    fig, ax = plt.subplots(figsize=(9, 4.0))
    fig.subplots_adjust(left=0.08, right=0.97, top=0.76, bottom=0.12)
    title(fig, f"About {round(max(need), -1):.0f} certified implementers are needed at full pace",
          f"Implementers needed = new hospitals a year ÷ {per} go-lives per implementer (model output)")
    ax.bar(years, need, width=0.5, color=BLUE)
    for x, v, n in zip(years, need, base["new"]):
        ax.text(x, v + 2, f"{v}", ha="center", fontsize=10, color=INK, fontweight="bold")
        ax.text(x, -14, f"{n:,} new", ha="center", fontsize=8.5, color=INK2)
    ax.set_ylim(-20, 125)
    ax.set_yticks([0, 25, 50, 75, 100])
    style(ax, "y")
    save(fig, "09_implementation_capacity.png")


if __name__ == "__main__":
    main()

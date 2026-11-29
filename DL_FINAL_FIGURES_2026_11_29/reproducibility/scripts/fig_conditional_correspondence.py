#!/usr/bin/env python3
"""
CH2_conditional_correspondence -- Figure 2 of DL_FIGURE_REQUESTS_BORG_2026_11_29.md.

"Conditional retron RNA likelihood recovers genomic associations, with limits to
 within-family discrimination and unseen-family transfer."

READ-ONLY on every upstream artefact. No model is loaded, no inference is run,
nothing is refitted. Every plotted value is read at full precision from
    openCRISPR_for_retrons/SCIENTIFIC_REPORTING/figure_data_verified.json
which is the authoritative artefact for these statistics.

DIRECTION NAMES. The producer code and the stage-4 figure disagree about which
direction is the "row" and which the "column"; the stored JSON says so in its own
direction_definitions field. This plate therefore NEVER uses "row" or "column" as
a direction name. It uses only:
    RT-choice   = fix the ncRNA, choose the RT   (JSON: fix_ncRNA_choose_RT)
    RNA-choice  = fix the RT, choose the ncRNA   (JSON: fix_RT_choose_ncRNA)

TWO POPULATIONS, NEVER DIFFERENCED. Panel A is the in-domain 400-locus panel;
panel B is four separate per-family evaluation matrices (114^2, 82^2, 78^2, 73^2).
The shared 0.5 chance line is a reference, not a bridge. No gap, ratio or
difference between the panels is drawn here or may be quoted from here.

PANEL B CONTROL NAMING. The arm stored as `rand` is the GROUP-MATCHED control: it
removes the same number of genomic training GROUPS (63, 95, 48, 64) but not the
same number of training ROWS (TypeIB1: 454 held-out-family against 285
group-matched), and it leaves the evaluation family represented in training. The
row-matched control is a DIFFERENT arm, exists for TypeIB1 only, and is drawn as a
separately identified point -- never as another group-matched result.

ERROR BARS. On the held-out-family and group-matched arms these are the spread of
three model initialisations over ONE removal draw. They are not independent
sampling uncertainty. The row-matched arm is the only one with three independent
removal draws, and its spread is visibly larger.

Writes ONLY:
    figures/CH2_conditional_correspondence.pdf
    figures/CH2_conditional_correspondence.png
    scientific_review/receipts/CH2_conditional_correspondence_values.tsv
"""
import csv
import hashlib
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

NOV = "/home/borg/retron-rt-ncrna-compatibility-NOVEMBER"
SRC = "/home/borg/openCRISPR_for_retrons/SCIENTIFIC_REPORTING/figure_data_verified.json"
FIGS = f"{NOV}/THESIS_DL_CHAPTER_DRAFT/figures"
RCPT = f"{NOV}/THESIS_DL_CHAPTER_DRAFT/scientific_review/receipts"
NAME = "CH2_conditional_correspondence"

SURFACE, INK, INK2, MUTED = "#fcfcfb", "#0b0b0b", "#52514e", "#898781"
GRIDLINE = "#e1e0d9"
RT_C, RNA_C = "#1c5cab", "#c2680a"      # RT-choice / RNA-choice
HELD, CTRL, ROWM = "#1c5cab", "#898781", "#0f7a73"
RED = "#b3261e"
plt.rcParams.update({
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE,
    "savefig.facecolor": SURFACE, "font.family": "sans-serif", "font.size": 8.5,
    "text.color": INK, "axes.labelcolor": INK2, "xtick.color": MUTED,
    "ytick.color": MUTED, "axes.edgecolor": GRIDLINE, "pdf.fonttype": 42,
})

D = json.load(open(SRC))
IN, LOCO, DES = D["in_domain_2afc"], D["loco"], D["loco_design"]
assert IN["n_rows"] == 400 and IN["byte_identical_ncRNA_cells_excluded"] is True
N_SAME = IN["same_family"]["fix_ncRNA_choose_RT"]["n_cells"]
N_DIFF = IN["different_family"]["fix_ncRNA_choose_RT"]["n_cells"]
assert (N_SAME, N_DIFF) == (20336, 139172), (N_SAME, N_DIFF)

rows = []
fig = plt.figure(figsize=(12.9, 6.1))
gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.32], wspace=0.26)

# ---------------- panel A -------------------------------------------------------------
axa = fig.add_subplot(gs[0])
GROUPS = [("different_family", f"different retron family\n{N_DIFF:,} ordered comparisons"),
          ("same_family", f"same retron family\n{N_SAME:,} ordered comparisons")]
DIRS = [("fix_ncRNA_choose_RT", "RT-choice\nfix the ncRNA,\nchoose the RT", RT_C),
        ("fix_RT_choose_ncRNA", "RNA-choice\nfix the RT,\nchoose the ncRNA", RNA_C)]
ys, ylab = [], []
for gi, (gk, glab) in enumerate(GROUPS):
    for di, (dk, dlab, col) in enumerate(DIRS):
        y = gi * 2.6 + di
        j = IN[gk][dk]
        m, sd, per = j["mean"], j["sd_across_seeds"], j["per_seed"]
        assert len(per) == 5
        axa.plot([m - sd, m + sd], [y, y], color=col, lw=2.6, solid_capstyle="round",
                 zorder=3, alpha=.45)
        axa.scatter(per, [y] * len(per), s=16, color=col, zorder=4, linewidths=0, alpha=.75)
        axa.scatter([m], [y], s=86, color=col, zorder=5, linewidths=1.4,
                    edgecolors=SURFACE)
        axa.text(m, y + .40, f"{m:.4f} ± {sd:.4f}", ha="center", va="bottom",
                 fontsize=7.6, color=col, fontweight="bold")
        ys.append(y); ylab.append(dlab)
        rows.append(["a", "in_domain_400_loci", gk, dk, "", repr(m), repr(sd),
                     5, "initialisation spread, five model seeds", j["n_cells"],
                     ";".join(repr(x) for x in per)])
    axa.text(0.513, gi * 2.6 - 0.78, glab, ha="left", va="center", fontsize=8.2,
             color=INK, fontweight="bold", linespacing=1.35)
axa.axvline(0.5, color=INK, lw=1.3, zorder=2)
axa.text(0.504, -1.68, "chance 0.5", ha="left", va="top", fontsize=7.4, color=INK)
axa.set_yticks(ys); axa.set_yticklabels(ylab, fontsize=7.0, linespacing=1.3)
axa.set_xlim(0.44, 1.045); axa.set_ylim(-1.75, 4.6)
axa.invert_yaxis()
axa.set_xlabel("2AFC accuracy", fontsize=8.6, color=INK2)
axa.xaxis.grid(True, color=GRIDLINE, lw=.7); axa.set_axisbelow(True)
axa.tick_params(length=0)
for s in ("top", "right", "left"):
    axa.spines[s].set_visible(False)
axa.set_title("(a)  in-domain panel — 400 held-out loci\nwith reused alternatives",
              fontsize=9.0, color=INK, loc="left", fontweight="bold", pad=10)

# ---------------- panel B -------------------------------------------------------------
axb = fig.add_subplot(gs[1])
FAMS = [r["family"] for r in LOCO]
xt, xl = [], []
for fi, rec in enumerate(LOCO):
    fam = rec["family"]
    base = fi * 3.3
    for ai, (akey, acol, alab) in enumerate(
            [("loco", HELD, "held-out family"), ("rand", CTRL, "group-matched control")]):
        a = rec[akey]
        m, sd, per = (a["row_2afc_fix_ncRNA_choose_RT"], a["row_2afc_sd"],
                      a["per_seed_row_2afc"])
        x = base + ai
        axb.plot([x, x], [m - sd, m + sd], color=acol, lw=2.6, alpha=.45,
                 solid_capstyle="round", zorder=3)
        axb.scatter([x] * len(per), per, s=15, color=acol, zorder=4, linewidths=0, alpha=.75)
        axb.scatter([x], [m], s=86, color=acol, zorder=5, linewidths=1.4,
                    edgecolors=SURFACE)
        axb.text(x, m + sd + .017, f"{m:.4f}", ha="center", va="bottom", fontsize=7.2,
                 color=acol, fontweight="bold")
        d = DES[fam][akey]
        rows.append(["b", f"heldout_family:{fam}", akey, "fix_ncRNA_choose_RT",
                     f"n_test_rows={rec['n_test_rows']};rows_removed={d['rows_removed']};"
                     f"groups_removed={d['groups_removed']};"
                     f"family_rows_left_in_train={d['family_rows_left_in_train']}",
                     repr(m), repr(sd), a["n_seeds"],
                     "initialisation spread, one removal draw",
                     rec["n_test_rows"] ** 2, ";".join(repr(x) for x in per)])
    if "rowmatch" in rec:                      # TypeIB1 only
        a = rec["rowmatch"]
        m, sd, per = (a["row_2afc_fix_ncRNA_choose_RT"], a["row_2afc_sd"],
                      a["per_seed_row_2afc"])
        x = base + 2
        axb.plot([x, x], [m - sd, m + sd], color=ROWM, lw=2.6, alpha=.45,
                 solid_capstyle="round", zorder=3)
        axb.scatter([x] * len(per), per, s=15, color=ROWM, zorder=4, linewidths=0, alpha=.75)
        axb.scatter([x], [m], s=104, color=ROWM, zorder=5, marker="D", linewidths=1.4,
                    edgecolors=SURFACE)
        axb.text(x, m + sd + .017, f"{m:.4f}", ha="center", va="bottom", fontsize=7.2,
                 color=ROWM, fontweight="bold")
        rows.append(["b", f"heldout_family:{fam}", "rowmatch", "fix_ncRNA_choose_RT",
                     "TypeIB1 only; three INDEPENDENT removal draws", repr(m), repr(sd),
                     a["n_seeds"], "spread across independent removal draws",
                     rec["n_test_rows"] ** 2, ";".join(repr(x) for x in per)])
    xt.append(base + 0.5)
    xl.append(f"{fam}\n{rec['n_test_rows']}² evaluations")
axb.axhline(0.5, color=INK, lw=1.3, zorder=2)
axb.text(-0.72, 0.5, "chance 0.5", ha="left", va="bottom", fontsize=7.4, color=INK)
axb.set_xticks(xt); axb.set_xticklabels(xl, fontsize=7.6, linespacing=1.4)
axb.set_ylim(0.44, 0.84); axb.set_xlim(-0.8, FAMS.__len__() * 3.3 - 0.9)
axb.set_ylabel("2AFC accuracy — RT-choice (fix the ncRNA, choose the RT)",
               fontsize=8.0, color=INK2)
axb.yaxis.grid(True, color=GRIDLINE, lw=.7); axb.set_axisbelow(True)
axb.tick_params(length=0)
for s in ("top", "right", "bottom"):
    axb.spines[s].set_visible(False)
axb.legend(handles=[
    Line2D([], [], marker="o", color=HELD, ls="", ms=7, label="held-out family (LOCO)"),
    Line2D([], [], marker="o", color=CTRL, ls="", ms=7,
           label="group-matched control (evaluation family represented in training)"),
    Line2D([], [], marker="D", color=ROWM, ls="", ms=6.6,
           label="row-matched control — TypeIB1 only, three independent draws")],
    loc="upper left", bbox_to_anchor=(0.0, -0.175), frameon=False, fontsize=7.4,
    handletextpad=.5, ncol=1, labelspacing=.5)
axb.set_title("(b)  held-out-family evaluation — four separate per-family populations\n"
              "LOCO in the producer artefacts: every training group of that family is withheld",
              fontsize=9.0, color=INK, loc="left", fontweight="bold", pad=10)

# ---------------- footnotes -----------------------------------------------------------
tib = DES["TypeIB1"]
fig.text(0.055, -0.135,
         "These are preferences for genomic partner assignments — not measured binding, "
         "biochemical activity, functional specificity or verified RNA design.\n"
         "Trained on the 12,720-record PILOT corpus, not the final reconciled resource. "
         "Error bars on the blue and grey arms are the spread of three model\n"
         "initialisations over ONE removal draw — not independent sampling uncertainty; "
         "the teal row-matched arm is the only one with independent draws.\n"
         f"In panel (a), 19.5% of test rows have a same-family neighbour at ≥0.9 containment "
         f"WITHIN the test set — evolutionary dependence, not train/test leakage;\n"
         f"the {N_SAME:,} and {N_DIFF:,} comparisons reuse the same 400 loci and are not independent. "
         f"Group matching in (b) equalises groups removed (63, 95, 48, 64)\n"
         f"but not rows removed (TypeIB1: {tib['loco']['rows_removed']} held-out against "
         f"{tib['rand']['rows_removed']} group-matched) and not phylogenetic independence; the "
         f"TypeXIII_Mx65 group-matched arm retained\n"
         f"{DES['TypeXIII_Mx65']['rand']['family_rows_left_in_train']} of 315 family training rows, "
         "and rand_TypeIV_s2 is an unexplained validation-loss outlier (1.015 against 1.159/1.190).\n"
         "DO NOT CROSS THE PANELS. (a) and (b) are DIFFERENT evaluation populations. The shared 0.5 line is a "
         "reference, not a bridge: no difference, gap or ratio between them.",
         fontsize=7.0, color=INK2, va="top", linespacing=1.62)

fig.suptitle("Conditional retron RNA likelihood recovers genomic associations, with limits to "
             "within-family discrimination and unseen-family transfer",
             fontsize=10.6, color=INK, x=0.055, ha="left", y=1.045, fontweight="bold")

os.makedirs(FIGS, exist_ok=True)
fig.savefig(f"{FIGS}/{NAME}.pdf", bbox_inches="tight")
fig.savefig(f"{FIGS}/{NAME}.png", dpi=300, bbox_inches="tight")
plt.close(fig)

with open(f"{RCPT}/{NAME}_values.tsv", "w", newline="") as fh:
    w = csv.writer(fh, delimiter="\t")
    w.writerow(["panel", "population", "arm", "direction", "design", "mean", "sd",
                "n_seeds", "what_the_sd_is", "n_comparisons", "per_seed"])
    w.writerows(rows)

for ext in ("pdf", "png"):
    p = f"{FIGS}/{NAME}.{ext}"
    print(f"  {p}  sha256={hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]}  "
          f"{os.path.getsize(p)} bytes")
print(f"  {len(rows)} plotted values -> {RCPT}/{NAME}_values.tsv")

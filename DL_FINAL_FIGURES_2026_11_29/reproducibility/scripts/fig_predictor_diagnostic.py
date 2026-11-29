#!/usr/bin/env python3
"""
CH2_predictor_diagnostic -- Figure 1 of DL_FIGURE_REQUESTS_BORG_2026_11_29.md.

"Generic interaction scores do not consistently recover retron genomic partners."

READ-ONLY on every upstream artefact. No model is loaded, no inference is run,
nothing is refitted. Every plotted value is read at full precision from
    analysis_pair_specificity_2026-11-09/derived/additive_decomposition.json
the authoritative artefact for the 6x6 matrices and their decomposition under
rule 13 section 2, and from
    THESIS_DL_CHAPTER_DRAFT/scientific_review/receipts/sr12_joint_relabelling_test.tsv
the authoritative artefact for the joint label-permutation test.

PANEL A -- the illustrative view, selected by a PRESPECIFIED rule.
    Candidates are the four views saved in CH2_native_6x6_gallery: A01L, A09,
    A12R, A15.  Rule: largest max(ss_pct_RT, ss_pct_ncRNA) on the view's NATIVE
    output scale; deterministic tie-break = ascending view_id.  Computed here,
    not hard-coded, and written to the receipt.
        A01L  83.2798   <-- selected
        A15   77.7117
        A12R  50.5398
        A09   26.5510
    The rule selects for MOLECULE-WIDE DOMINANCE, not for genomic recovery: the
    selected view's Recall@1 is exactly the additive baseline 1/6, and the
    candidate with the best recovery (A12, Recall@1 = 0.5000) is NOT selected.

CONVENTION, inherited from analysis_pair_specificity_2026-11-09/scripts/panel_io.py
and identical to every other CH2_ plate:
    order        Cxx1, Eas1, Ebu1, Kva1, Kva2, Tsp1 on BOTH axes
    orientation  M[i, j] with i = retron RT PROTEIN (row), j = retron ncRNA (column)
    cognate set  the six putative natural genomic associations are the DIAGONAL;
                 they are NOMINATED genomic associations, not measured actives
    untested set the thirty off-diagonal cells are EXPERIMENTALLY UNTESTED and are
                 NEVER treated as biological negatives
    direction    favor_sign = +1 when a LARGER native value is more favourable

PANEL B -- Recall@1 over the thirteen distinct ranking views.
    The thirteen rank_equiv_group representatives named in
    sr12_joint_relabelling_test.tsv record `primary_reading_per_view_13`.
    Direction plotted: fix the RT, rank the six ncRNAs (recall_at_1_rt_to_ncrna_full).
    This is the direction that reproduces the chapter's count of eight views at
    the baseline, three above and two below; it is named in full on the axis and
    never called "row".
    Reference line: the exact additive-only baseline 1/6 = 0.166667, which is a
    DERIVED CONSTANT, not an estimate -- for a balanced complete 6x6 with no pair
    term the cognate ranks are a permutation of 1..6.

Writes ONLY:
    figures/CH2_predictor_diagnostic.pdf
    figures/CH2_predictor_diagnostic.png
    scientific_review/receipts/CH2_predictor_diagnostic_values.tsv
    scientific_review/receipts/CH2_predictor_diagnostic_selection.tsv
"""
import csv
import hashlib
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle

NOV = "/home/borg/retron-rt-ncrna-compatibility-NOVEMBER"
SRC = f"{NOV}/analysis_pair_specificity_2026-11-09/derived/additive_decomposition.json"
SR12 = f"{NOV}/THESIS_DL_CHAPTER_DRAFT/scientific_review/receipts/sr12_joint_relabelling_test.tsv"
FIGS = f"{NOV}/THESIS_DL_CHAPTER_DRAFT/figures"
RCPT = f"{NOV}/THESIS_DL_CHAPTER_DRAFT/scientific_review/receipts"
NAME = "CH2_predictor_diagnostic"

BLUE_STEPS = ["#cde2fb", "#b7d3f6", "#9ec5f4", "#86b6ef", "#6da7ec", "#5598e7",
              "#3987e5", "#2a78d6", "#256abf", "#1c5cab", "#184f95", "#104281", "#0d366b"]
TEAL = "#0f7a73"
SURFACE, INK, INK2, MUTED = "#fcfcfb", "#0b0b0b", "#52514e", "#898781"
NEUTRAL, GRIDLINE = "#f0efec", "#e1e0d9"
RED = "#b3261e"
BLUE = LinearSegmentedColormap.from_list("seq_blue", BLUE_STEPS)
plt.rcParams.update({
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE,
    "savefig.facecolor": SURFACE, "font.family": "sans-serif", "font.size": 8.5,
    "text.color": INK, "axes.labelcolor": INK2, "xtick.color": MUTED,
    "ytick.color": MUTED, "axes.edgecolor": GRIDLINE, "pdf.fonttype": 42,
})
AXIS = ["Cxx1", "Eas1", "Ebu1", "Kva1", "Kva2", "Tsp1"]
CANDIDATES = ["A01L", "A09", "A12R", "A15"]
BASE = 1.0 / 6.0

V = json.load(open(SRC))["views"]

# ---------- panel A: apply the prespecified selection rule ----------------------------
sel_rows = []
for k in CANDIDATES:
    j = V[k]
    if not int(j["scale_is_native"]):
        raise SystemExit(f"candidate {k} is not on its native scale")
    sel_rows.append((max(j["ss_pct_RT"], j["ss_pct_ncRNA"]), k))
sel_rows.sort(key=lambda t: (-t[0], t[1]))
CHOSEN = sel_rows[0][1]
assert CHOSEN == "A01L", f"selection rule moved to {CHOSEN}; inspect before redrawing"
J = V[CHOSEN]
M = np.array(J["_M"], dtype=float)
r, c = np.array(J["_r"], dtype=float), np.array(J["_c"], dtype=float)
assert M.shape == (6, 6)

# ---------- panel B: the thirteen distinct ranking views ------------------------------
V13 = None
with open(SR12) as fh:
    for row in csv.reader(fh, delimiter="\t"):
        if (len(row) > 16 and row[0] == "joint_null_min_rank"
                and row[1] == "primary_reading_per_view_13"):
            V13 = row[3].split(",")
            JOINT_N = int(row[2])
            JOINT_RANK = int(row[12])
            JOINT_HITS = int(row[14])
            JOINT_P = float(row[15])
            JOINT_MINP = float(row[16])
            break
if V13 is None:
    raise SystemExit("could not read the 13-view record from sr12")
assert len(V13) == JOINT_N == 13
assert abs(JOINT_HITS / 720.0 - JOINT_P) < 1e-6, "96/720 does not reproduce the stored p"

b = [(k, V[k]["recall_at_1_rt_to_ncrna_full"], V[k]["method"], V[k]["arm"],
      V[k]["decomposed_scale"]) for k in V13]
n_eq = sum(1 for _, v, *_ in b if abs(v - BASE) < 1e-12)
n_ab = sum(1 for _, v, *_ in b if v > BASE + 1e-12)
n_be = sum(1 for _, v, *_ in b if v < BASE - 1e-12)
assert (n_eq, n_ab, n_be) == (8, 3, 2), f"counts moved to {(n_eq, n_ab, n_be)}"
b.sort(key=lambda t: (-t[1], t[0]))

# ---------- draw ----------------------------------------------------------------------
fig = plt.figure(figsize=(12.6, 6.4))
gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.18], wspace=0.30)

# --- panel A ---
gsa = gs[0].subgridspec(2, 2, width_ratios=[1, 0.16], height_ratios=[0.16, 1],
                        wspace=0.04, hspace=0.04)
axh = fig.add_subplot(gsa[1, 0])
axc = fig.add_subplot(gsa[0, 0], sharex=axh)   # ncRNA main effect (columns)
axr = fig.add_subplot(gsa[1, 1], sharey=axh)   # RT main effect (rows)

im = axh.imshow(M, cmap=BLUE, aspect="equal")
for i in range(6):
    for j in range(6):
        val = M[i, j]
        lo = (val - M.min()) / (M.max() - M.min()) < 0.55
        axh.text(j, i, f"{val:.2f}", ha="center", va="center", fontsize=7.0,
                 color=INK if lo else SURFACE, zorder=4)
for i in range(6):   # the six NOMINATED genomic associations
    axh.add_patch(Rectangle((i - .5, i - .5), 1, 1, fill=False, lw=2.0,
                            edgecolor=RED, zorder=5))
axh.set_xticks(range(6)); axh.set_xticklabels(AXIS, fontsize=8)
axh.set_yticks(range(6)); axh.set_yticklabels(AXIS, fontsize=8)
axh.set_xlabel("retron ncRNA", fontsize=8.6, color=INK2)
axh.set_ylabel("retron RT protein", fontsize=8.6, color=INK2)
axh.tick_params(length=0)
for s in axh.spines.values():
    s.set_visible(False)

axc.bar(range(6), c, color=TEAL, width=0.72, linewidth=0)
axc.axhline(0, color=GRIDLINE, lw=.8)
axc.set_ylabel("ncRNA\neffect", fontsize=6.6, color=MUTED, rotation=0,
               ha="right", va="center", labelpad=10)
axr.barh(range(6), r, color=MUTED, height=0.72, linewidth=0)
axr.axvline(0, color=GRIDLINE, lw=.8)
axr.set_xlabel("RT effect", fontsize=6.6, color=MUTED)
for ax in (axc, axr):
    ax.tick_params(labelsize=6, length=0)
    for s in ax.spines.values():
        s.set_visible(False)
axc.tick_params(labelbottom=False); axr.tick_params(labelleft=False)
assert [x.get_text() for x in axh.get_xticklabels()] == AXIS, "x tick labels lost"
assert [y.get_text() for y in axh.get_yticklabels()] == AXIS, "y tick labels lost"
# NO invert_yaxis here: imshow already uses origin='upper', and axr shares the y
# axis with the heatmap -- inverting it flips the matrix and moves the six
# nominated genomic associations onto the anti-diagonal.
assert axh.get_ylim()[0] > axh.get_ylim()[1], "heatmap y axis must stay descending"

axc.set_title(
    f"(a)  one illustrative view, prespecified\n"
    f"{J['method']} · {J['arm']}\n"
    f"native {J['decomposed_scale']} scale, larger = more favourable",
    fontsize=8.4, color=INK, loc="left", fontweight="bold", pad=10)

fig.text(0.055, 0.020,
         "Red outlines mark the six NOMINATED genomic associations. The thirty off-diagonal\n"
         "cells are EXPERIMENTALLY UNTESTED — activity unknown, never biological negatives.\n"
         f"Of the total sum of squares, the ncRNA main effect is {J['ss_pct_ncRNA']:.1f}%, the RT main\n"
         f"effect {J['ss_pct_RT']:.1f}%, and the pair-specific residual {J['ss_pct_pair_specific']:.1f}%. "
         "Marginal bars are those fitted\n"
         "main effects r[i] and c[j]; the column bars dominate, so\n"
         "most of this nominally pairwise score is a persistent per-ncRNA tendency. This view\n"
         "illustrates a diagnostic; it is not representative of every method. Its own Recall@1 is\n"
         f"exactly the additive baseline ({BASE:.4f}).",
         fontsize=6.9, color=INK2, va="top", linespacing=1.55)

# --- panel B ---
axb = fig.add_subplot(gs[1])
ys = np.arange(len(b))[::-1]
for y, (k, v, meth, arm, scale) in zip(ys, b):
    above = v > BASE + 1e-12
    below = v < BASE - 1e-12
    col = BLUE_STEPS[9] if above else (RED if below else MUTED)
    axb.plot([BASE, v], [y, y], color=GRIDLINE, lw=1.0, zorder=1,
             solid_capstyle="butt")
    axb.scatter([v], [y], s=58, color=col, zorder=3, linewidths=0)
    axb.text(v + .018, y, f"{v:.4f}", va="center", ha="left",
             fontsize=7.0, color=col, fontweight="bold" if above or below else "normal")
axb.axvline(BASE, color=INK, lw=1.4, zorder=2)
axb.text(BASE, len(b) - 0.25,
         f"additive-score reference\n1/6 = {BASE:.4f}  (exact, derived)",
         fontsize=7.2, color=INK, ha="center", va="bottom", linespacing=1.4)
axb.set_yticks(ys)
axb.set_yticklabels([f"{k}  ·  {m}" for k, _, m, _, _ in b], fontsize=7.4)
axb.set_xlim(-0.035, 0.62)
axb.set_ylim(-0.9, len(b) + 0.9)
axb.set_xlabel("Recall@1 — fix the RT protein, rank the six ncRNAs", fontsize=8.6,
               color=INK2)
axb.xaxis.grid(True, color=GRIDLINE, lw=.7)
axb.set_axisbelow(True)
axb.tick_params(length=0)
for s in ("top", "right", "left"):
    axb.spines[s].set_visible(False)
axb.set_title(
    "(b)  the thirteen distinct ranking views,\nagainst the exact additive baseline\n",
    fontsize=8.4, color=INK, loc="left", fontweight="bold", pad=10)
axb.text(0, -0.175,
         f"Eight of the thirteen views sit exactly on the baseline, {n_ab} above it and {n_be} below.\n"
         f"Selection-aware joint label-permutation test, one relabelling of the ncRNA axis applied\n"
         f"simultaneously to every view: the best observed rank is {JOINT_RANK} of 720, so "
         f"p = {JOINT_HITS}/720 = {JOINT_P:.4f}.\n"
         f"The smallest attainable value is 1/720 = {JOINT_MINP:.5f}, so this is unremarkable rather than\n"
         f"resolution-limited. ⚠ The rank {JOINT_RANK} is a rank, not a p-value.",
         transform=axb.transAxes, fontsize=6.9, color=INK2, va="top", linespacing=1.55)

fig.suptitle("Generic interaction scores do not consistently recover retron genomic partners",
             fontsize=10.6, color=INK, x=0.055, ha="left", y=1.055, fontweight="bold")

os.makedirs(FIGS, exist_ok=True)
fig.savefig(f"{FIGS}/{NAME}.pdf", bbox_inches="tight")
fig.savefig(f"{FIGS}/{NAME}.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# ---------- receipts ------------------------------------------------------------------
with open(f"{RCPT}/{NAME}_selection.tsv", "w", newline="") as fh:
    w = csv.writer(fh, delimiter="\t")
    w.writerow(["rank", "view_id", "method", "arm", "decomposed_scale", "scale_is_native",
                "ss_pct_RT", "ss_pct_ncRNA", "max_main_effect_ss_pct",
                "ss_pct_pair_specific", "recall_at_1_rt_to_ncrna_full", "selected"])
    for n, (mx, k) in enumerate(sel_rows, 1):
        j = V[k]
        w.writerow([n, k, j["method"], j["arm"], j["decomposed_scale"], j["scale_is_native"],
                    repr(j["ss_pct_RT"]), repr(j["ss_pct_ncRNA"]), repr(mx),
                    repr(j["ss_pct_pair_specific"]),
                    repr(j["recall_at_1_rt_to_ncrna_full"]),
                    "YES" if k == CHOSEN else ""])

with open(f"{RCPT}/{NAME}_values.tsv", "w", newline="") as fh:
    w = csv.writer(fh, delimiter="\t")
    w.writerow(["panel", "record", "view_id", "matrix_id", "method", "arm",
                "decomposed_scale", "rt", "ncrna", "is_nominated_genomic_pair",
                "native_value", "rt_main_effect", "ncrna_main_effect",
                "pair_residual", "recall_at_1_rt_to_ncrna_full", "source_path",
                "source_sha256"])
    for i, rt in enumerate(AXIS):
        for j2, rn in enumerate(AXIS):
            w.writerow(["a", "cell", CHOSEN, J["matrix_id"], J["method"], J["arm"],
                        J["decomposed_scale"], rt, rn, int(i == j2),
                        repr(M[i, j2]), repr(r[i]), repr(c[j2]),
                        repr(J["_e"][i][j2]), "", J["source_path"], J["source_sha256"]])
    for k, v, meth, arm, scale in b:
        jj = V[k]
        w.writerow(["b", "view_recall", k, jj["matrix_id"], meth, arm, scale,
                    "", "", "", "", "", "", "", repr(v), jj["source_path"],
                    jj["source_sha256"]])
    w.writerow(["b", "reference_additive_baseline", "", "", "", "", "", "", "", "",
                repr(BASE), "", "", "", repr(BASE), "derived constant 1/n, n=6", ""])
    w.writerow(["b", "joint_relabelling_test", ",".join(V13), "", "", "", "", "", "", "",
                "", "", "", "", f"best_rank={JOINT_RANK}/720;hits={JOINT_HITS};"
                f"p={JOINT_P!r};min_p={JOINT_MINP!r}", SR12, ""])

for ext in ("pdf", "png"):
    p = f"{FIGS}/{NAME}.{ext}"
    print(f"  {p}  sha256={hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]}  "
          f"{os.path.getsize(p)} bytes")
print(f"  selected view {CHOSEN} by max main-effect SS = {sel_rows[0][0]:.4f}%")
print(f"  panel b counts: {n_eq} at 1/6, {n_ab} above, {n_be} below")
print(f"  receipts -> {RCPT}/{NAME}_values.tsv  and  _selection.tsv")

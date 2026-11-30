"""Congruence figure, version 2, and its rank-scale supplement.

Follows sections 5 and 7 of writing_notes/task_c_v2/review/
TASK_C_V2_FIG2_CONGRUENCE_REVIEW.md; started from the reviewer's sketch.
Reads stored values of P08 and P09 only, both pinned by sha256.
No new statistic, resampling or filtering: the only row selection is the
producer's own (eligibility, and frac_in_operon >= 0.80 from p09).

usage: python3 fig2_congruence_comparator_v2.py
"""
import datetime, hashlib, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from style_taskc import *          # noqa: F403  (house style)
import matplotlib.pyplot as plt
from matplotlib.transforms import blended_transform_factory as blend

REVIEW = Path("/home/borg/retron-rt-ncrna-compatibility-FINAL/REVIEW")
SOURCES = {
    "per_group": ("mi_pair_2026-11-19/tables/P08_triangulation.tsv",
                  "7226098db0acc4aa20c71ef7b149703e0502dd46548f993c5e41467f03ee7119"),
    "stratum_meta": ("mi_pair_2026-11-19/tables/P09_triangulation_meta.tsv",
                     "6121b7c2f7ecc766e0c077a977324524ca411266dc54ef8682497dc307ba31a1"),
}
for rel, want in SOURCES.values():
    got = hashlib.sha256((REVIEW / rel).read_bytes()).hexdigest()
    if got != want:
        sys.exit(f"FAIL: sha256 mismatch for {rel}: {got}")

PRETTY = {"TypeIC1_IC2": "Type I-C1/I-C2", "Ec107_like": "Ec107-like",
          "TypeIIIA3": "Type III-A3", "TypeIB2": "Type I-B2", "TypeIB1": "Type I-B1",
          "TypeXIIIB_Ne144": "Type XIII-B", "TypeIA_IIAI": "Type I-A/II-A1",
          "TypeIIIA2": "Type III-A2", "TypeIIIA1": "Type III-A1"}

rows = [r for r in tsv(REVIEW / SOURCES["per_group"][0])
        if r.get("r_RT_RNA") and not r["verdict"].startswith("UNMEASURABLE")]
meta = {r["stratum"]: r for r in tsv(REVIEW / SOURCES["stratum_meta"][0])}
assert len(rows) == 19


def build(stem, key, rank):
    """key: per-group column. rank=True draws the rank-scale supplement."""
    inop = sorted([r for r in rows if f(r["frac_in_operon"]) >= 0.80], key=lambda r: f(r[key]))
    out = sorted([r for r in rows if f(r["frac_in_operon"]) < 0.80], key=lambda r: f(r[key]))
    assert (len(inop), len(out)) == (15, 4)

    fig = plt.figure(figsize=(TEXT_W, 148 * MM))
    gs = fig.add_gridspec(2, 1, height_ratios=[23.5, 4.0], hspace=0.34,
                          left=0.385, right=0.795, top=0.915, bottom=0.075)
    ax = fig.add_subplot(gs[0])
    y, ypos, headers = 0.0, [], []
    headers.append((y, "In-operon neighbour (principal, 15 groups)")); y -= 1.0
    for r in inop:
        ypos.append((y, r, False)); y -= 1.0
    y -= 0.4
    headers.append((y, "Neighbour mostly outside (exploratory, 4 groups)")); y -= 1.0
    for r in out:
        ypos.append((y, r, True)); y -= 1.0

    for yy, r, expl in ypos:
        col = MUTED if expl else INK
        if not rank:
            ax.plot([f(r["delta_r_sub_lo"]), f(r["delta_r_sub_hi"])], [yy, yy],
                    color=col, lw=1.1, alpha=0.75, solid_capstyle="butt", zorder=2)
        ax.plot([f(r[key])], [yy], "o", ms=4.4, color=col, mec=SURFACE, mew=0.6, zorder=3)
        assert r["group"].startswith("grp_")
        ax.annotate(f"{PRETTY[r['family']]} · {r['group'][4:]}", (0, yy),
                    xycoords=("axes fraction", "data"), xytext=(-4, 0),
                    textcoords="offset points", ha="right", va="center",
                    fontsize=9.0, color=INK2)
        for x, txt in ((1.13, r["n_tips"]), (1.37, f"{100 * f(r['frac_in_operon']):.0f}")):
            ax.annotate(txt, (x, yy), xycoords=("axes fraction", "data"),
                        ha="right", va="center", fontsize=9.0, color=INK2)
    for yy, txt in headers:
        ax.annotate(txt, (0.015, yy), xycoords=blend(fig.transFigure, ax.transData),
                    ha="left", va="center", fontsize=9.0, fontweight="bold",
                    bbox=dict(facecolor=SURFACE, edgecolor="none", pad=1.0))
    for x, txt in ((1.13, "systems"), (1.37, "% in\noperon")):
        ax.annotate(txt, (x, 0.55), xycoords=("axes fraction", "data"), ha="right",
                    va="center", fontsize=9.0, color=MUTED, linespacing=1.0)
    ax.axvline(0, color=INK, lw=0.9, zorder=1)
    ax.set_xlim((-0.35, 0.50) if rank else (-0.80, 0.35))
    ax.set_ylim(y + 0.4, 1.3)
    ax.set_yticks([]); ax.spines["left"].set_visible(False); grid_x(ax)
    ax.set_xlabel(r"$\Delta\rho$ (rank correlation)" if rank
                  else r"$\Delta r$  (bars: 70 % subsample range)")
    for x, ha, txt in ((-0.02, "right", r"$\leftarrow$ neighbour agrees more"),
                       (0.02, "left", r"RT agrees more $\rightarrow$")):
        ax.annotate(txt, (0, 1.3), xytext=(x * 150, 3), textcoords="offset points",
                    ha=ha, va="bottom", fontsize=9.0, color=INK2)
    fig.text(0.015, 0.972, "A   Each comparator group", fontsize=9.5)

    bx = fig.add_subplot(gs[1])
    stem_est = "delta_rho" if rank else "delta_r"
    panel = [("Predicted in-operon", "in_operon", "15 groups, 9 families"),
             ("One group per family", "ALL_eligible_one_per_family", "9 of 19 groups")]
    for i, (lab, k, sub) in enumerate(panel):
        r, yy = meta[k], len(panel) - 1 - i
        est = f(r[f"mean_{stem_est}_nweighted"])
        lo, hi = f(r[f"{stem_est}_boot_lo"]), f(r[f"{stem_est}_boot_hi"])
        bx.plot([lo, hi], [yy, yy], color=INK, lw=1.6, zorder=2)
        bx.plot([est], [yy], "D", ms=5.5, color=INK, mec=SURFACE, mew=0.6, zorder=3)
        bx.annotate(f"{lab}\n{sub}", (0, yy), xycoords=("axes fraction", "data"),
                    xytext=(-4, 0), textcoords="offset points", ha="right",
                    va="center", fontsize=9.0, color=INK2, linespacing=1.1)
        txt = f"{est:+.3f}".replace("-", "−")
        if not rank:   # P09 stores sign counts for delta r only
            txt += f"\n{r['n_delta_negative']}/{r['n_groups']} < 0"
        bx.annotate(txt, (1, yy), xycoords=("axes fraction", "data"), xytext=(8, 0),
                    textcoords="offset points", ha="left", va="center",
                    fontsize=9.0, color=INK2, linespacing=1.1)
    bx.axvline(0, color=INK, lw=0.9, zorder=1)
    bx.set_xlim(-0.20, 0.05); bx.set_ylim(-0.6, 1.6)
    bx.set_yticks([]); bx.spines["left"].set_visible(False); grid_x(bx)
    bx.set_xlabel((r"mean $\Delta\rho$" if rank else r"mean $\Delta r$")
                  + " (95 % bootstrap over groups)")
    fig.text(0.015, 0.215, "B   Pooled estimate", fontsize=9.5)

    outdir = Path(__file__).resolve().parent.parent / "drafts"
    fig.savefig(outdir / f"{stem}.pdf", metadata={"CreationDate": None})
    fig.savefig(outdir / f"{stem}.png", dpi=300)
    plt.close(fig)

    me = Path(__file__).resolve()
    rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=outdir,
                         capture_output=True, text=True).stdout.strip()
    side = [("figure", stem), ("width_mm", f"{TEXT_W_MM:.2f}"), ("height_mm", "148.00"),
            ("built_utc", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")),
            ("built_on_commit", rev),
            ("plotting_script", f"figures_task_c/src/{me.name}"),
            ("plotting_script_sha256", hashlib.sha256(me.read_bytes()).hexdigest()),
            ("new_computation", "NONE - stored values of the two tables only")]
    side += [(f"source::{k}", f"REVIEW/{rel} sha256={h}") for k, (rel, h) in SOURCES.items()]
    side += [(f"row::{r['group']}", f"{PRETTY[r['family']]}; "
              + ("in-operon" if f(r["frac_in_operon"]) >= 0.80 else "mostly outside"))
             for r in inop + out]
    (outdir / f"{stem}.sources.tsv").write_text(
        "field\tvalue\n" + "".join(f"{a}\t{b}\n" for a, b in side))
    print("wrote", stem)


build("fig2_congruence_comparator_v2", "delta_r", False)
build("figS_congruence_rank_v2", "delta_rho", True)

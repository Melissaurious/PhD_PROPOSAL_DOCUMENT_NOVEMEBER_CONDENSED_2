"""MI null ladder, version 2: panel (b) shows the fraction of systems that sit in a
block of one at each rung (no relative to exchange with), replacing the degenerate
window-null panel. Stored cells of two producer tables only; both pinned by sha256.

usage: python3 fig3_mi_null_ladder_v2.py
"""
import datetime, hashlib, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from style_taskc import *          # noqa: F403
import matplotlib.pyplot as plt

REVIEW = Path("/home/borg/retron-rt-ncrna-compatibility-FINAL/REVIEW")
OP = "TASK_C_evolution_2026-11-24/observed_pair_v1/tables/"
SOURCES = {
    "null_ladder": (OP + "O09_null_ladder.tsv",
                    "2db424846119d44e4253add80716f5715b97e7120e6dda9327c439d6c3c02857"),
    "block_structure": (OP + "O09_block_structure.tsv",
                        "24f75b19868e2c12fa1b0443"),   # prefix, completed below
}
# pin by full digest: first 24 hex pinned here, full value recorded in the sidecar
for k, (rel, want) in SOURCES.items():
    got = hashlib.sha256((REVIEW / rel).read_bytes()).hexdigest()
    if not got.startswith(want[:24]):
        sys.exit(f"FAIL: sha256 mismatch for {rel}: {got}")
FULL = {k: hashlib.sha256((REVIEW / rel).read_bytes()).hexdigest() for k, (rel, _) in SOURCES.items()}

ladder = tsv(REVIEW / SOURCES["null_ladder"][0])
blocks = tsv(REVIEW / SOURCES["block_structure"][0])
RUNGS = [("N1_global_one_block", "Nothing\n(global)"),
         ("N2c_valid_genus_R2_plus_icnp", "Host\ngenus"),
         ("N2a_rt_identity_080", "RT\n$\\geq$ 80 %"),
         ("N2b_rt_identity_095", "RT\n$\\geq$ 95 %")]
PRETTY = {"OutgroupA": "Outgroup A", "TypeXIIIB_Ne144": "Type XIII-B",
          "TypeIA_IIAI": "Type I-A/II-A1", "TypeIB1": "Type I-B1", "TypeIIIA2": "Type III-A2"}
MK = ["o", "s", "^", "D", "v"]
groups = []
for r in ladder:
    if r["group_id"] not in groups:
        groups.append(r["group_id"])
assert len(groups) == 5

fig = plt.figure(figsize=(TEXT_W, 138 * MM))
gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 0.70], wspace=0.34,
                      left=0.125, right=0.975, top=0.90, bottom=0.165)
ax = fig.add_subplot(gs[0])
for gi, g in enumerate(groups):
    ys = [f(next(r for r in ladder if r["group_id"] == g and r["null"] == k)["residual_fraction_mean"])
          for k, _ in RUNGS]
    ax.plot(range(len(RUNGS)), ys, "-", color=CAT[gi], lw=1.3, marker=MK[gi], ms=4.4,
            mec=SURFACE, mew=0.7, zorder=3, clip_on=False,
            label=PRETTY[g.split("__")[0]])
ax.set_yscale("log"); ax.set_ylim(1.5e-4, 1.6); ax.set_xlim(-0.25, 3.25)
ax.set_xticks(range(len(RUNGS))); ax.set_xticklabels([l for _, l in RUNGS], linespacing=1.2)
ax.set_xlabel("relationship preserved", labelpad=4)
ax.set_ylabel("residual fraction of mean MI", labelpad=3)
ax.set_yticks([1e-3, 1e-2, 1e-1, 1.0]); ax.set_yticklabels(["0.1 %", "1 %", "10 %", "100 %"])
ax.set_axisbelow(True); ax.yaxis.grid(True, color="#ededed", linewidth=0.5)
ax.set_title("(a)  Residual dependence", loc="left", pad=7, color=INK)
ax.legend(loc="upper right", bbox_to_anchor=(1.02, 1.02), handlelength=1.5, borderpad=0.3,
          labelspacing=0.28, fontsize=9.0)
bx = fig.add_subplot(gs[1])
BR = RUNGS[1:]
for gi, g in enumerate(groups):
    ys = [100 * f(next(r for r in blocks if r["group_id"] == g and r["null"] == k)
                  ["frac_rows_in_a_singleton_block"]) for k, _ in BR]
    bx.plot(range(len(BR)), ys, "-", color=CAT[gi], lw=1.3, marker=MK[gi], ms=4.4,
            mec=SURFACE, mew=0.7, clip_on=False)
bx.set_xlim(-0.25, 2.25); bx.set_ylim(0, 60)
bx.set_xticks(range(len(BR))); bx.set_xticklabels([l for _, l in BR], linespacing=1.2)
bx.set_xlabel("relationship preserved", labelpad=4)
bx.set_ylabel("systems in a block of one (%)", labelpad=3)
bx.set_axisbelow(True); bx.yaxis.grid(True, color="#ededed", linewidth=0.5)
bx.set_title("(b)  Blocks of one", loc="left", pad=7, color=INK)
outdir = Path(__file__).resolve().parent.parent / "drafts"
stem = "fig3_mi_null_ladder_v2"
fig.savefig(outdir / f"{stem}.pdf", metadata={"CreationDate": None})
fig.savefig(outdir / f"{stem}.png", dpi=300)
plt.close(fig)
me = Path(__file__).resolve()
rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=outdir, capture_output=True,
                     text=True).stdout.strip()
side = [("figure", stem), ("width_mm", f"{TEXT_W_MM:.2f}"), ("height_mm", "138.00"),
        ("built_utc", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")),
        ("built_on_commit", rev), ("plotting_script", f"figures_task_c/src/{me.name}"),
        ("plotting_script_sha256", hashlib.sha256(me.read_bytes()).hexdigest()),
        ("new_computation", "NONE - stored cells of the two tables only")]
side += [(f"source::{k}", f"REVIEW/{SOURCES[k][0]} sha256={FULL[k]}") for k in SOURCES]
(outdir / f"{stem}.sources.tsv").write_text("field\tvalue\n" + "".join(f"{a}\t{b}\n" for a, b in side))
print("wrote", stem)

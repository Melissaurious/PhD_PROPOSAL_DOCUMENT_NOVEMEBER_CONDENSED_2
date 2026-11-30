"""Read-only checks on P08 for the Figure 2 review. No producer code is run.

usage: python3 -I check_p08.py P08_triangulation.tsv P06_comparator_members.tsv digitised.json
"""
import csv, sys, json, math
from itertools import combinations

p08, p06m, dig = sys.argv[1:4]
rows = [r for r in csv.DictReader(open(p08), delimiter="\t")]
f = lambda v: float(v) if v not in ("", None) else math.nan
tested = [r for r in rows if r.get("r_RT_RNA")]
elig = [r for r in tested if not r["verdict"].startswith("UNMEASURABLE")]
print(f"rows {len(rows)}  tested {len(tested)}  eligible {len(elig)}")

print("\n== frac_in_operon of eligible groups (gap check 0.60-0.83)")
for r in sorted(elig, key=lambda r: f(r["frac_in_operon"])):
    print(f"  {f(r['frac_in_operon']):.3f}  {r['family']:<18}{r['group']:<14}"
          f"n={r['n_tips']:>4}  scope={r['comparator_scope']}")

ino = sorted([r for r in elig if f(r["frac_in_operon"]) >= 0.80], key=lambda r: f(r["delta_r"]))
out = [r for r in elig if f(r["frac_in_operon"]) < 0.80]
cols = ("family group n_tips r_RT_RNA r_NB_RNA delta_r delta_r_sub_lo delta_r_sub_hi "
        "delta_rho verdict mean_d_RT sd_d_RT mean_d_RNA sd_d_RNA mean_d_NB sd_d_NB "
        "rt_aln_cols nc_aln_cols nb_aln_cols r_RT_NB").split()
for name, rs in (("IN-OPERON (sorted by delta_r)", ino), ("OUTSIDE / MIXED", out)):
    print(f"\n== {name}: {len(rs)} groups, {len({r['family'] for r in rs})} families, "
          f"{sum(int(r['n_tips']) for r in rs)} tips")
    print("\t".join(cols))
    for r in rs:
        print("\t".join(str(r[c]) for c in cols))

print("\n== verdict vs subsample interval (in-operon + outside)")
bad = 0
for r in ino + out:
    lo, hi = f(r["delta_r_sub_lo"]), f(r["delta_r_sub_hi"])
    exp = ("RT_EXCEEDS_NEIGHBOUR" if lo > 0 else "NEIGHBOUR_EXCEEDS_RT" if hi < 0
           else "INDISTINGUISHABLE_FROM_CO_INHERITANCE")
    if r["verdict"] != exp:
        bad += 1; print("  MISMATCH", r["family"], r["group"], r["verdict"], lo, hi)
print(f"  mismatches: {bad}")

print("\n== digitised panel (b) vs P08 (in-operon, sorted)")
d = sorted(json.load(open(dig)), key=lambda g: g["delta_r"])
mx = 0
for g, r in zip(d, ino):
    e = max(abs(g["delta_r"] - f(r["delta_r"])), abs(g["lo"] - f(r["delta_r_sub_lo"])),
            abs(g["hi"] - f(r["delta_r_sub_hi"])))
    mx = max(mx, e)
print(f"  max abs difference: {mx:.4f}")

print("\n== robustness of the in-operon summary (descriptive, no resampling)")
ds = sorted(f(r["delta_r"]) for r in ino)
w = [int(r["n_tips"]) for r in ino]
med = ds[len(ds)//2]
print(f"  median delta_r {med:+.4f}; unweighted mean {sum(ds)/len(ds):+.4f}")
trim = [r for r in ino if r not in ino[:2]]
tw = sum(int(r["n_tips"]) for r in trim)
print(f"  weighted mean without two most negative groups: "
      f"{sum(f(r['delta_r'])*int(r['n_tips']) for r in trim)/tw:+.4f} "
      f"({sum(1 for r in trim if f(r['delta_r'])<0)}/{len(trim)} negative)")

print("\n== intervals widened by sqrt(f/(1-f)) for f=0.7 (finite-sampling illustration only)")
k = math.sqrt(0.7/0.3)
surv = 0
for r in ino:
    dr, lo, hi = f(r["delta_r"]), f(r["delta_r_sub_lo"]), f(r["delta_r_sub_hi"])
    lo2, hi2 = dr - (dr - lo)*k, dr + (hi - dr)*k
    s = hi2 < 0 or lo2 > 0
    surv += s and r["verdict"] == "NEIGHBOUR_EXCEEDS_RT"
    print(f"  {r['family']:<16}{r['group']:<14}{dr:+.3f} [{lo:+.3f},{hi:+.3f}] -> "
          f"[{lo2:+.3f},{hi2:+.3f}] {'excl0' if s else 'incl0'}  ({r['verdict'][:12]})")
print(f"  neighbour-supported groups still excluding 0: {surv}")

print("\n== candidate RT overlap between groups of the same family (P06 members; "
      "final tips not recorded)")
mem = {}
for r in csv.DictReader(open(p06m), delimiter="\t"):
    mem.setdefault((r["family"], r["group"]), set()).add(r["rt_hash"])
keys = {(r["family"], r["group"]) for r in ino}
byfam = {}
for fam, grp in keys:
    byfam.setdefault(fam, []).append(grp)
for fam, gs in sorted(byfam.items()):
    if len(gs) < 2: continue
    for a, b in combinations(sorted(gs), 2):
        A, B = mem.get((fam, a), set()), mem.get((fam, b), set())
        print(f"  {fam:<16}{a} vs {b}: {len(A & B)} shared of {len(A)} / {len(B)} candidates")

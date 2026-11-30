#!/usr/bin/env python3
"""Read-only check of the V2 chapter's headline numbers against producing tables.
No analysis: stored cells, differences, and weighted means of stored cells.
Writes tables/NUMBER_VERIFICATION.tsv; exits non-zero on any mismatch."""
import csv, hashlib, os, sys
R = "/home/borg/retron-rt-ncrna-compatibility-FINAL/REVIEW/"
OUT = os.path.join(os.path.dirname(__file__), "..", "tables", "NUMBER_VERIFICATION.tsv")
MI = R + "mi_pair_2026-11-19/tables/"
EV = R + "TASK_C_evolution_2026-11-24/"
G1 = R + "TASK_C_architecture_2026-11-24/g1g2_extension_v1/tables/"
V61 = R + "molecular_identity_2026-11-18/tables/V61_c06_same_genus_validated.tsv"

def rd(p):
    return list(csv.DictReader(open(p), delimiter="\t"))

rows = []
def chk(claim, value, expected, source, tol=5e-4):
    ok = abs(float(value) - float(expected)) <= tol
    rows.append([claim, f"{float(value):.6g}", expected, "OK" if ok else "MISMATCH",
                 source.replace(R, ""), hashlib.sha256(open(source, "rb").read()).hexdigest()[:16]])

v = [r for r in rd(V61) if r["family"] == "__POOLED__"][0]
chk("validated queries", v["n_queries_validated"], 1520, V61)
chk("as-shipped queries", v["n_queries_as_shipped"], 2973, V61)
for k, e in [("random", .4900), ("knn_congruence", .5538), ("knn_length", .5768),
             ("knn_kmer", .5661), ("knn_gc", .5242), ("centroid", .5315), ("taxonomy", .5098)]:
    chk(f"AUC validated {k}", v[f"auc_validated_{k}"], e, V61)

p = MI + "P10_ablation_grid.tsv"
g = [r for r in rd(p) if r["pool"] == "same_genus" and r["query_repr"] == "rt_full"
     and r["cand_repr"] == "rna_full" and not r["group"]]
n = sum(int(r["n_queries"]) for r in g)
auc = sum(int(r["n_queries"]) * float(r["auc"]) for r in g) / n
rnd = sum(int(r["n_queries"]) * float(r["auc_random_control"]) for r in g) / n
chk("274-design queries", n, 274, p)
chk("274-design families", len(g), 7, p)
chk("274-design AUC", auc, .6173, p)
chk("274-design random", rnd, .5238, p)
chk("274-design families with CI above 0.5", sum(float(r["ci_lo"]) > .5 for r in g), 2, p)

p = MI + "P09_triangulation_meta.tsv"
m = {r["stratum"]: r for r in rd(p)}
i = m["in_operon"]
for claim, col, e in [("groups", "n_groups", 15), ("families", "n_families", 9), ("representatives", "n_tips_total", 792),
        ("r RT-RNA", "mean_r_RT_RNA", .5965), ("r neighbour-RNA", "mean_r_NB_RNA", .7067),
        ("delta r", "mean_delta_r_nweighted", -.1102), ("delta r lo", "delta_r_boot_lo", -.1627),
        ("delta r hi", "delta_r_boot_hi", -.0659), ("negative estimates", "n_delta_negative", 14),
        ("RT supported", "n_verdict_RT_exceeds", 0), ("neighbour supported", "n_verdict_NB_exceeds", 9),
        ("indistinguishable", "n_verdict_indistinguishable", 6),
        ("partial RT given NB", "mean_partial_RT_RNA_given_NB", .0993),
        ("partial NB given RT", "mean_partial_NB_RNA_given_RT", .5206)]:
    chk("in-operon " + claim, i[col], e, p)
f = m["ALL_eligible_one_per_family"]
chk("one-per-family delta r", f["mean_delta_r_nweighted"], -.0933, p)
chk("one-per-family groups", f["n_groups"], 9, p)
o = m["mixed_or_outside"]
chk("outside delta r", o["mean_delta_r_nweighted"], .0584, p)
chk("outside delta r lo", o["delta_r_boot_lo"], -.0090, p)
chk("outside delta r hi", o["delta_r_boot_hi"], .1525, p)
chk("outside groups", o["n_groups"], 4, p)
chk("slope on operon fraction", m["SLOPE_delta_r_on_frac_in_operon"]["mean_delta_r_nweighted"], -.2349, p)
chk("eligible groups", m["ALL_eligible"]["n_groups"], 19, p)

p = MI + "P10_ablation_contrasts.tsv"
c = {(r["pool"], r["contrast"]): r for r in rd(p)}
for pool, nq, d in [("same_genus", 52, -.0817), ("family", 1047, -.0121)]:
    r = c[(pool, "QUERY: RT vs operon neighbour (rna_full)")]
    chk(f"neighbour retrieval {pool} queries", r["n_queries"], nq, p)
    chk(f"neighbour retrieval {pool} delta", r["delta_auc"], d, p)

p = EV + "observed_pair_v1/tables/O09_null_ladder.tsv"
t = rd(p)
for null, e in [("N1_global_one_block", .774), ("N2c_valid_genus_R2_plus_icnp", .442),
                ("N2a_rt_identity_080", .026), ("N2b_rt_identity_095", .0007)]:
    s = [float(r["residual_fraction_mean"]) for r in t if r["null"] == null]
    chk(f"MI residual mean {null}", sum(s) / len(s), e, p, 1e-3 if e > .001 else 1e-4)
    chk(f"MI groups {null}", len(s), 5, p)
    chk(f"MI replicates {null}", max(int(r["R_replicates"]) for r in t if r["null"] == null), 100, p)

p = EV + "tables/E08_mi_null_summary.tsv"
t = rd(p)
glob = [float(r["p_familywise_max_mi"]) for r in t if r["null"] == "N1_GLOBAL"]
clade = [float(r["p_familywise_max_mi"]) for r in t if r["null"].startswith(("N2_", "N3_"))]
chk("tree analysis max global p", max(glob), .009, p)
chk("tree analysis min clade p", min(clade), .187, p)
chk("tree analysis max clade p", max(clade), .998, p)

p = G1 + "G1_MATCHED_STRATUM_COMPARISON.tsv"
t = rd(p)
inf = [r for r in t if not (r["same_genus"] and r["occupancy_bin"] == "0")]
chk("RNA-variable window pairs", sum(int(r["armV_n_pairs"]) for r in t), 78, p)
chk("informative pairs", sum(int(r["armV_n_pairs"]) for r in inf), 46, p)
chk("RNA-variable with difference", sum(int(r["armV_n_with_difference"]) for r in inf), 6, p)
chk("RNA-identical informative", sum(int(r["armI_n_pairs"]) for r in inf), 1270, p)
chk("RNA-identical with difference", sum(int(r["armI_n_with_difference"]) for r in inf), 201, p)

p = EV + "observed_pair_v1/tables/O01_redundancy_ladder.tsv"
t = {(r["stratum"], r["rung"]): r for r in rd(p)}
chk("exact combinations", t[("ALL_43255", "exact_pair_combination_id")]["n_distinct"], 43255, p)
chk("stringent combinations", t[("Q6_6374", "exact_pair_combination_id")]["n_distinct"], 6374, p)
chk("stringent RT 30% clusters", t[("Q6_6374", "distinct_rt_cluster_030")]["n_distinct"], 226, p)

p = MI + "P08_triangulation.tsv"
e8 = [r for r in rd(p) if r["r_RT_RNA"] and not r["verdict"].startswith("UNMEASURABLE")]
ino = sorted([r for r in e8 if float(r["frac_in_operon"]) >= 0.80], key=lambda r: float(r["delta_r"]))
out = [r for r in e8 if float(r["frac_in_operon"]) < 0.80]
d = [float(r["delta_r"]) for r in ino]
trim = ino[2:]
chk("in-operon median delta r", d[len(d)//2], -.082, p)
chk("weighted delta r without two most extreme groups", sum(float(r["delta_r"])*int(r["n_tips"]) for r in trim)/sum(int(r["n_tips"]) for r in trim), -.0837, p)
chk("groups in that trimmed set", len(trim), 13, p)
chk("negative in that trimmed set", sum(float(r["delta_r"]) < 0 for r in trim), 12, p)
chk("in-operon negative delta rho", sum(float(r["delta_rho"]) < 0 for r in ino), 12, p)
chk("exploratory groups", len(out), 4, p)
chk("exploratory positive delta rho", sum(float(r["delta_rho"]) > 0 for r in out), 4, p)

with open(OUT, "w") as h:
    w = csv.writer(h, delimiter="\t", lineterminator="\n")
    w.writerow(["claim", "source_value", "chapter_value", "verdict", "source", "sha256_16"])
    w.writerows(rows)
bad = [r for r in rows if r[3] != "OK"]
print(len(rows), "checks;", len(bad), "mismatches")
for r in bad:
    print(r[:5])
sys.exit(1 if bad else 0)

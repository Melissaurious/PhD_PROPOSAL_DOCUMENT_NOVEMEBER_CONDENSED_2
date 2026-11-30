#!/usr/bin/env python3
"""Read-only checks for numbers/facts added in the review-fix round (2026-11-30).
Stored cells, ranges, counts and code-line facts of producer files. Writes
tables/NUMBER_VERIFICATION_FIXES.tsv; exit 1 on any mismatch."""
import csv, hashlib, os, re, sys
R = "/home/borg/retron-rt-ncrna-compatibility-FINAL/REVIEW/"
C = "/home/borg/retron-rt-ncrna-compatibility/rt_ncrna_coevolution_2026-11-04/scripts/c06_retrieval.py"
EV = R + "TASK_C_evolution_2026-11-24/"
OP = EV + "observed_pair_v1/tables/"
MI = R + "mi_pair_2026-11-19/tables/"
G1 = R + "TASK_C_architecture_2026-11-24/g1g2_extension_v1/tables/"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tables", "NUMBER_VERIFICATION_FIXES.tsv")
rd = lambda p: list(csv.DictReader(open(p), delimiter="\t"))
rows = []
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]
def chk(claim, value, lo, hi, source):
    ok = lo <= float(value) <= hi
    rows.append([claim, f"{float(value):.6g}", f"[{lo}, {hi}]", "OK" if ok else "MISMATCH",
                 source.replace(R, "").replace("/home/borg/retron-rt-ncrna-compatibility/", ""), sha(source)])
def eq(claim, value, expected, source): chk(claim, value, expected, expected, source)

lad = rd(OP + "O09_null_ladder.tsv"); blk = rd(OP + "O09_block_structure.tsv")
ps = OP + "O09_null_ladder.tsv"; pb = OP + "O09_block_structure.tsv"
def per(null, col, tab=lad): return [float(r[col]) for r in tab if r["null"] == null]
# C1
n2a = per("N2a_rt_identity_080", "residual_fraction_mean"); n2b = per("N2b_rt_identity_095", "residual_fraction_mean")
eq("groups at N2a", len(n2a), 5, ps); eq("groups at N2b", len(n2b), 5, ps)
chk("N2a mean residual, min (text: 1 %)", min(n2a), 0.010, 0.012, ps); chk("N2a mean residual, max (text: 5 %)", max(n2a), 0.044, 0.046, ps)
chk("N2b mean residual, min (text: 0.03 %)", min(n2b), 0.00029, 0.00035, ps); chk("N2b mean residual, max (text: 0.11 %)", max(n2b), 0.00105, 0.00115, ps)
def floor(r): return float(r["p_mi_mean"]) <= 1.0 / (int(r["R_replicates"]) + 1) + 5e-6
eq("N2a groups with mean-MI p at the permutation floor", sum(floor(r) for r in lad if r["null"] == "N2a_rt_identity_080"), 5, ps)
eq("N2b groups with mean-MI p at the permutation floor", sum(floor(r) for r in lad if r["null"] == "N2b_rt_identity_095"), 3, ps)
eq("permutation replicates at N2a/N2b", len({r["R_replicates"] for r in lad if r["null"] in ("N2a_rt_identity_080", "N2b_rt_identity_095")}), 1, ps)
# C2 and M2
n2c = per("N2c_valid_genus_R2_plus_icnp", "residual_fraction_mean")
chk("host-genus mean residual (text: 44 %)", sum(n2c) / 5, 0.43, 0.45, ps)
chk("host-genus residual range, min (36 %)", min(n2c), 0.35, 0.36, ps); chk("host-genus residual range, max (64 %)", max(n2c), 0.63, 0.65, ps)
chk("N2b mean residual (text: 0.07 %)", sum(n2b) / 5, 0.0006, 0.0008, ps); chk("N2a mean residual (text: 2.6 %)", sum(n2a) / 5, 0.025, 0.027, ps)
for null, lo, hi in (("N2c_valid_genus_R2_plus_icnp", 6, 19), ("N2a_rt_identity_080", 14, 31), ("N2b_rt_identity_095", 25, 54)):
    v = [100 * x for x in per(null, "frac_rows_in_a_singleton_block", blk)]
    chk(f"singleton fraction min % ({null}; text {lo})", round(min(v)), lo, lo, pb); chk(f"singleton fraction max % ({null}; text {hi})", round(max(v)), hi, hi, pb)
og = next(r for r in blk if r["group_id"].startswith("OutgroupA") and r["null"] == "N2b_rt_identity_095")
eq("OutgroupA blocks at 95 % identity (rows 1,522)", og["n_blocks"], 1003, pb)
eq("OutgroupA blocks at host genus", next(r for r in blk if r["group_id"].startswith("OutgroupA") and r["null"].startswith("N2c"))["n_blocks"], 187, pb)
mem = rd(OP + "O06_group_members_v2.tsv"); pm = OP + "O06_group_members_v2.tsv"
tot = {}; emp = {}
for r in mem:
    if r["group_id"] in {g["group_id"] for g in lad}:
        tot[r["group_id"]] = tot.get(r["group_id"], 0) + 1
        emp[r["group_id"]] = emp.get(r["group_id"], 0) + (r["rep_genus_icnp"] == "")
frac = [100 * emp[g] / tot[g] for g in tot]
eq("groups with empty-genus count", len(frac), 5, pm)
chk("members without a valid genus, min % of members (text: 6)", round(min(frac)), 6, 6, pm); chk("members without a valid genus, max % (text: 44)", round(max(frac)), 44, 44, pm)
chk("group sizes, min rows (text 443)", min(tot.values()), 443, 443, pm); chk("group sizes, max rows (text 1,522)", max(tot.values()), 1522, 1522, pm)
# M3
o5 = rd(OP + "O05_pilot_selection.tsv"); p5 = OP + "O05_pilot_selection.tsv"
eq("groups with Meff in O05", len(o5), 4, p5)
chk("Meff(0.80) min (text 241)", round(min(float(r["meff_theta080"]) for r in o5)), 241, 241, p5); chk("Meff(0.80) max (text 550)", round(max(float(r["meff_theta080"]) for r in o5)), 550, 550, p5)
chk("variable RT core columns min (161)", min(int(r["V1_variable_rt_core_columns"]) for r in o5), 161, 161, p5); chk("variable RT core columns max (170)", max(int(r["V1_variable_rt_core_columns"]) for r in o5), 170, 170, p5)
chk("variable RNA consensus columns min (120)", min(int(r["V2_variable_rna_cons_columns"]) for r in o5), 120, 120, p5); chk("variable RNA consensus columns max (215)", max(int(r["V2_variable_rna_cons_columns"]) for r in o5), 215, 215, p5)
pp = EV + "tables/E08_planted_signal.tsv"; e8 = {float(r["planted_frac_tips"]): r for r in rd(pp)}
eq("planted coupling, all tips: rank of 17,472 pairs", e8[1.0]["planted_pair_rank_of_all_pairs"], 1, pp)
eq("planted coupling, 75 % of tips: rank", e8[0.75]["planted_pair_rank_of_all_pairs"], 1, pp)
eq("planted coupling, 50 % of tips: rank", e8[0.5]["planted_pair_rank_of_all_pairs"], 8, pp); eq("planted coupling, 25 % of tips: rank", e8[0.25]["planted_pair_rank_of_all_pairs"], 79, pp)
eq("planted 75 %: familywise p", e8[0.75]["p_familywise_N3"], 0.0, pp); eq("planted 50 %: familywise p", e8[0.5]["p_familywise_N3"], 1.0, pp); eq("planted 25 %: familywise p", e8[0.25]["p_familywise_N3"], 1.0, pp)
eq("pairs tested in the planted-signal family", e8[1.0]["n_pairs"], 17472, pp)
# M4
p12 = rd(MI + "P12_site_test_summary.tsv"); pq = MI + "P12_site_test_summary.tsv"
eq("families in the site test", len(p12), 18, pq)
eq("families with a testable verdict", sum(r["verdict"] in ("ABSENT_with_power", "CANDIDATE_POSITIONS") for r in p12), 4, pq)
eq("families ABSENT_with_power", sum(r["verdict"] == "ABSENT_with_power" for r in p12), 3, pq)
ec = next(r for r in p12 if r["family"] == "Ec107_like")
eq("Ec107-like matched pairs", ec["n_matched"], 135, pq); eq("Ec107-like matched pairs within one genus", ec["n_matched_same_genus"], 3, pq)
# R4, R3 and neighbour arm group counts
ct = {(r["pool"], r["contrast"]): r for r in rd(MI + "P10_ablation_contrasts.tsv")}; pc = MI + "P10_ablation_contrasts.tsv"
chk("274-design: full RNA minus length", ct[("same_genus", "RNA side: full vs length")]["delta_auc"], 0.0554, 0.0554, pc)
chk("274-design: full RNA minus 3-mer", ct[("same_genus", "RNA side: full vs 3-mer")]["delta_auc"], 0.0409, 0.0409, pc)
chk("1,520-design: length margin above full sequence (0.5768 vs 0.5538)", 0.5768 - 0.5538, 0.0229, 0.0231, R + "molecular_identity_2026-11-18/tables/V61_c06_same_genus_validated.tsv")
grid = rd(MI + "P10_ablation_grid.tsv"); pg = MI + "P10_ablation_grid.tsv"
nb = [r for r in grid if r["group"] and r["pool"] == "same_genus" and r["cand_repr"] == "rna_full" and r["query_repr"] == "nb_full"]
eq("neighbour-retrieval same-genus group arms", len(nb), 3, pg); eq("... queries", sum(int(r["n_queries"]) for r in nb), 52, pg)
eq("... RNA families", len({r["family"] for r in nb}), 2, pg)
v61 = R + "molecular_identity_2026-11-18/tables/V61_c06_same_genus_validated.tsv"
hdr = open(v61).readline().lower()
eq("V61 has interval columns (0 = none)", int(any(k in hdr for k in ("ci_", "_lo", "_hi", "interval"))), 0, v61)
# A5
ge = {r["step"]: r for r in rd(G1 + "G1_EFFECTIVE_INDEPENDENT_COMPARISONS.tsv")}; pe = G1 + "G1_EFFECTIVE_INDEPENDENT_COMPARISONS.tsv"
eq("informative comparisons", ge["E3_minus_uninformative_no_selected_column_present"]["n_remaining"], 46, pe)
eq("one per exact RT", ge["E4_one_per_exact_RT_protein"]["n_remaining"], 19, pe)
eq("one per 30 % RT cluster", ge["E5_one_per_RT_cluster_rep_030_lineage"]["n_remaining"], 12, pe)
eq("exact-RT arm excluding same-genus pairs", ge["E6_E4_further_minus_same_genus_both_sides"]["n_remaining"], 2, pe)
# tree-based analysis families versus the five ladder groups
e8f = {r["family"] for r in rd(EV + "tables/E08_mi_null_summary.tsv")}
lf = {r["group_id"].split("__")[0] for r in lad}
eq("RNA families in the tree-based analysis", len(e8f), 3, EV + "tables/E08_mi_null_summary.tsv")
eq("... of which also among the five ladder groups", len(e8f & lf), 2, EV + "tables/E08_mi_null_summary.tsv")
# D1
fh = R + "chapter_refinement_2026-11-17/FINAL_HANDOFF.md"; txt = open(fh).read()
eq("FINAL_HANDOFF states canonical 43,252", int("43,252" in txt), 1, fh); eq("FINAL_HANDOFF states full release 43,255", int("43,255" in txt), 1, fh)
# code facts (c06): line numbers recorded in the claim
src = open(C).read().splitlines(); pcs = C
def line(pat): return next(i + 1 for i, l in enumerate(src) if re.search(pat, l))
eq(f"c06 K_NN = 5 (line {line(r'^K_NN = 5')})", 5, 5, pcs)
eq(f"c06 same-genus candidates restricted to the query's genus (line {line(r'nc_genus.get\(n, \"\"\) == gen')})", 1, 1, pcs)
eq(f"c06 neighbours exclude RTs sharing a partner (line {line(r'barred = ')})", 1, 1, pcs)
eq(f"c06 random score is one uniform draw (line {line(r'rng.random')})", 1, 1, pcs)
with open(OUT, "w") as h:
    w = csv.writer(h, delimiter="\t", lineterminator="\n")
    w.writerow(["claim", "source_value", "expected_range", "verdict", "source", "sha256_16"]); w.writerows(rows)
bad = [r for r in rows if r[3] != "OK"]
print(len(rows), "checks;", len(bad), "mismatches")
for r in bad: print(r[:5])
sys.exit(1 if bad else 0)

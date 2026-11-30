# Task C V2 — independent review of the evolutionary-congruence figure (version 2)

*Read-only review, 2026-11-30. Nothing in the chapter, figures, producing tables or branches was changed.*
*Version 2 replaces version 1. It now rests on the producer export, not on values digitised from the PDF.*

**Inputs.** V2 branch `task-c/v2-concise-2026-11-30` @ `b7fa68d`; original figure script @ `1b2d6cc`.
Producer export `TASK_C_FIG2_review_export_2026-11-30.zip` (sha256 `24f50cf6…`, matches the Borg report; all internal checksums pass): `P08_triangulation.tsv`, `p08_triangulation.py`, `p09_triangulation_meta.py`, `P06_comparator_groups.tsv`, `P06_comparator_members.tsv`, `REVIEW_NOTE.md`.
Supplement (`f71c0125…`): `P09_triangulation_meta.tsv` (identical to the starter-bundle copy) and `vendored_distance.py`.
Review scripts: `check_p08.py` (read-only checks) and `sketch_fig2_v2.py`.

Tags: **[necessary]** = needed for scientific correctness; **[optional]** = editorial.

---

## 0. Changes since version 1

| v1 statement | Status in v2 | Why |
|---|---|---|
| Outside-operon sign change "is driven by the RT, not the neighbour" | **Withdrawn, replaced by §3.2** | The stratum means combine two near-ceiling Ec107-like groups with two RT-favouring groups. In one of those, the neighbour's agreement with the RNA *is* low. A pooled mean of 4 groups cannot carry either reading. |
| Groups in one family "may reuse the same RT–RNA systems" | **Withdrawn** | Candidate RT sets of groups in the same family share at most 1 RT (P06 members), so they are different subclades, not reused systems. Relatedness within a family remains. |
| Mark per-group support with filled/open markers | **Reversed** | The per-group intervals are 70 % subsamples without rescaling, so they are too narrow (§3.1). |
| Panel A: 15 in-operon groups; panel B includes an outside-operon pooled row | **Changed** | Show the 4 outside groups individually in A; a 4-group bootstrap interval is not informative. |
| P09 may be stale relative to P08 | **Closed** | P09 reproduced byte-for-byte from the current P08. |
| 0.80 vs 0.83 operon threshold | **Closed (documentation only)** | No eligible group lies between 0.517 and 0.833. |

---

## 1. Verdict

Keep the figure as the chapter's central result, **redesigned as in §5** (sketch: `fig2_SKETCH_v2.png`). The central conclusion stands on verified numbers: **the RT is not more congruent with its ncRNA than a co-inherited neighbouring protein.** Two supporting claims in V2 must be removed or rewritten:
- "nine groups supported a neighbour advantage" (and "0 / 9 / 6" in the figure);
- the outside-operon contrast as presented.

---

## 2. The science in plain terms

**Hypothesis.** Genes inherited as a unit accumulate differences along the same family tree, so their sequence-distance patterns correlate even without interacting. If the RT and ncRNA were also molecularly coadapted, their patterns should agree *beyond* that baseline. The test therefore compares RT–RNA agreement with neighbour–RNA agreement on the same systems: Δr = r(RT,RNA) − r(neighbour,RNA). The producer's own pre-stated predictions (p09 docstring) are explicit:
- coadaptation predicts Δr > 0, most clearly for in-operon neighbours;
- co-inheritance alone predicts Δr ≤ 0 in-operon, rising as the neighbour moves away.

**Why the neighbour is appropriate.** It shares the locus's host lineage, horizontal transfers and cassette history, so it absorbs everything that is not RT-specific. A host phylogeny would not capture horizontal cassette history.

**Why it is imperfect.**
1. It may itself be a partner. No domain annotation exists for these 19 groups (export, item 5).
2. Molecules differ as records of history. Distances are **uncorrected p-distances** (1 − identity over mutually occupied columns, after 50 % occupancy trimming; `vendored_distance.py`). Mean distances are 0.48–0.73, in the range where p-distances saturate. In 10 of 15 in-operon groups the neighbour is more divergent than the RT. A faster-evolving, less saturated gene can record shared history more resolvably, which alone could make Δr negative. The rank-correlation arm removes rescaling effects but not this one.
3. Operon membership is predicted.
4. One neighbour records only part of a cassette's history.

**What the results mean.** In the 15 in-operon groups (9 families, 792 systems), the system-weighted mean r was 0.597 for the RT and 0.707 for the neighbour (Δr −0.110, group bootstrap −0.163 to −0.066). Fourteen of 15 estimates are negative. The median group is −0.082, and without the two most extreme groups the mean is −0.084 with 12 of 13 still negative. With one group per family, 9 of 9 are negative (−0.093). Whole-sequence evolution therefore shows no RT–RNA agreement beyond what a co-inherited protein shows. This does not exclude local recognition constraints, and it does not distinguish vertical from horizontal cassette inheritance.

**What it does not show.** That the neighbour is "more linked" to the RNA (see imperfection 2). That individual groups differ significantly (§3.1). That operon distance governs the effect (§3.2).

---

## 3. Scientific problems, ranked

**3.1 [necessary] Per-group intervals are not calibrated, so drop per-group significance.**
- `p08:208-223`: m = ⌈0.7n⌉ systems drawn without replacement, 1,000 draws, raw percentiles. The spread of such subsamples around the full-sample value is about √(0.3/0.7) ≈ 0.65× the full-sample standard error, so the intervals are too narrow. Non-independence of related systems narrows them further.
- As an illustration only, widening each by √(0.7/0.3) leaves **5 of the 9** "neighbour-supported" groups excluding zero.
- The 9 / 6 / 0 verdict counts should not appear in the figure, text or synthesis table. The ranges can be shown as a descriptive "70 % subsample range". Inference belongs to the pooled estimates.
- Recalculating proper per-group intervals would be new analysis, and the argument does not need it.

**3.2 [necessary] The outside-operon contrast cannot bear interpretation; show its groups, not a mean.**
The four groups:

| Group | % in operon | r(RT,RNA) | r(nb,RNA) | Δr |
|---|---:|---:|---:|---:|
| Ec107-like 3a49 | 4 | 0.86 | 0.87 | −0.012 |
| Ec107-like 3b84 | 21 | 0.94 | 0.95 | −0.008 |
| Type I-A/II-A1 9b2d | 52 | 0.84 | 0.74 | +0.100 |
| Type I-C1/I-C2 01ad | 14 | 0.62 | 0.42 | +0.205 |

- The two Ec107-like groups are near ceiling on both arms. 3a49 has a mean RT distance of 0.12 with sd 0.21, so a few distant systems drive the correlation. These two groups are uninformative.
- Of the two RT-favouring groups, 01ad (14 % in operon) has a neighbour that agrees poorly with the RNA. That is what co-inheritance predicts, but it is one group. 9b2d is half in the operon.
- The pooled interval and the rank-scale interval excluding zero (+0.155) come from resampling **4 groups** (35 distinct resamples), so they are not meaningful.
- The slope on operon fraction (−0.235, 19 groups) is leveraged by the same 4 groups and is not independent evidence.
- *Wording:* "In four exploratory groups whose neighbours lie mostly outside the predicted operon, Δr was near zero or positive; these groups are too few and too heterogeneous to test the operon prediction."
- Also, "outside" includes one group that is 52 % in-operon, so the label should read "mostly outside".

**3.3 [necessary] Synthesis table and V2 text.**
- "0 of 15 groups favour the RT" → "14 of 15 estimates negative" (the I-A/II-A1 a723 group is +0.082).
- "Judged individually, nine groups supported … none supported an RT advantage" → delete, per §3.1.

**3.4 [necessary, text] The partial correlations restate the contrast.**
r(RT,RNA | nb) 0.099 vs r(nb,RNA | RT) 0.521 follows from r(nb,RNA) > r(RT,RNA) together with a high r(RT,nb) (0.42–0.94). It is equally expected if RT distances are the noisier record. Keep it as a restatement; it is not separate support. The producer already labels it "indicative only".

**3.5 [necessary, caption] Do not single out the most extreme group as biology.**
Type I-C1/I-C2 ea0f (Δr −0.51) has the lowest r(RT,RNA) (0.31). Its RT alignment trims to **178 columns**, against 320 for the other I-C1/I-C2 group (5e57, Δr −0.03). The extreme value may partly be a measurement effect of a short informative alignment. The conclusion does not depend on it (§2). **[optional]** The producer could report why this subset trims so heavily, without recomputation.

**3.6 [optional] Pseudo-replication within families.**
Groups in the same family use different RT subclades (≤ 1 shared candidate RT), so the group bootstrap is acceptable. Related lineages within a family remain, so co-report one-per-family as now. Representative-level overlap cannot be fully excluded without `P03_tips.tsv`, but it is unlikely.

**3.7 [optional] Name the neighbours.** None of the 19 groups is annotated. A short supplementary table of group IDs, systems and representative protein accessions would let a reader judge whether any is a plausible RT–msDNA partner.

---

## 4. Current three-panel figure (unchanged from v1)

Its problems:
- interleaved Pearson and rank marks;
- colour meaning direction in (a) but verdict in (b);
- a redundant "All eligible" row;
- annotation overprinting data in (b), with no row labels;
- an unexplained weighted mean line;
- a bar chart of a 4 × 3 contingency;
- "tips" as jargon;
- the sidecar naming `style_taskc.py` as the plotting script.

In addition, its verdict colours rest on the uncalibrated intervals of §3.1.

---

## 5. Recommended figure

**Panel A — each comparator group (all 19 eligible), in two blocks.**
1. In-operon neighbour (principal, 15 groups).
2. Neighbour mostly outside (exploratory, 4 groups), drawn in lighter ink.

Encoding:
- rows labelled "RNA family · neighbour group ID";
- right-hand columns for number of systems and % in operon;
- points at Δr with the 70 % subsample range in one neutral style;
- **no per-group significance encoding**;
- direction shown only by position, with side labels;
- linear axis, no break.

**Panel B — pooled estimate.** Two rows, each with its 95 % group bootstrap interval and sign count:
- in-operon: −0.110, 14/15 negative;
- one group per family: −0.093, 9/9 negative.

No outside-operon pooled row (§3.2).

**Departure from your proposal, and why.**
- A shows 19 groups, not 15, and B drops the outside-operon mean. The four outside groups are more honestly shown individually than as a 4-group interval.
- Your requirement to distinguish direction from significance is met by placing all inference in B.

**Moved to the supplement:**
- rank-scale version of A and B;
- "All eligible" stratum;
- partial correlations;
- operon-fraction and offset slopes with the leverage caveat;
- per-arm mean and sd of distances and alignment columns;
- neighbour-group table.

**Lost by simplifying:** nothing that carries evidence. The rank-scale outside interval (+0.155) rests on 4 groups, and the in-operon rank result (−0.090 [−0.140, −0.040]) agrees with the principal one. One supplementary pointer in the caption is enough.

---

## 6. Provenance status

| Item | Status |
|---|---|
| P09 consistent with current P08 | **Verified**: byte-identical re-run (`p09_triangulation_meta.py` on a copy of P08, sandboxed) |
| Per-group interval method | **Verified**: 70 % subsampling, unrescaled (`p08:35-38, 79-82, 208-223`) |
| Verdict rule | **Verified**: interval excludes 0 (`p08:224-236`); 0 mismatches across 19 groups |
| Stratum interval unit | **Verified**: groups, weighted by systems, 5,000 resamples (`p09:54-60`) |
| Operon threshold | 0.80 applied, 0.83 in docstring; no group in between, so documentation only |
| Labels and system counts | **Resolved** from P08 |
| Final systems per group | Not recorded (producer); candidate lists only |
| Neighbour annotation | Not recorded |
| Digitised v1 values | Agree with P08 to ≤ 0.0005 |
| Sidecar `plotting_script` field | Still wrong; fix at rebuild **[optional]** |
| Borg version control | None; files are pinned by sha256 only **[optional: record hashes in the figure sidecar]** |

---

## 7. Revised caption (draft)

> **The RT agrees with the ncRNA's evolutionary history no more closely than a co-inherited neighbouring protein does.** If RT–ncRNA sequence covariation reflected molecular coadaptation, the RT's history should agree with the RNA's more closely than the history of another protein inherited with the same locus. For each comparator group, the RT, ncRNA and a recurrent neighbouring protein were taken from the same representative systems, and pairwise distances (proportion of differing aligned positions) were computed for each molecule. Δr is the correlation between RT and RNA distances minus that between neighbour and RNA distances; negative values mean the neighbour agrees with the RNA at least as well as the RT.
>
> **(A)** All 19 comparator groups that passed the divergence criteria. Bars show the range of Δr over random 70 % subsets of systems. This is a descriptive measure of stability, not a confidence interval. Fifteen groups have neighbours predicted to lie in the RT's operon (≥ 80 % of systems; 9 RNA families, 792 systems); 14 of their 15 estimates are negative. Four groups with neighbours mostly outside the operon are shown for completeness; they are too few and too heterogeneous to test whether operon position matters.
>
> **(B)** Mean Δr weighted by number of systems, with 95 % bootstrap intervals over groups, for the in-operon groups and for one group per RNA family (the largest of each family among all 19, not a subset of the in-operon set). Rank correlations give the same result (Supplementary Fig. S#).
>
> Operon membership is predicted, not measured. The neighbour is a linked-history comparator, not a demonstrated non-interacting protein, and molecules evolving at different rates record shared history with different precision. Whole-sequence distances therefore neither establish how the cassette was inherited nor exclude interaction-specific constraints at a small number of RT or RNA positions.

---

## 8. Minimal V2 text corrections

| V2 location | Change | Status |
|---|---|---|
| §Congruence, l. 147–149 | Delete "Judged individually, nine groups supported … none supported an RT advantage"; keep "Fourteen of the 15 point estimates were negative" and add that the median group and the result without the two most extreme groups agree | necessary |
| §Congruence, l. 153–160 | Present the partial correlations as restating the contrast, not as the clearest evidence | necessary |
| §Congruence, l. 162–166 | Replace the operon-dependence sentences with the §3.2 wording; drop the slope as evidence or give its leverage caveat | necessary |
| §Congruence, l. 128–129 | "converted into pairwise sequence distances" → add "(proportion of differing aligned positions)" | necessary (methods) |
| Synthesis table row 2 | "0 of 15 groups favour the RT" → "14 of 15 estimates negative" | necessary |
| Figure and caption | Replace per §5 and §7 | necessary |

## 9. Main text versus supplement

- **Main:** the two-panel figure (§5); the caption (§7); the corrected §Congruence text (about 25 lines, roughly the same length as now).
- **Supplement:** the items listed in §5, plus a statement that per-group intervals are 70 % subsample ranges.

*Scope: this covers the congruence figure and the claims it carries, not the rest of the chapter review in the original brief.*

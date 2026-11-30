# TASK_C_V2_FINAL_REVIEW

Review of `TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex` on `main` of Melissaurious/PhD_PROPOSAL_DOCUMENT_NOVEMEBER_CONDENSED_2, commit `67a78f529575b1bf84fa46da8b46391e2b5578cc` (2026-11-30 11:48 +0300). Read-only. The congruence section and its figures (PR #18) were not re-reviewed. N = necessary for scientific correctness; O = optional. The same evidence underlies `FINAL_PROPOSAL_REVIEW.md` §3–§4.

## 1. Verdict

**The chapter's central argument stands; its description of two methods does not match the producer code and tables in ways that change what the claims mean.** The congruence result (already reviewed) is unaffected. In the retrieval section, the "query" is a cluster-level association and not, for about two thirds of queries, an observed co-occurring pair; the decoys are same-family, same-genus RNAs; and the random baseline is a harness value with no interval, so "association, not partner-specific" should read "not shown to be partner-specific". In the covariation section, "failures to detect" understates a small residual that stayed at the permutation floor, and "preserving host genus" includes a block of members without a valid genus, so the 44 % is an upper bound. The architecture section implies accessory function in one sentence and overstates the RNA association of one module. **All of these are wording fixes; no new analysis is required.** Two source disagreements are left open for the author (the "WGR–HEAT" wording and the "mostly general cellular functions" claim), as are the choice of population count and the Ec86 check.

## 2. Findings by section, ranked

**Evidence tags.** **[V]** = I re-checked it against the producer file or code named. **[A]** = reported by the independent reviewer I delegated this section to, from producer files, and **not** re-verified by me. **[U]** = could not be verified. The reviewer's inline tabulations were not run from a script in the repository; any such number must be scripted before it enters the chapter (CLAUDE.md §3). Line numbers are those of `TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex` at `67a78f5`.

**Independence note.** I wrote this chapter. The findings below come from a separate reviewer that was given the chapter and the producer paths but not my reasoning; I then verified its most consequential claims myself. The congruence section and its figures were excluded, as instructed.

### 2.1 Sequence retrieval (§5.2, l. 62–120)

**Biological question.** Does an RT's sequence help identify the RNA found with it, beyond what lineage, RNA type or host would give?

**R1. NECESSARY. The queries are not "the RNA observed in its own genome" (l. 72, l. 363).** [V]
`c06_retrieval.py:286` takes the true pair as `(rt_rep_hash, ncrna_rep_sha)`, the *representatives* of an RT 50 %-identity cluster and an RNA 80 %-identity cluster. `c02_stratum_feasibility.py:11–17` states that this combination "is usually NOT an observed co-occurrence" (a direct join loses 6,487 of 8,350 rows, 77.7 %). The reviewer reports that at most 466 of the 1,520 validated queries (31 %) are exact observed pairs, and that the ordering of the scores differs on that subset (congruence 0.530 against length 0.562) [A, upper bound]. The query is therefore a *cluster-level association*. Rewrite l. 71–72 and the table row as "cluster-associated", and add "(about one third are exact co-occurring pairs)".

**R2. NECESSARY. Decoys and ranking are misdescribed (l. 73–79, l. 93).** [V]
Decoys are other RNAs of the **same covariance-model family and the same genus** (`c06:239`, `:289–299`; median about 6 per query [A]). Ranking is a 5-nearest-RT vote (`K_NN = 5`) that excludes RTs sharing a partner with the query (`c06:304`). Consequently "RNA families differ systematically" (l. 93) cannot explain a within-family AUC; what differs is RNA *subtype, length and composition inside a family*. Change to "RNA subtypes within a family differ", and say that the neighbours' own partners are the evidence.

**R3. NECESSARY. "Randomised rankings" and absent uncertainty (l. 85, l. 91, l. 100–104).**
- [V] The random score is one uniform draw per candidate (`c06:337`), a harness check and not a permutation null. The validated value is 0.490 (V61, pooled row), so the margin over 0.5 is 0.054, not 0.064.
- [V] V61 carries no interval columns. No interval exists for the validated 0.554 or for the control contrasts. The only intervals the reviewer found are on the unvalidated set.
- [A] The statement that counting each RT cluster once leaves the margin unchanged has no producer table for the *validated* set.
- Fix: report 0.554 "with no interval computed on the validated set"; replace "both above the full sequence" (l. 91) with "at least as high as the full sequence"; delete the cluster-once sentence unless a table is supplied.

**R4. NECESSARY. A contradictory result is omitted (l. 85–91, 109).** [V]
`P10_ablation_contrasts.tsv`, same-genus 274-query design: full RNA sequence beats length by +0.0554 (95 % interval 0.0055–0.1043) and 3-mer by +0.0409 (0.0025–0.0800), the opposite ordering to the 1,520-query design. On the RT side, full beats length by +0.1996 but not 3-mer (−0.0015; −0.0362 to +0.0350). OutgroupA is 0.3913 (0.246–0.536), below chance and not mentioned. Add: "the control ordering is not stable between the two designs."

**R5. Verdict on "association, not partner-specific".** Defensible as a reading of the control ladder, but it should be worded "not shown to be partner-specific", because: most queries are cluster labels (R1); there are no intervals (R3); the control ordering is unstable (R4); and the pool is weighted by query count and dominated by TypeIA_IIAI (393), IC1/IC2 (319) and Ec107-like (215) queries, with outgroup models contributing 207 of 1,520 [A]. The sentence "does not show that the RT contributes nothing" is correctly balanced. **No new analysis is required if the wording is fixed.** The only analysis worth adding, if the retrieval claim is to stay prominent: a scripted re-aggregation of the existing per-query table restricted to exactly observed pairs, with intervals (a script over stored data, no new fitting).

### 2.2 Genomic architecture (§5.4, l. 218–256)

**Biological question.** Do recurring positions hold homologous proteins, and do they change with the RNA? Is any accessory function implied?

**A1. NECESSARY. A sentence implies function (l. 234–236).** "Several of the domain families involved bind nucleic acids in other systems" invites an accessory-function reading. One named family (NikA-like) is a nickel/peptide-binding family and two slots are unannotated [A]. Delete the sentence or qualify it as "no function is inferred".

**A2. NECESSARY. The RNA association of the Type XIII arrangement is overstated (l. 229–232).** [A, consistent with `SUPERSEDED_CLAIMS_v2.md` §10] All 928 windows are opposite-strand and in one CM family (TypeXIIIA_firmi); dropping the largest RT cluster leaves 210 of 928. The register's current reading is a *structurally supported homologous RNA* whose relationship to the RT is unresolved. Write "with an opposite-strand RNA call of one CM family whose relationship to the RT is unresolved".

**A3. NECESSARY (disagreement, not resolved by me). The "WGR–HEAT" wording (l. 229).** The reviewer says an earlier corrigendum (`corrigendum_v1`, 2026-11-24 21:13) withdrew WGR and found no HEAT support. `SUPERSEDED_CLAIMS_v2.md` §1 records that a *later* note (`targeted_v2`, 2026-11-25 00:36) established a reciprocal remote homology to WGR and gives the currently correct sentence as "~930-aa divergent WGR–HEAT-like protein, no curated annotation". The V2 text ("distant similarity to WGR–HEAT proteins") matches the later reading. **Check `targeted_v2` for the HEAT component before accepting either**; if confirmed, no change is needed beyond "no curated annotation".

**A4. NECESSARY. Type V recurrence (l. 231–233).** [A] 216 windows are `TypeV` at 883/883 loci, one RT cluster holds 859 of those loci, and one genus holds 449. "40 % carry one identical gene set" is the largest exact tuple (40.3 %); add "near-clonal".

**A5. NECESSARY. Natural RNA contrasts (l. 243–256).**
- [V] The counts are correct (78 pairs; 46 informative; 6 differing; 201 of 1,270 RNA-identical). The effective-comparison ladder is 46 → 19 (one per exact RT) → 12 (one per RT cluster) → 2 after removing same-genus pairs (`G1_EFFECTIVE_INDEPENDENT_COMPARISONS.tsv`). Replace "far fewer" (l. 250) with "12 RT lineages, 2 after removing same-genus pairs", and add "power" to the table's "Not established" cell.
- **Disagreement, not resolved:** "mostly general cellular functions" (l. 247). `HANDOFF_SCIENTIFIC_STATUS.md` §3 lists the 7 differing cells as an MFS transporter, YidC, an aldehyde dehydrogenase, SmpB, a polyketide cyclase and two unannotated groups. `G1_DIFFERING_CONTRASTS_DETAIL.tsv` has 11 rows over 6 contrasts, with Pfam status ANNOTATED 6, NOT_SEARCHED 4, NO_HIT 1. The units differ (cells versus rows) and four rows were never searched, so "two unannotated" and "NOT_SEARCHED ×4" cannot both be right. State the unit and the search status, e.g. "annotation was absent or not searched for 5 of 11 differing groups", or reconcile with the producer.

### 2.3 Molecular covariation (§5.5, l. 258–315)

**Biological question.** Does amino-acid–nucleotide dependence at individual positions exceed what relatedness predicts, and can a null result be interpreted?

**M1. NECESSARY. "These are failures to detect" is too strong (l. 299).** [V for the MI part; A for co-change]
`O09_null_ladder.tsv`: the mean-MI p-value is at the permutation floor (0.0099) for all five groups at N2a (RT ≥ 80 %) and ≤ 0.02 for four of five at N2b (RT ≥ 95 %; TypeIA_IIAI 0.099). Mean co-change is reported at its floor (0.0196) in all five groups [A], and the feasibility note itself describes "a small, consistent, aggregate residual … unexplained by the lineage nulls that can be built". The chapter reports only that no individual pair exceeded the null. Add: "Mean MI and mean co-change stayed marginally above every buildable lineage null (1–5 % of the mean; permutation floor reached); no individual pair exceeded it. This residual is unexplained, not evidence of coupling."

**M2. NECESSARY. Block construction (l. 273–276 and figure caption).** [V]
Blocks are single-linkage components at the stated identity, so pairs inside a block can be below the threshold. `O09_block_structure.tsv`: at N2b, 25–54 % of rows sit in singleton blocks that no null can move (N2a 14–31 %; genus rung 6–19 %). **At the genus rung, members with no valid genus are factorised into one block** (`o09_*.py:223`, `pd.factorize` treats an empty label as a label): 506 of 1,522 members (OutgroupA), 586 of 1,337 (XIII-B), 59 of 974, 67 of 690 and 73 of 443 (`O06_group_members_v2.tsv`), which is why the largest genus block has 506 and 586 rows. "Preserving host genus" therefore also globally shuffles 4–44 % of rows, so the 44 % residual is an **upper bound**. The statement that dependence "follows RT relatedness much more than host taxonomy" mixes block granularity with relationship type. Use: "falls to near zero when blocks are small and RT-defined; the genus rung includes a block of members without a valid genus."

**M3. NECESSARY. Power, diversity and coverage are not stated (l. 269–271).** [A]
Rows per group are 443–1,522; effective sequence number is about 240–550 for four groups; the RT core is 191 states (161–170 variable) and RNA consensus 120–215 columns; the gap is a state of the MI alphabet, and MI is the plug-in estimate with no finite-sample correction. The only planted-signal test (`E08_planted_signal.tsv`, one family, TypeIC1_IC2) recovered couplings carried by ≥ 75 % of tips and missed those at 50 % and 25 %; none exists for the identity ladder. Add one sentence: "coupling confined to a minority of lineages would not have been detected." Note that the tree-based analysis uses three *families*, not the five ladder groups.

**M4. NECESSARY. Matched contrast (l. 289).** [V]
`P12_site_test_summary.tsv`: four families returned a testable verdict (three `ABSENT_with_power`: TypeIA_IIAI, TypeIB2, TypeIC1_IC2; one `CANDIDATE_POSITIONS`: Ec107-like). TypeV was classed testable by case count but `INCONCLUSIVE_matching_failed` (8 of 27 matched). Partner switches are almost never within one genus (3 of 135 in Ec107-like [A]), so candidate positions are confounded with host lineage. Write "adequate in four of 18 family groups; one gave candidate positions confounded with host lineage; none was robust".

**M5. OPTIONAL. Figure 3 panel (b).** [V for the block fractions]
It is correctly labelled degenerate: N3a–N3c residuals are 0.0 because 89–100 % of rows are singletons (`O09_block_structure.tsv`). Its only value is calibration (residual → 0 when nothing can move), but it makes the 0.07 % in panel (a) harder to read, since the fraction of movable rows is never shown there. **Recommendation:** replace (b) with the fraction of rows in singleton blocks at each rung of (a), from the existing table (no new analysis), or keep it and say "9 of 20 rows return p = 1".

**M6. OPTIONAL. DCA and co-change precision (l. 292–297).** [A] "About 31 parameters per effective sequence" is OutgroupA under the low-rank (K = 4) model, the best case; the full model is thousands of times larger. The co-change analysis used 50 replicates (floor 0.0196), 215 pairs per group and an unsupported FastTree; median column changes of 105–146 saturate the index (null maximum equals observed maximum). Say it has little resolution.

### 2.4 Not verifiable here
The language-model paragraph (l. 112–117) and the counts in l. 50–65 (43,255; 226; 169/70; 12/10) were not independently re-derived by the reviewer; the provenance of 43,255 is treated in §3. The reviewer checked Figure 3 only by text extraction. [U]

## 3. Provenance resolutions (sources cited; disagreements stated, not removed)

| Item | What the producing files show | Status |
|---|---|---|
| **43,255 vs 43,252 exact combinations** | `chapter_refinement_2026-11-17/FINAL_HANDOFF.md` §2: canonical population (`file_label=='Retron' AND is_first_copy`) = 563,701 loci / 333,529 candidates / 78,287 RT proteins / 23,133 RNAs / **43,252** combinations. The *full release* = 563,707 / 333,532 / 78,292 / 23,133 / **43,255**; "the difference is 10 dual-shard duplicate records". `RTRNA_v1.0_rc1/RELEASE_MANIFEST.tsv` gives 43,255 rows for `B_combinations`. | **Resolved as a definition difference, not an error.** Task C and the ncRNA chapter use the full-release counts (43,255; 563,707; 78,292). The database and RT chapters use the canonical counts (563,701; 78,287). The Task C analyses were run on 43,255. **Author decision needed:** keep and add one sentence naming both, or restate. I did not choose. |
| **326,662 linked observations** | `RTRNA_SYSVIEW_v1/tables/S02_validation.tsv` V8: "RT-linked == A+B system candidates" PASS at **326,662**. The same release's `README.md` states **326,660**. It is a *different unit* from 43,255 (candidate–locus rows linked to a supported RT vs distinct exact RT–RNA sequence pairs). | **Unit distinction confirmed.** Producer-side disagreement of 2 between README (326,660) and validation (326,662) is **unresolved**; the database chapter uses 326,662. |
| **314,588 "association systems"** (database chapter table) | No producing table found containing 314,588 (searched the REVIEW tables and notes). The system view reports 545,677 systems. | **Unverified `[U]`.** Needs its producing script, or removal from the table. |
| **Ec86 RNA-binding fragment, residues 255–320** | The Task A estate registers it as `N.EXP.8` ("Ec86 C-terminal fragment 255–320 binding its cognate primer-recognition RNA, Kd ≈ 5×10⁻⁸ M, purified fragment") from Inouye et al. 2004 JBC. 320 − 255 + 1 = 66, matching the paper's title ("putative 66-residue thumb domain"). The Task A review (R-16) separates it from the 230–320 domain-exchange interval of Inouye et al. 1999. Producer note `OBSERVED_PAIR_COVARIATION_FEASIBILITY.md` (l. 258–261) and dossier D4 §7.1: **0 of 66 residues inside the 191-state frame on either deposited Ec86 chain**. The RT chapter cites the same paper but states only "66 residues". | **Consistent across the thesis estate; original paper not available locally and not fetched** (CLAUDE.md requires permission for network access). Request: permission to read the open abstract/DOI page for the residue range and the RNA used. Also: the paper calls it a *putative thumb domain*; the V2 sentence is compatible but could say "thumb-domain fragment". |
| **52 vs 68 same-genus neighbour-retrieval queries** | `mi_pair_2026-11-19/tables/P10_ablation_contrasts.tsv` (written 2026-11-19 04:45): **52 queries**, delta AUC −0.0817 [−0.141, −0.024]. Its grid (`P10_ablation_grid.tsv`) holds three group-arms: TypeIA_IIAI grp_bd75556feb (16), TypeIA_IIAI grp_9b2d2c6bf5 (16), TypeIB2 grp_00ca3356da (20) = 52, i.e. **three groups in two RNA families**; the contrast table's `n_families` column (3) counts groups. The **68 / 4 arms, −0.0612** appears in `notes/F06_...md` (written 04:38, *before* the final `p10` script, 04:43) and in handoff documents that copy it. | **Resolved in favour of 52 / 3 groups** for the final table. The *cause* of the drop (68 → 52) is **not documented**; the genus-validity filter added in `p10` (script l. 143–151) is plausible but unrecorded. The V2 chapter uses 52 and does not state group or family counts: add "three groups in two RNA families". |
| **12 published ncRNA matches vs the ncRNA chapter's 175 references** | Task C: 12 exact matches, 10 with the assayed RT; 70 of 169 located Khan-panel ncRNAs with no CM call. Ncrna chapter: 89 of 175 references recognised by a retron model, 17 by an outgroup model only, **69** with no call. | Different denominators (169 located vs 175 references) and a 70-vs-69 near-match that a reader will compare. Not an error, but unexplained. Cross-reference the ncRNA chapter in Task C. |

---


## 4. Synthesis-table assessment (`tab:taskc:synthesis`, l. 361–388)

| Row | Agreement with text | Problem | Proposed cell wording |
|---|---|---|---|
| 1 Retrieval | Numbers match the text (0.554, 0.490, 1,520, 0.577) | "co-observed" is wrong for most queries (R1); "real decoys" is uninformative (decoys are same-family, same-genus RNAs); 0.490 is a random-score harness value, not a null; no interval; the 0.577 is an AUC but is not labelled so | *Question:* "Does RT sequence rank the cluster-associated RNA among same-family, same-genus decoys?" *Observation:* "AUC 0.554 (random-score check 0.490; no interval); RNA length alone 0.577." *Supported:* "Association above a random-score check." *Not established:* "Partner specificity; control ordering differs between the two designs." |
| 2 Congruence | Agrees (14 of 15 negative; reviewed and merged) | "r = 0.597 / 0.707" lacks its population | Add "mean over 15 in-operon groups" |
| 3 Natural contrasts | Agrees (6 of 46 vs 201 of 1,270) | Omits the effective sample | Add "12 RT lineages" and "power" to the last cell |
| 4 Covariation | Agrees with the text as written; the text itself needs M1–M2 | "residual" undefined; 44 % is an upper bound (M2); permutation floor reached (M1) | "Mean MI residual 44 % at most (host-genus rung, includes a block of members without a valid genus), 0.07 % (RT identity ≥ 95 %); floor reached." *Not established:* "Absence of contacts: low power, coupling in a minority of lineages, aligned core excludes the Ec86 binding fragment." |
| 5 Published anchors | Agrees (12; 10) | No denominator (of 43,255 combinations; 175 references in chapter 4; 169 located); the 70 of 169 detection gap is in the text only | Add the denominators and cross-reference chapter 4 |

**Coverage.** Missing as rows: the recurrent-architecture result (928 and 216 windows) and the aligned-core limit (Ec86 255–320 outside the 191 states), which is stated only in row 4's last cell; the loss of 49 % of retrieval queries to genus validation. Adding one row "Recurrent neighbouring-protein arrangements: recur; no function or co-transcription shown; one near-clonal" would make the table complete.


## 5. Exact list of minimal corrections

| # | File : location | Change | N/O |
|---|---|---|---|
| 2 | Task C V2, l. 71–72, 363 | "co-observed" → "cluster-associated"; add "(about one third are exact co-occurring pairs)" | N |
| 3 | Task C V2, l. 73–79, 93 | State decoys as same-family, same-genus RNAs; "RNA families differ" → "RNA subtypes within a family differ"; add the 5-nearest-RT, partner-sharing-excluded ranking in one clause | N |
| 4 | Task C V2, l. 85, 91, 100–104 | "randomised" → "random-score check (0.490)"; "no interval computed on the validated set"; "both above" → "at least as high as"; delete the cluster-once sentence (or supply its table) | N |
| 5 | Task C V2, l. 85–91, 109 | Add that the 274-query design orders full sequence above length and 3-mer, and that OutgroupA is below chance | N |
| 6 | Task C V2, l. 299 | Replace "These are failures to detect" with the M1 wording (aggregate residual at the permutation floor; unexplained) | N |
| 7 | Task C V2, l. 273–276 and Fig. 3 caption | Single-linkage blocks; members without a valid genus form one block; 44 % is an upper bound; 25–54 % of rows are singletons at 95 % | N |
| 8 | Task C V2, l. 269–271 | Add group sizes, effective sequence number, alignment coverage and the planted-signal limit | N |
| 9 | Task C V2, l. 289 | "five of 18" → "four of 18 testable; one confounded with host lineage; none robust" | N |
| 10 | Task C V2, l. 234–236 | Delete or qualify the nucleic-acid-binding sentence | N |
| 11 | Task C V2, l. 229–233 | "opposite strand" → "opposite-strand RNA call of one CM family, relationship to the RT unresolved"; Type V "near-clonal" | N |
| 12 | Task C V2, l. 247, 250 | State the unit and annotation status of differing groups (D5); "12 RT lineages, 2 after removing same-genus pairs" | N |
| 13 | Task C V2, table rows 1, 3, 4, 5 | As in the table assessment above | N |
| 14 | Task C V2, §5.1 | State both populations: "43,255 (full release; 43,252 in the canonical set used in chapter 2)" (D1) | N |
| 15 | Task C V2, retrieval paragraph, "52 queries" | Add "three groups in two RNA families" | N |
| 21 | Task C V2, Fig. 3 | Replace panel (b) with singleton-block fractions per rung (existing `O09_block_structure.tsv`), or caption "9 of 20 rows return p = 1" | O |
| 22 | Task C V2, l. 292–297 | Name the 31-parameter figure as OutgroupA low-rank best case; say the co-change index has little resolution | O |
| 23 | Task C V2, §5.4 | Cite `sec:gc:units` for the 630 same-RT observation; cross-reference chapter 4 for the 89/175 recognition and the 70/169 gap | O |
| 24 | Task C V2, language-model paragraph | Add a pointer to chapter 6 or remove (not independently verified) | O |
| 27 | Ec86 sentence (Task C, l. 303–305) | After D3, say "thumb-domain fragment" and name the RNA used | O |

**Author decisions not made by me:** D1 population count (43,255 vs 43,252); D3 permission to read the Inouye 2004 page; D4 whether `targeted_v2` supports "WGR–HEAT-like"; D5 the source of "mostly general cellular functions". **New analysis:** none required; one optional script (retrieval restricted to exactly observed pairs, with intervals) if the retrieval claim is to stay prominent.

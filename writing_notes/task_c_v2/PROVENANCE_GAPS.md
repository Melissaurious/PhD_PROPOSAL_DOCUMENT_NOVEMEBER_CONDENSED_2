# Provenance record

## Checked against producing tables
70 checks, 0 mismatches (`NUMBER_VERIFICATION.tsv`; paths relative to the research REVIEW/ directory).
Eight producing tables were also byte-identical to their handoff copies.

## Taken from producer or review notes, not re-derived from a table in this pass
| Claim | Source |
|---|---|
| 9,306 outgroup-model and 1,285 PRTase-anchored combinations | EXPERIMENTAL_REFERENCE_CORRECTION_v2.md |
| 12 exact RNA matches, 10 with the assayed RT | same |
| 70 of 169 published ncRNAs without a CM call | HANDOFF_SCIENTIFIC_STATUS.md section 4 |
| Unit-weighted retrieval margin essentially unchanged | SCIENTIFIC_INTERPRETATION_ADDENDUM.md |
| 928 and 216 windows; 40 % identical gene set; three genera; domain similarities | corrigendum_v1, SUPERSEDED_CLAIMS_v2.md, reviewed chapter |
| Differing neighbour proteins mostly general functions | reviewed chapter |
| Five of 18 families with adequate cases | mi_pair F07 note |
| 191 profile states; 0 of 75 and 0 of 1,000; about 31 parameters per effective sequence | observed-pair feasibility notes |
| Learned-representation conclusion | EMBEDDING_RESOURCE_REVIEW.md |

## Not verified against the primary source
- Ec86 RNA-binding fragment, residues 255-320 (inouye2004): paper not re-read.
- khan2025 publication year convention.

## Items for the author
1. The database chapter's final table does not give the 43,255 exact combinations used here (it gives
   326,662 linked observations). An earlier canonical-retron count of exact combinations was 43,252.
   The populations have not been reconciled in this pass.
2. Resolved 2026-11-30: the three-panel Figure 2 was replaced after independent review
   (`review/TASK_C_V2_FIG2_CONGRUENCE_REVIEW.md`). The 0/9/6 support verdicts and the outside-operon
   mean checked in `NUMBER_VERIFICATION.tsv` are no longer quoted in the chapter.
3. The handoff status file gives 68 queries / 4 groups for the same-genus neighbour retrieval; the
   producing table gives 52 / 3, which the chapter uses.
4. "Five of 18 testable" includes one family (Type V) whose matching then failed.

## Update 2026-11-30 (review-fix round)
- **43,255 vs 43,252:** resolved as a definition difference (full release vs canonical set; `FINAL_HANDOFF.md` §2). Chapter now states both.
- **Ec86 255-320:** checked against the abstract of Inouye et al. 2004 by the independent reviewer (`TASK_C_V2_FINAL_REVIEW_AMENDMENTS.md` §3); sentence replaced with that text. I did not read the paper myself.
- **52 vs 68 queries:** chapter now says 52 queries in three groups from two RNA families (`P10_ablation_grid.tsv`); the cause of the earlier 68 remains undocumented.
- **Open, no text change:** D4 (HEAT wording) and D5 (annotation status of differing groups); see `DECISIONS_PENDING.md`.

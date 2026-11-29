# Figure handoff — RT–ncRNA learning chapter

**Target chapter:** `RETRON_DL_CORRESPONDENCE_UNIFIED_CONDENSED_2026_11_29.tex`  
**Supporting source:** `APPENDIX_DL_CORRESPONDENCE_SUPPORT_2026_11_29.tex`  
**Original source for producer-level detail:** `NOVEMBER_25_DL_PART.tex` and numerical result tables, scripts and scoring matrices on BORG/IBEX.

## Current visual material already in the main chapter

The original six-system YARA table is restored with organism, phylum, subtype, RT clade, protein length, YxDD position and RNA length. Existing **Figure `fig:6x6_similarity`** is the three-panel molecular-diversity comparison of RT alignment, RNA sequence similarity and RNAfold/RNAforester predicted-structure similarity. Preserve both unless a demonstrable numerical or presentation problem exists. These are *molecular characterization* illustrations, not compatibility readouts.

The nine-method summary in the main chapter (`tab:dl_method_summary_main`) already combines representations, fusion, reported learning objectives, checkpoint/corpus provenance and output types. The appendix has been condensed and no longer repeats that table. **Do not create a methods figure merely to duplicate it.**

## Essential new figure 1 — What did published protein–RNA predictors actually discriminate?

**Suggested title:** *Generic interaction scores do not consistently recover retron genomic partners.*

**Recommended layout:** Two closely integrated panels.

- **Panel A (data-based):** 6×6 protein-by-RNA score/rank grid for one transparently selected representative method or view, marking the six *nominated genomic pairs* by outlines and showing that 30 alternative pairs are **unmeasured**, not experimentally inactive. Include small row/column marginal tendencies or double-centred score residuals if source matrices make this legible. If raw scores have different meaning across methods, do not combine or average them.
- **Panel B (comparative):** The 13 distinct ranking views' per-RT cognate Recall@1, with the exact additive-score reference line at `1/6 = 0.1667`. The source chapter reports 8 at this value, 3 above and 2 below. Annotate the selection-aware joint label-permutation test (`p = 96/720 = 0.1333`); do not misrepresent an individual assignment rank as a p-value.

**Exact source requirements:** Recover the saved full-precision 6×6 outputs and the 13-view provenance. Reproduce ranking orientation, tie handling and any monotonically transformed display scores using source scripts. Do not reconstruct view-level values from percentages in the thesis. Choose the example view *before* seeing which offers a prettier positive result; declare selection rationale (e.g., illustrative dominant-molecule effect or highest apparent genomic alignment).

**Biological point:** A nominally pairwise scalar can mostly reflect a persistent RT/RNA tendency. This motivates controls for molecule effects and output scale before attributing model ranking to recognition.

**Proposed insertion:** Within `subsec:dl_result_two` or after its interpretation, before the start of Study II.

## Essential new figure 2 — What did conditional RNA learning recover, and what did not generalize?

**Suggested title:** *Conditional retron RNA likelihood recovers genomic associations, with limits to within-family discrimination and unseen-family transfer.*

**Recommended layout:** One figure with two panels.

- **Panel A — 400-locus paired comparisons:** Grouped dots or bars for RT-choice versus RNA-choice 2AFC under different-family and same-family alternatives, chance at 0.5. Values (mean ± SD across five model seeds):
  
  | Alternative | RT-choice | RNA-choice |
  |---|---:|---:|
  | Different retron family | 0.9839 ± 0.0013 | 0.9304 ± 0.0069 |
  | Same retron family | 0.8081 ± 0.0139 | 0.6035 ± 0.0067 |

- **Panel B — leave-one-family-out (LOFO):** For each withheld family, compare same-family RT-choice against the matched training-group removal control; chance at 0.5. Values (mean ± SD across three seeds):
  
  | Withheld family | LOFO | Matched removal |
  |---|---:|---:|
  | TypeIB1 | 0.6017 ± 0.0217 | 0.7419 ± 0.0084 |
  | TypeIIIA3 | 0.5363 ± 0.0274 | 0.6115 ± 0.0185 |
  | TypeIV | 0.5020 ± 0.0380 | 0.7136 ± 0.0348 |
  | TypeXIII_Mx65 | 0.6474 ± 0.0161 | 0.7391 ± 0.0241 |

**Essential qualifications:** These are *preferences for genomic pairings*, not biochemical activity, binding, specificity or verified RNA design. Seeds are repeated model runs, not independent biological replicates; the many pairwise alternatives reuse held-out loci. RT-choice and RNA-choice query different aspects of the conditional score `p(R|P)` and must remain visually distinct. Do not hide the matched controls. The model was trained on a **pilot 12,720-record genomic corpus**, not the final reconciled resource.

**Biological point:** Model conditioning carries useful correspondence information beyond broad family identity in represented families, but weaker RNA-choice and LOFO results constrain generalization.

**Proposed insertion:** After `tab:dl_study_b_retrieval` or at the end of `subsec:dl_conditional_lofo`.

## Optional, lower-priority schematic — Two distinct supervision targets

An explanatory diagram could connect **candidate native genomic association** (high-confidence but weakly supervised) to **measured RT-DNA product** (prospective quantitative functional readout), with the six-by-six pilot as a validation bridge. Label the six genomic pairs as *nominated*, and the 30 off-diagonals *activity unknown*; do not colour them as established negatives. This is useful only if the introductory text is difficult to follow in committee slides. It should not displace either essential result figure.

## Figure production and quality control

1. Recover original producer outputs, identifiers, source scripts and table definitions; independently recompute any visualized data from the numerical inputs. Do not use rounded text values when original precision is available.
2. Use the existing thesis visual convention (slate-blue/teal, legible dark labels, compact layout). Labels and captions should not contain file-system paths.
3. Keep counting units and denominators visible: six RTs and six RNAs for Study I; 400 held-out loci and repeated alternative comparisons for Study II; model seeds for error bars.
4. Deliver PDF or high-resolution vector/PNG panels, editable plotting script, source tables, and a 2–4 sentence caption separating result from biological limitation.
5. Do not insert `\\includegraphics` into the LaTeX until the figure files exist and the result audit passes. A reproducible figure with few readable panels is better than many exploratory visuals.

**Scientific priority if time is extremely limited:** Make the conditional-model result figure first (Panel A+B), followed by the published-predictor diagnostic figure. The restored YARA table and molecular-diversity panel already cover selection and sequence-level context.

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

**Selection and verification:** Use the four saved `CH2_native_6x6_gallery` views as candidates. The selection rule is **illustrative RT-wide/RNA-wide score dominance**, not highest apparent genomic alignment: among those four choose the view with the largest prespecified `max(SS_RT, SS_RNA)/SS_total` on its native output scale, with a deterministic tie-break and explicit model/arm/scale. State that the view illustrates a diagnostic, not the typical performance of all models. Record the chosen view and criterion **before redrawing**. Recover original full-precision 6×6 outputs and the 13-view provenance; reproduce direction, tie handling and transformations. Do not reconstruct rank-level values from rounded thesis percentages. Existing `CH2_retrieval_vs_additive_baseline` shows 18 numerical readings; re-cut to the 13 distinct rank-equivalent views and annotate `96/720 = 0.1333`.

**Biological point:** A nominally pairwise scalar can mostly reflect a persistent RT/RNA tendency. This motivates controls for molecule effects and output scale before attributing model ranking to recognition.

**Proposed insertion:** Within `subsec:dl_result_two` or after its interpretation, before the start of Study II.

## Essential new figure 2 — What did conditional RNA learning recover, and what did not generalize?

**Suggested title:** *Conditional retron RNA likelihood recovers genomic associations, with limits to within-family discrimination and unseen-family transfer.*

**Recommended layout:** One figure with two panels, clearly separated as **different evaluation populations**. Do not connect bars or calculate performance gaps across panels. The common 0.5 chance line does not make their biological populations exchangeable.

- **Panel A — 400-locus in-domain paired comparisons:** Grouped dots or bars for RT-choice versus RNA-choice 2AFC under different-family and same-family alternatives, chance at 0.5. Values (mean ± SD across five model seeds). State **139,172 ordered different-family comparisons** and **20,336 ordered same-family comparisons** (after excluding 92 identical-ncRNA comparisons). These reuse the 400 loci; comparisons are not independent. In the test population, 19.5% of rows have a same-family neighbour at ≥0.9 sequence containment **within the test set**, an evolutionary-dependence caveat, not evidence of train/test leakage:
  
  | Alternative | RT-choice | RNA-choice |
  |---|---:|---:|
  | Different retron family | 0.9839 ± 0.0013 | 0.9304 ± 0.0069 |
  | Same retron family | 0.8081 ± 0.0139 | 0.6035 ± 0.0067 |

- **Panel B — held-out-family evaluation (LOCO in producer artefacts):** For each family plot the held-out-family arm against the **group-matched control (evaluation family still represented in training)**. This control matches the number of genomic training groups removed, **not** the number of training rows. The figures below are mean ± SD across three model initialisations for one removal draw per main arm, **not** across independent training-sample draws:

  | Withheld family | Held-out-family LOCO | Group-matched control |
  |---|---:|---:|
  | TypeIB1 | 0.6017 ± 0.0217 | 0.7419 ± 0.0084 |
  | TypeIIIA3 | 0.5363 ± 0.0274 | 0.6115 ± 0.0185 |
  | TypeIV | 0.5020 ± 0.0380 | 0.7136 ± 0.0348 |
  | TypeXIII_Mx65 | 0.6474 ± 0.0161 | 0.7391 ± 0.0241 |

  Groups removed were equal between paired arms (63, 95, 48, 64 respectively), but rows removed could differ substantially (TypeIB1: 454 LOCO vs 285 group-matched). The group-matched TypeXIII_Mx65 arm retained 282 of 315 family training rows (33 family rows happened to be removed), so 'family left in training' is literal but does **not** mean every family row was kept. Flag the unexplained `rand_TypeIV_s2` validation-loss outlier rather than smoothing it away. Add the separately drawn **TypeIB1 row-matched control: 0.7113 ± 0.0260** as an additional marked point; this control exists for TypeIB1 only and has **three independent removal draws**, revealing greater sampling variation than fixed-draw seed SD.

**Essential qualifications:** Scores are preferences for genomic partner assignments, not measured biochemical activity, binding or functional specificity. Panel A has 400 held-out loci plus reused alternative comparisons; Panel B has separate family-specific test matrices of 114², 82², 78² and 73² evaluations. **Never draw a direct cross-panel difference** (e.g. 0.8081 minus 0.6017). RT-choice and RNA-choice must remain distinct. The five-seed/three-seed error bars are **initialisation variability conditional on the fixed split**, not uncertainty in sampling a new retron population. Panel B group matching controls for the number of removed genomic groups, **not removed rows or phylogenetic independence**. The model was trained on the **12,720-record pilot corpus**, not the final reconciled resource. Producer vocabulary is LOCO; use it consistently in figures and captions, explaining the specific family-withholding procedure rather than assuming the acronym is self-explanatory.

**Existing plates to reuse/repair:** `F3_same_vs_different_family_both_directions.{pdf,png}` needs denominator/independence labels; `F4_heldout_family_and_ablations.{pdf,png}` panel (a) needs control naming, sampling caveat and a distinct row-matched TypeIB1 marker. `CH2_native_6x6_gallery.{pdf,png}` and `CH2_retrieval_vs_additive_baseline.{pdf,png}` exist according to the BORG session audit and should be adapted rather than rebuilt from scratch.

**Biological point:** Conditioning carries information about genomic correspondence within represented families. Held-out-family LOCO results are lower than controls matched only on removed *groups*, with remaining row-count and sampling confounders; they do not estimate an isolated effect of family exclusion.

**Proposed insertion:** After `tab:dl_study_b_retrieval` or at the end of `subsec:dl_conditional_lofo`.

## Optional, lower-priority schematic — Two distinct supervision targets

An explanatory diagram could connect **candidate native genomic association** (high-confidence but weakly supervised) to **measured RT-DNA product** (prospective quantitative functional readout), with the six-by-six pilot as a validation bridge. Label the six genomic pairs as *nominated*, and the 30 off-diagonals *activity unknown*; do not colour them as established negatives. This is useful only if the introductory text is difficult to follow in committee slides. It should not displace either essential result figure.

## Figure production and quality control

1. Recover original producer outputs, identifiers, source scripts and table definitions; independently recompute any visualized data from the numerical inputs. Do not use rounded text values when original precision is available.
2. Use the existing thesis visual convention (slate-blue/teal, legible dark labels, compact layout). Labels and captions should not contain file-system paths.
3. Keep denominators visible: six RTs/six RNAs for Study I; 400 reused loci and 20,336/139,172 ordered comparisons in Study II Panel A; separate per-family matrices in Panel B. Label seed SD as conditional initialisation variation, and show the TypeIB1 independently redrawn row-matched reference.
4. Deliver PDF or high-resolution vector/PNG panels, editable plotting script, source tables, and a 2–4 sentence caption separating result from biological limitation.
5. Do not insert `\\includegraphics` into the LaTeX until the figure files exist and the result audit passes. A reproducible figure with few readable panels is better than many exploratory visuals.

**Scientific priority if time is extremely limited:** Make the conditional-model result figure first (Panel A+B), followed by the published-predictor diagnostic figure. The restored YARA table and molecular-diversity panel already cover selection and sequence-level context.

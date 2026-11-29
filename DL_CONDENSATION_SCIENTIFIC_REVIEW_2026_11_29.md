# Scientific editorial review — merged retron compatibility / deep-learning chapter
29 November 2026

## How to use this document

This Markdown file is an **editorial and research-decision note**, not a chapter to insert with `\\include{}`. Read it while reviewing the main .tex and mark which optional figures, appendix transfers and future-work proposals you accept. The condensed LaTeX is the thesis narrative; the appendix holds supporting methods. You do **not** need to perform every suggested analysis before using the chapter.

**Revision on 29 November 2026:** The main LaTeX file was updated after feedback to foreground the scientific value of genomically inferred native retron pairing as **weak supervision**, and to compare its target with eCLIP- and structure-derived evidence. It now identifies the OpenCRISPR adaptation as a **pilot** on a genomic association corpus, not as training on the finalized curated database. Existing within-family, protein substitution, leave-one-family-out and matched-removal controls remain credited as completed work. The proposed future analyses seek to strengthen independence and biological interpretation rather than imply these previous controls were absent.

### Decision boundary: what can be assumed from strong retron evidence?

- Reliable RT and ncRNA annotations plus consistent genomic context may justify *high-confidence candidate native correspondence*; they are appropriate for probabilistic/weakly supervised learning if confidence flags and alternate interpretations remain accessible.
- Productive RT-DNA synthesis is a reasonable biological working hypothesis for canonical retrons, **not a ground-truth label for every candidate**; direct recognition or binding is also not established by proximity alone.
- Selectivity/orthogonality depends on outcomes of **alternative RT--RNA combinations** and cannot be deduced even if all six native pairs synthesize RT-DNA.
- Relative to eCLIP or structures, retron genome mining offers a different combination of scale, model-specific biological context and annotation uncertainty. Avoid unsupported global rankings of dataset quality or using a context-free number for "all PDB protein--RNA complexes."

### Reading the results and planning what to do next

The main text retains short explanations of the additive decomposition, score-scale dependence, genomic retrieval and joint permutation calibration, followed by the conditional model's pretraining benefit, protein-substitution control, same/different-family and two-direction 2AFC results, and matched leave-one-family-out checks. Method-version conventions, selected fold and padding audits, family-specific controls and auxiliary-objective qualifications are retained concisely in the appendix; the complete historical investigation remains in `NOVEMBER_25_DL_PART.tex`. No claim that these details are unimportant is implied by their location.

**The central lesson is not that these analyses prove a novel architecture is needed.** They identify useful design and evaluation standards for a future retron-specific model: separate molecule-wide from partner-dependent effects; choose the learning label corresponding to the biological target; control family identity and homology; evaluate both conditional choice directions; and reserve direct functional specificity claims for measured assays. These may be achieved with adapted or new models.

**Protein versus RNA weighting:** variance across six protein rows and six RNA columns describes variation in a *score matrix*, not internal parameter weights, causal modality importance or recognition strength. The RNA-choice/RT-choice asymmetry similarly does not assign biological importance to either molecule. If this becomes a research question, use controlled ablations and task-specific predictive performance, not a ratio of additive variance shares.

The existing within-family choice comparison **already addresses broad family identity**; the proposed additional work is to examine residual within-family homology, correlated sequence composition and shared cassette history using the reconciled dataset, explicitly as *future work*. The six-system assay is a useful independent functional benchmark if completed, but 36 reactions are far too few to independently train a general-purpose deep learning activity predictor.

## What was inspected and what was not

Read directly from the default branch of `Melissaurious/PhD_PROPOSAL_DOCUMENT_NOVEMEBER_CONDENSED_2`:

- `YARA_6x6_refined.tex` (182 lines)
- `NOVEMBER_25_DL_PART.tex` (1,446 lines)
- `CONDENSE_INTRO_28_NOV.tex` (395 lines, with emphasis on `sec:retron-thesis-rationale`)
- `Thesis.tex` (existing includes, packages, appendix order)
- `References.bib` (existing keys and duplicates)
- Selected public publisher/preprint records for the bibliography candidates.

I deliberately **did not use `DL_CHAPTER_DRAFT.md`** to construct this version, as requested. Numerical results are carried from the two requested LaTeX source chapters; I did not independently run models or reopen all upstream receipt files. Therefore this is a scientifically critical *editorial integration*, not an independent numerical audit.

## New deliverables

1. `RETRON_DL_CORRESPONDENCE_UNIFIED_CONDENSED_2026_11_29.tex` — the revised unified chapter, now including the restored full YARA system table, compact nine-method table and a consolidated final experimental-implications section.
2. `APPENDIX_DL_CORRESPONDENCE_SUPPORT_2026_11_29.tex` — supporting analyses, methods, sensitivity checks, old panel provenance, and proposed assay controls.
3. `DL_BIBLIOGRAPHY_CANDIDATES_2026_11_29.bib` — 19 method/representation and evidence-source entries, with publisher-verified authors added where available.
4. `References_CLEANED_2026_11_29.bib` — non-destructive, single-entry-per-key copy of the original bibliography.
5. `DL_REFERENCES_AND_BUILD_AUDIT_2026_11_29.md` — current bibliography, `?` diagnostics, figure availability and outstanding source checks.
6. `DL_FIGURE_REQUESTS_BORG_2026_11_29.md` — scoped source-grounded requests for two high-priority scientific figures.
7. This review and integration guide.

The original `YARA_6x6_refined.tex` and `NOVEMBER_25_DL_PART.tex` files are unchanged. `Thesis.tex` **has now been updated** to compile the unified chapter, DL appendix and additional bibliography.

## The intended scientific story (five steps)

**(1) Biological question:** Can naturally associated RT--ncRNA partners be learned from sequence and genomic data, and what would be required to predict *functional* pairing? This follows the thesis rationale (`sec:retron-thesis-rationale`) and molecular characterisation chapters, without repeating their RT motif, RNA architecture or database methods.

**(2) Small testbed:** Six divergent retrons provide a complete 6×6 combination *input space*, but only six nominated genomic associations. The other thirty combinations are unmeasured, not nonfunctional; genomic labels are not enzyme-activity labels.

**(3) Study I — published protein--RNA methods:** We first asked how the released scores behaved, not which method was "best." The essential observations are (i) many outputs dominated by RT or RNA main effects, (ii) a prediction's numeric scale can alter a decomposed "pair effect" without changing rankings, and (iii) the best genomic-alignment result did not survive a jointly calibrated selection test (96/720, p=0.1333). Some methods are also limited by checkpoint, variant or padding sensitivity. This supports caution in *transfer interpretation*, not a verdict that the methods failed their own tasks.

**(4) Study II — conditional retron RNA model:** A protein-conditioned generator uses known genomic pairs without artificially calling the other combinations negatives. The adapted model responds to the conditioning RT and gives 0.8081 same-family RT-choice 2AFC (against chance 0.5) but only 0.6035 RNA-choice. Four held-out-family tests perform worse than matched controls. This is a promising correspondence result with an evolutionary-generalisation limit, *not functional specificity or demonstrated RNA design*.

**(5) Experimental connection:** A replicated, controlled, full cross-combination RT-DNA activity matrix would test product formation, selectivity and cross-reactivity; later it could provide the right target for a retron-specific model. The chapter therefore ends with biological tests and falsifiable analysis priorities, not a DL leaderboard.

## Main-text versus appendix decisions

| Item | Location | Scientific reason |
|---|---|---|
| Main question, provenance/limits of six-system panel | Main | Defines what labels exist |
| Original eight-column six-system YARA table | Main | Retains organisms, subtypes, RT clades, YxDD positions and sequence lengths |
| Existing three-panel molecular-diversity figure (F3) | Main for now; option to demote later | Shows no close RT neighbours; proves what panel does and does not test |
| Sequence-alignment parameters, RNA control comparisons, exact RNAforester p-value | Appendix | Original system table is in the main chapter; additional analytical detail is supporting evidence |
| General PURE/T7 illustration (`in_vitro_methods.png`) | Hidden | Generic panel shows capped/polyadenylated mRNA; may mislead about retron ncRNA transcription |
| Six by six *conceptual* genomic-label / unknown-outcome diagram | **New proposed main figure** | Visually prevents the common error "off-diagonal = negative" |
| Combined nine-method representation/objective/execution table in main; no duplicate table in appendix | Main | The supplement retains only version/scoring conventions and auditable model sensitivity results |
| Brief prose on composition / learned embeddings / structure / fusion | Main | Explains representation **principles**, not just tool names |
| Mathematical main-effects/pair-residual equation | Main | Essential to interpret the chosen analysis |
| Gaussian beta null and exact variance-share conventions | Appendix | Required for detailed reproducibility, not for basic biological inference |
| Probability–logit scale illustration | One main-text example; detailed numbers appendix | Shows why a pair-share bar is not a modality weight |
| Recall@1 exact additive reference | Main | Necessary, easy to explain (1 of 6 without RT discrimination) |
| Enumerated 720 matching / global relabelling | Main result and short method; detailed table appendix | Important correction against apparent single best method |
| All method-wise rankings, reversal counts, 5-fold spreads | Appendix | Descriptive inventories do not strengthen biological conclusion |
| Partner-swap invariance | Main, one interpretive paragraph | Describes whether pair information enters representation at all |
| Padding audit and exact tensor-stage percentages | Appendix | Useful, but not a functional argument |
| Conditional model dataset, label origin, group split and exact duplicates | Main compactly | Critical to interpretation |
| Within- vs between-family 2AFC and both choice directions | **Main** | Central correspondence result |
| Matched four-family exclusions | Main conclusion; complete 4-row table appendix | Tests the most serious generalisation claim |
| RNA structure auxiliary and contrastive objective experiments | Appendix | Unresolved confounding; should not become a "structure is unimportant" claim |
| Assay controls and what they rule out | Main compactly; appendix for details | Biological bridge to what makes a useful model |

## Recommended figures, in order of importance

For concrete producer instructions, source checks and values, use **`DL_FIGURE_REQUESTS_BORG_2026_11_29.md`** (the authoritative, updated handoff).

**Priority 1 — Conditional correspondence and generalization (essential):** Combine in-domain 2AFC RT-choice/RNA-choice (same and different family) with the four leave-one-family-out versus matched-removal comparisons in one figure. The 0.5 chance line, seed error bars and genomic-label-versus-function distinction must remain explicit.

**Priority 2 — Published-predictor diagnostic (essential):** Show how 6×6 outputs may depend on RT/RNA-wide preferences and how 13 genomic retrieval views compare with the additive Recall@1 reference `1/6`, alongside the selection-aware joint relabelling result `p=0.1333`. Build from the original full-precision matrices, not from rounded thesis values.

**Optional — Genomic labels versus functional activity:** A small 6×6 conceptual diagram showing six nominated genomic pairs and thirty off-diagonal *activity-unknown* combinations, with a separate prospective RT-DNA readout layer. Useful in a mid-evaluation talk but not a substitute for results figures.

**Already retained:** The molecular-diversity Figure F3 and original six-retron YARA summary table. No extra display is needed just to repeat the method overview.

### Figures deliberately not required in the main chapter

- The generic in-vitro preparation illustration.
- All native 18 score matrices.
- Multiple representations of nearly the same pair-residual analysis.
- Positional partner-swap profile scores, attention padding, and five-fold variability panels.
- An elaborate network attention flow diagram unless it explains an actual result.
- Generative *design* examples when experimental activity of generated RNAs was not measured.

## Three analyses worth prioritising, and their controls

**Priority A — isolate genuine protein conditioning and pair information.** On a *held-out*, family-aware set, compare the conditional model against (i) an RNA-only/unconditioned sequence model or a controlled protein-removed baseline, (ii) an RT from the same family matched for relevant homology, and (iii) an RT from another family. Report both RT-choice and RNA-choice and explicitly analyse within-family pair residuals or matched preference margins. A zeroed protein embedding is a useful software diagnostic but is off-distribution and not sufficient as the only no-conditioning control. Examine whether the 0.8081 within-family RT-choice persists after controlling RT/RNA homology and family/clade dependence; simple 2AFC >0.5 is not enough to infer recognition.

**Priority B — independent evaluation and uncertainty at the *locus* level.** Remove or separately report the 16 byte-identical training-pair duplicates in the 1,268-record test set, check near-duplicate protein/RNA overlap with chosen similarity thresholds, and compute uncertainty with resampling that respects loci or independent sequence/family groups rather than treating 20,336 same-family pairwise comparisons as independent observations. Do not choose the grouping threshold after looking at performance. Distinguish genuinely family-excluded from merely grouped test data.

**Priority C — experimental readout feasibility before claims of orthogonality.** Validate the expression, RNA preparation and RT-DNA product-detection workflow on cognate positives first, establishing recovery, reproducibility and detection limits. If the complete 36-cell study is technically feasible, measure each combination with comparable controls; if not, choose a *prospective*, biologically informative subset with divergent and closely related alternatives. Negative experimental labels require *measured absence above an established detection threshold*, not simply genomic non-association. Even a productive but promiscuous RT is functionally different from a selective one.

These are priorities for follow-up, not completed analyses. The primary committee-visible output should be a defensible measurement question, not additional model-count tables.

## What "protein versus RNA importance" can and cannot mean

An RT score-variance share of 80% says that most variation *among these six RT rows on this output scale* is explained by an RT-wide term. It does **not** say the neural network gives 80% of its attention, parameter weights, or causal responsibility to the protein. Such quantities are not interchangeable. Likewise, an NLL change after RT substitution measures protein *dependence* of predictions, not a causal estimate of binding.

To make a meaningful comparison, predefine the specific target and perform matched perturbations or controlled ablations (protein input vs RNA context, length/composition-preserving controls), then measure how the loss or partner-choice decision changes. In the future, motifs, domains, known RT catalytic/recognition regions, a1/a2, msr/msd, RNA secondary structure and sequence boundaries can be evaluated as *biologically anchored hypotheses*. Do not infer biological mechanism directly from transformer attention.

## The highest scientific risks in the current evidence

1. **Genomic association ≠ enzyme functionality.** All off-diagonals remain unmeasured in the thesis source. The 6×6 is currently primarily a *computational input panel* and a *planned experiment*.
2. **The 400×400 score matrix is not 160,000 independent tests.** Pairwise comparisons reuse 400 loci; the quoted seed SDs describe training randomness.
3. **Group-disjoint ≠ sequence-independent.** The conditional model's recorded exact train/test duplicates and homology exposure must remain visible.
4. **Within-family retrieval ≠ functional recognition.** A family- or evolution-related signal may remain without a biochemical determinant.
5. **No valid causal modality weights measured.** Variance shares, attention mass, feature importance, partner swap sensitivity and learnable parameters are different quantities.
6. **Transferring reported prediction accuracy is ungrounded.** Several methods have mismatched output classes and negative definitions; comparisons here are descriptive transfer probes.
7. **Source citation gaps.** The original 1,446-line DL file uses just one explicit `\cite{ruffolo2025design}` call, despite naming many published models.
8. **Duplicate bibliography keys have been bypassed for the thesis build.** The original `References.bib` contains 21 repeated keys; a cleaned 103-entry copy is now loaded by `Thesis.tex`. Some distinct keys may still refer to the same publication, and provenance differences (e.g. `buffington2024`/`buffington2025`) warrant later review.

## Bibliography and verification notes

The bibliography addendum also cites primary eCLIP and PDB sources to clarify different evidence classes, and provides proposed citations for ESM-2, ProtTrans/ProtT5, DNABERT-2, RNA-FM, IPMiner, ZHMolGraph, CORAL, lncrnaPI, SeqMG-RPI, ProRB, RPcontact, RPFace, ViennaRNA, RNAforester and ProteinBERT. It preferentially records DOI/publisher links, with previously incomplete author names filled where verified. The original RNA-FM paper is now cited separately from the later RhoFold+ study. The existing `ruffolo2025design` entry was already present and agrees with the Nature paper DOI 10.1038/s41586-025-09298-z. The six-system/YARA section's original citations to Inouye, Mestre, Khan and Buffington are already in the main bibliography.

Before acceptance: (i) audit inherited bibliography metadata and any final versions superseding bioRxiv drafts; (ii) resolve the exact executed `RPIPred` release-to-paper provenance, without conflating it with older SVM-based `RPI-Pred`; (iii) confirm lncrnaPI variant mapping; (iv) check the Cxx1 transcript boundary (122 versus 142 nt in historical materials); and (v) inspect the full Overleaf/BibTeX build logs if any `?` markers persist. See `DL_REFERENCES_AND_BUILD_AUDIT_2026_11_29.md`.

## Current thesis integration (completed in GitHub)

`Thesis.tex` now compiles `RETRON_DL_CORRESPONDENCE_UNIFIED_CONDENSED_2026_11_29.tex` in place of the two archived sources. The archive includes remain commented out. The bibliography command references the new `References_CLEANED_2026_11_29.bib` plus `DL_BIBLIOGRAPHY_CANDIDATES_2026_11_29.bib`, preserving the original `References.bib` unchanged. Under `\\appendix`, the active `\\include{APPENDIX_DL_CORRESPONDENCE_SUPPORT_2026_11_29}` is present.

The additional file is a **concise supplementary chapter**, not a literal transfer of every paragraph from the 1,446-line original. It retains sequence-comparison controls, method-version/scoring conventions, score-decomposition and relabelling checks, selected checkpoint/padding audits, family-exclusion results and activity-assay controls. The now-comprehensive methods table appears only in the main chapter. The full original LaTeX remains available for provenance.

The restored full YARA table is preserved in the main chapter and its duplicate was removed from the supplement. Appendix C now places F03 directly in the RT-family discussion using a non-floating landscape figure, and all four active appendices have been edited for concision while preserving supporting tables and necessary denominators. The unresolved RPIPred paper-to-code mapping is now an internal bibliography TODO in the supplement, not reader-facing scientific text. There is no separate final `Conclusions` heading; outcomes and next tests are consolidated within the final experimental-implications section.

The new figures have **not** been generated or inserted. Static checks of the active thesis found no missing labels, citation keys or current image assets, and no duplicate bibliography keys after cleanup. A full thesis build and independent numerical producer audit have not been completed. See the separate build audit for `?` troubleshooting.

## Scope of this review

The manuscript makes a more coherent story by keeping the `why` before each analysis. This is not a thesis-wide audit, a DL methodology review of the literature, an independent rerun of numerical receipts, or a demonstration that the assay works. Those distinctions should be retained for the committee.

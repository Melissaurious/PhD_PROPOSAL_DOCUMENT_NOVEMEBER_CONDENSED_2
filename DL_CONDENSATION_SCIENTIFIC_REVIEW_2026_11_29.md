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

The main text retains short explanations of the additive decomposition, score-scale dependence, genomic retrieval and joint permutation calibration, followed by the conditional model's pretraining benefit, protein-substitution control, same/different-family and two-direction 2AFC results, and matched leave-one-family-out checks. Full method inventories, fold and seed comparisons, padding audits, auxiliary objectives and numerical sensitivity studies are in the appendix. No claim that these details are unimportant is implied by their location.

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

1. `RETRON_DL_CORRESPONDENCE_UNIFIED_CONDENSED_2026_11_29.tex` — a 477-line unified chapter; replaces the two old includes, not an additional include.
2. `APPENDIX_DL_CORRESPONDENCE_SUPPORT_2026_11_29.tex` — supporting analyses, methods, sensitivity checks, old panel provenance, and proposed assay controls.
3. `DL_BIBLIOGRAPHY_CANDIDATES_2026_11_29.bib` — 18 new method/representation and evidence-source citations; metadata gaps are explicitly marked.
4. This review and integration guide.

The original files and `Thesis.tex` are unchanged.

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
| Six-row system-length/subtype table | Main | Enough to understand the comparison |
| Existing three-panel molecular-diversity figure (F3) | Main for now; option to demote later | Shows no close RT neighbours; proves what panel does and does not test |
| Organism, RT clade, YxDD positions, aligner parameters, exact RNAforester p-value | Appendix | Important provenance, not needed for the methodological argument |
| General PURE/T7 illustration (`in_vitro_methods.png`) | Hidden | Generic panel shows capped/polyadenylated mRNA; may mislead about retron ncRNA transcription |
| Six by six *conceptual* genomic-label / unknown-outcome diagram | **New proposed main figure** | Visually prevents the common error "off-diagonal = negative" |
| Full 9-method input/fusion/output table | Appendix | A long tool taxonomy obscures the question |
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

**Figure 1 — The evidence and assay-design schematic (must add).** A 6×6 matrix with rows as RTs, columns as ncRNAs. Six genomic diagonals labelled "genomic association" (NOT "active"), thirty other cells labelled "unmeasured"; use a second, empty functional-readout layer showing intended future RT-DNA quantification. A legend must separate genomic status from assay activity. Include the positive and negative assay controls below, if legible. This one figure could replace considerable prose and should be the first figure a non-DL committee member sees.

**Figure 2 — Conditional genomic retrieval (must add).** Paired bars or points for 2AFC, contrasting RT-choice with RNA-choice and same-family with different-family comparisons. Display all five seed values if available, else state explicitly that whiskers are seed SD and do not imply biological independent replication. Chance line 0.5. Do not use a precision-recall interpretation of these numbers.

**Figure 3 — Leave-one-family-out matched controls (strongly recommended).** Four families, with a joined pair of points for excluded-family versus group-matched record-removal control, from the original 3-seed means. Make clear each comparison uses the *same held-out evaluation loci*, but different families have different evaluation sets. This is a better generalisation display than another panel of in-domain performance metrics.

**Figure 4 — What determines a model score? (optional, useful only if clearly defined).** Show a compact representative example of RT effect, RNA effect, residual on a named native score scale, next to an illustrative 6×6 score matrix. Keep the text "variance of outputs over these six RTs and RNAs — NOT internal learned weights". Include the p=0.1333 joint-label result near the figure or in a short table. Avoid a many-method bar leaderboard.

**Existing Figure F3 — molecular diversity (secondary importance).** Useful but could be reduced if the thesis already presents RT/RNA molecular characterisation with stronger figures. It supports the **limitation** that the panel lacks close neighbours, not a claim of orthogonality.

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
8. **Some existing bibliography keys are duplicated.** `References.bib` includes repeated entries (e.g. `mestre2020` and `millman2020`) and two `buffington2024`/`buffington2025` records referencing the same DOI but with inconsistent author/version details. Clean these globally before final submission.

## Bibliography and verification notes

The bibliography addendum also cites primary eCLIP and PDB sources to clarify different evidence classes, and provides proposed citations for ESM-2, ProtTrans/ProtT5, DNABERT-2, RNA-FM, IPMiner, ZHMolGraph, CORAL, lncrnaPI, SeqMG-RPI, ProRB, RPcontact, RPFace, ViennaRNA, RNAforester and ProteinBERT. It preferentially records DOI/publisher links, with missing author names marked instead of guessed. The existing `ruffolo2025design` entry was already present and agrees with the Nature paper DOI 10.1038/s41586-025-09298-z. The six-system/YARA section's original citations to Inouye, Mestre, Khan and Buffington are already in the main bibliography.

Before acceptance: (i) complete missing author lists; (ii) verify whether newer final versions supersede cited bioRxiv drafts; (iii) resolve which scientific publication corresponds to the `RPIPred` release (it must not be conflated with older `RPI-Pred`); (iv) reconcile CORAL and lncrnaPI exact released version/feature mapping; (v) check the Cxx1 transcript boundary (122 vs 142 nt in historical materials); and (vi) compile with all citations and source-figure paths resolved.

## Safe integration in Thesis.tex (no files were overwritten)

Replace

```tex
\include{YARA_6x6_refined}
\include{NOVEMBER_25_DL_PART}
```

with

```tex
\include{RETRON_DL_CORRESPONDENCE_UNIFIED_CONDENSED_2026_11_29}
```

Then change `\bibliography{References}` to `\bibliography{References,DL_BIBLIOGRAPHY_CANDIDATES_2026_11_29}` for a trial build (or append unique entries directly to `References.bib`). Under `\appendix`, include:

```tex
\include{APPENDIX_DL_CORRESPONDENCE_SUPPORT_2026_11_29}
```

Do not compile both the old and new chapters together: several labels are intentionally preserved. The figure `F3_molecular_diversity_revised_molecule_colours_amber.png` already exists in the repository. The new concept/retrieval/generalisation figures are **not** created here; the text does not claim they are included. Check all references after integration.

## Scope of this review

The manuscript makes a more coherent story by keeping the `why` before each analysis. This is not a thesis-wide audit, a DL methodology review of the literature, an independent rerun of numerical receipts, or a demonstration that the assay works. Those distinctions should be retained for the committee.

# One Overleaf Main document for the complete presentation guide

**Recommended for studying everything in one PDF:** set `PRESENTATION_STUDY_GUIDE_MAIN_PRACTICE_V2.tex` as the Overleaf Main document.

That main now includes **all 31 current and historical study-guide modules** in three explicitly marked parts, with a front-page reader map explaining what to study versus project:

- **Part I — Current reviewed slides and speaking explanations:** 15/18-slide selection maps, committee review, retron mechanism and hypotheses, database, RT, ncRNA, native correspondence, DL Studies I/II, proposed RT-DNA experimental matrix, synthesis.
- **Part II — Scientific reference:** the original ten detailed explanatory chapters, in biological order, for methods, rationale, exact evidence boundaries, experimental design and committee questions.
- **Part III — Historical alternatives:** prior practice notes, older ready-to-present scripts, expanded workbook and original talk plans. These are preserved for reference, **not** automatically added to the projected talk.

All content is pulled into the same compiled document through existing `\include{...}` modules. **No thesis source chapters or original script modules were overwritten by this change.** `PRESENTATION_REFINED_SLIDES_MAIN_2026_12_01.tex` remains an optional **shorter PDF** containing only the reviewed slides and their scripts. Both are report-class study documents, not final Beamer slides.

**Overleaf:** Pull/sync GitHub, choose Practice V2 in Menu → Main document, then compile and use the table of contents to navigate. This is a much longer compilation than the focused guide; final rendering has not been verified in Overleaf.

---
# Current presentation guide — consolidated reading order (1 December 2026)

**Use [`PRESENTATION_REFINED_SLIDES_MAIN_2026_12_01.tex`](../PRESENTATION_REFINED_SLIDES_MAIN_2026_12_01.tex) as the Overleaf Main document for slide refinement and study.**

This is now the **single curated route**: (1) biological question and hypotheses, (2) database and the three distinct populations, (3) RT molecular characterization, (4) ncRNA characterization, (5) native RT–ncRNA correspondence, (6) generic protein–RNA predictors, (7) RT-conditioned RNA modelling, and (8) functional RT-DNA experiment and synthesis. The opening `00K` section contains a **15-slide selection guide** and optional/backup choices.

Each subject module is placed next to its scientific figures and contains short material for the slide, a first-person explanatory script, the main control, and the inference boundary. The scientific distinction is **genomic co-association ≠ binding ≠ productive RT-DNA synthesis**. Figures labelled conceptual are not experimental data; Task B F-1 is still marked as a draft.

**Retained but not the current reading route:** `PRESENTATION_STUDY_GUIDE_MAIN_2026_12_01.tex` is the longer archive that deliberately includes earlier slide attempts, workbooks, and ten original background chapters. `PRESENTATION_STUDY_GUIDE_MAIN_PRACTICE_V2.tex`, `PRESENTATION_SCRIPTS_ONLY_MAIN_2026_12_01.tex`, and the original `00A`–`00J` sections are historical alternatives, not additional material to append to the focused guide. No thesis chapter was edited during this consolidation.

**Sources:** `RT_MOLECULAR_CHARACTERIZATION_V2.tex`, `ncRNA_MOLECULAR_CHARACTERIZATION__FINAL_ITERATION.tex`, `TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex`, `RETRON_DL_CORRESPONDENCE_UNIFIED_CONDENSED_2026_11_29.tex`, the compact database chapter, and the published biology/reference literature in the bibliographies. The long source manuscripts carry the full denominators, caveats and methods; the focused guide is for building and rehearsing slides.

**Independent reviewer:** see `PRESENTATION_INDEPENDENT_REVIEW_BRIEF_2026_12_01.md` in the repository root. Review the curated main document, not all historical masters, and deliver critique before making competing edits.

---

## Historical creation notes (retained for provenance)
# New: ready-to-present characterization and DL speaking scripts

**Fastest option for current slide creation:** set Overleaf Main document to \`PRESENTATION_SCRIPTS_ONLY_MAIN_2026_12_01.tex\`. It compiles **only** the five new ready-to-present sections, with explicit slide wording, figures, tables, and scripts:

1. \`00F_READY_SLIDES_RT_WITH_SCRIPT.tex\`
2. \`00G_READY_SLIDES_NCRNA_WITH_SCRIPT.tex\`
3. \`00H_READY_SLIDES_CORRESPONDENCE_WITH_SCRIPT.tex\`
4. \`00I_READY_SLIDES_DL_STUDY_I_WITH_SCRIPT.tex\`
5. \`00J_READY_SLIDES_DL_STUDY_II_WITH_SCRIPT.tex\`

**Complete original main:** \`PRESENTATION_STUDY_GUIDE_MAIN_2026_12_01.tex\` also includes these five modules at the beginning, then retains all previously created presentation workbooks and all ten original deep scientific chapters. Nothing was removed.

A source-level check found all nine referred-to existing figures in the repository and matched LaTeX environment delimiters inside all five new modules. The final Overleaf rendering remains to be checked locally.

---

# Expanded presentation workbook update — 1 December 2026

**Use the existing main file:** `PRESENTATION_STUDY_GUIDE_MAIN_2026_12_01.tex`.

It now begins with **three new detailed expansion chapters**, before the earlier concise 16-slide workbook and before all ten unchanged scientific study chapters:

- `00C_EXPANDED_TALK_FLOW_AND_DATABASE.tex`: expanded **29-slot** presentation flow; editable professor language/RT-pair analogy; four fully explained database slides (mining pipeline, units and redundancy, tool concordance/RNA recovery, genomic architecture/downstream data).
- `00D_DL_STUDY_I_SLIDES_AND_EQUATIONS.tex`: six deeper DL Study I sections, covering why each evaluation was designed, full-factorial model grid, representations and fusion, additive score model, Recall@1/MRR, and all 720 assignments plus selection correction.
- `00E_DL_STUDY_II_AND_FUNCTIONAL_LINK.tex`: four deeper DL Study II sections (conditional objective/NLL, RT conditioning and pretraining, same-family 2AFC, family exclusion), with a synthesis and explicit link to functional assay design.

These are **proposed slide contents and speaker explanations, not completed slides**. Show only the equations and figures that help your audience; use the remaining derivations as speaker preparation or backup. The older 16-slide route is a compressed alternative, not a conflicting scientific version.

Source-level audit after integration found **no missing references, citation keys, duplicate labels, unbalanced checked environments, or missing repository figure paths**. Full Overleaf PDF rendering and layout remain to be checked locally.

---

# Practice presentation workbook now integrated

**Updated main document:** `PRESENTATION_STUDY_GUIDE_MAIN_2026_12_01.tex` now opens with two **Presentation workbook** chapters: proposed slides 1–16, exact suggested slide wording, expanded speaker explanations, scientific emphasis, literature/evidence limitations, existing verified figure locations, the professor's language analogy as an editable TikZ schematic, and a blank RT–RNA functional matrix. **All ten original scientific study chapters remain included, unchanged and in their original order after the workbook.** No original thesis chapter or original thesis master was edited.

For a short first practice, combine or omit optional examples as directed in workbook II. The new sections help you construct the talk; the original ten chapters remain reference material to read carefully afterward.

---

# Retron RT--ncRNA compatibility — PhD proposal presentation study guide

**Main document (now with presentation workbook before ten study chapters):** \`PRESENTATION_STUDY_GUIDE_MAIN_2026_12_01.tex\` (repository root).

This is a **standalone 10-chapter study document**, not a slide deck and not a replacement for the thesis. It is designed for detailed preparation before selecting the scientific results and visuals that belong in a committee-facing proposal presentation. It has approximately 15,000 words of LaTeX study content, plus references.

## How to read

1. Synchronize/pull the GitHub repository into your Overleaf project.
2. In Overleaf project Settings, choose \`PRESENTATION_STUDY_GUIDE_MAIN_2026_12_01.tex\` as **Main document**.
3. Recompile and read the resulting guide PDF.
4. To return to the edited proposal, set Main document back to \`Thesis_PROPOSAL_COMPACT_REVIEW_V3.tex\`. To return to the original thesis, choose \`Thesis.tex\`.

No original chapter, appendix, or previous main document was overwritten. The new file includes only this study guide and its bibliography. It uses the two existing cleaned thesis BibTeX files and \`STUDY_GUIDE_REFERENCES.bib\`.

## Chapter map

1. Research argument, evidence hierarchy, hypotheses and outcomes.
2. Retron biological mechanism; published cross-reactivity; experiment/data distinction; language analogy matrices.
3. Mining and resource construction; HMMs/CMs; unit ladder, provenance and dataset discrepancies.
4. RT molecular characterization: Q1/Q2, region X mapped motif, fusion/structure/phylogeny controls.
5. ncRNA characterization: reference coverage, CM operating point, boundaries, RNAfold, covariation, barcode-design priors.
6. Native correspondence: retrieval AUC, neighbouring-protein control, MI and lineage-preserving nulls, power and omitted RT regions.
7. Study I: representations, additive score effects, 6x6 retrieval, Recall@1/MRR and assignment-test mathematics.
8. Study II: conditional likelihood, teacher-forced NLL, 2AFC, group holdouts and generalization.
9. Functional endpoint, assay controls, selectivity/orthogonality, experimental panel, collaborative contributions and 30-month milestone plan.
10. Defense preparation, vocabulary, question/answer practice, visual evidence inventory, literature and unresolved evidence checks.

Each chapter ends with **Evidence boundary**, **What to master**, **Visual evidence to consider** and a **Transition**. These are planning notes, not draft slides.

## Important scientific status constraints

- Genomic association is not direct binding, RT-DNA production or orthogonality.
- The two language-analogy tables illustrate classification difficulty; they are not real data. Their off-diagonal alternatives remain unknown, not functional negatives.
- The six-system experimental full cross-pair matrix is proposed, not documented as completed by the thesis.
- The internal barcode workflow code, performance thresholds and actual laboratory product measurements have not been verified from accessible files. Descriptions of that workflow are explicitly conceptual.
- No single definitive final model-ready, functionally validated RT--ncRNA pair count is asserted. Chapter populations have different selection rules; the historic 30,924-pair set was already used for modelling, so it is not an untouched confirmatory split.
- Literature claims are attributed using existing thesis bibliography entries and two additional checked journal citations. Published Mva1/Efe1 cross-use comes from a cell-based editing reporter, not direct purified binding tests.

## Source basis and limitations

This guide was drafted against the original six chapters on GitHub, the original November 2026 proposal notes, the project dataset catalogue/register, and external papers including Mestre et al., the Ec86 thumb binding study, Crawford et al. on Eco1 ncRNA variants, Buffington et al. on cross-reactivity, Ruffolo et al. on OpenCRISPR, Horlacher et al. on protein--RNA benchmark bias and Han/Shipman on Detectrons.

**Validation performed:** All ten modules and the main file are present on GitHub; all source-level \`\\cite{}\` keys, internal equation/reference labels, environment delimiters and brace balances were checked. **A complete Overleaf PDF build, table wrapping and printed page count remain unverified.** The study is a scientific preparation document, not an independently audited new experimental result.

## Later presentation planning

After reading, reduce each study section to: question, purpose, one key result, its main control, what was learned, and the next decision. Choose visual material only after deciding what the committee must understand. Do not turn every method, parameter or bibliography item into a slide.

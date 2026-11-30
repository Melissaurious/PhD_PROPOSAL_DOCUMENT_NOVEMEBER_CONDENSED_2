# Compact PhD proposal — independent copy (30 November 2026)

**Compile:** `Thesis_PROPOSAL_COMPACT_2026_11_30.tex` from the repository root. The original `Thesis.tex`, all original chapter files, and their existing appendices have **not been changed**.

## Editorial choices

- Retain the six original scientific chapters, in the same order.
- Use A4, 12-point body text, 1.5 baseline stretch, original margins, a consistent heading hierarchy, sentence-case result headings, small figure/table captions, and slightly tighter float spacing.
- Keep core findings, denominators, controls, and limitations in the main body. Separate additional exhibits from primary scientific results.
- Preserve all scientific captions and labels when transferring exhibits, so existing cross-references still resolve.
- A new **proposed** synthesis chapter is included by the copied master file; it is distinct from the untouched `Conclusion.tex`.
- The title on the copied cover is an editorial suggestion, not a change to the original thesis title.
- The abstract remains disabled, as in the original master.

## Files

| New compact chapter | Source |
| --- | --- |
| `01_BACKGROUND_COMPACT.tex` | `CONDENSE_INTRO_28_NOV.tex` |
| `02_DATABASE_COMPACT.tex` | `DATABASE_CHAPTER_FINAL_NON28_CONDENSED.tex` |
| `03_RT_CHARACTERIZATION_COMPACT.tex` | `RT_MOLECULAR_CHARACTERIZATION_V2.tex` |
| `04_NCRNA_CHARACTERIZATION_COMPACT.tex` | `ncRNA_MOLECULAR_CHARACTERIZATION__FINAL_ITERATION.tex` |
| `05_NATIVE_CORRESPONDENCE_COMPACT.tex` | `TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex` |
| `06_MODELLING_COMPACT.tex` | `RETRON_DL_CORRESPONDENCE_UNIFIED_CONDENSED_2026_11_29.tex` |
| `07_SYNTHESIS_AND_NEXT_STEPS_PROPOSED.tex` | Newly proposed, not a replacement for original conclusion |
| `APPENDIX_COMPACT_EXHIBITS.tex` | Seven preserved figure/table blocks moved from the above original chapters |
| `EDITORIAL_TODOS.md` | Checks and unresolved editorial issues |

The transferred exhibits are the discovery-method table, general workflow, database unit figure, detailed RNA geometry figure, supplementary rank-correlation figure, six-retron molecular-diversity figure, and nine-method comparison table. Their original LaTeX figure/table blocks remain intact in the compact appendix.

## Validation performed

A source-level audit of the active copied manuscript, retained appendices and bibliography found **no duplicate LaTeX labels, missing label references or unrecognised citation keys**. The individual figure assets have not been re-rendered in this editing pass.

**Page count and compilation remain unverified.** The target of roughly 70–73 pages for the main body is a planning goal, not a claimed output. Run a full LaTeX/BibTeX build and inspect placement and actual page breaks before accepting the final length. The original 1.75 line spacing may be institutionally required; the 1.5 spacing in this alternate master is an editorial choice to review.

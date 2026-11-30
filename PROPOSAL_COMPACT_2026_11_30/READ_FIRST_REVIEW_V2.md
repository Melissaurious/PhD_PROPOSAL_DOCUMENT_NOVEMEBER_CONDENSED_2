# Read first — synchronized compact proposal review V2

**Start here:** `Thesis_PROPOSAL_COMPACT_REVIEW_V2.tex` (in the repository root).

This is the current **proposed compact manuscript**. It compiles the same six scientific chapters in order, but Task B and Task C use new V2 scientific synchronizations. The original `Thesis.tex`, the six original chapters, and the earlier compact files have not been overwritten.

## Chapter files currently selected by the V2 master

1. `PROPOSAL_COMPACT_2026_11_30/01_BACKGROUND_COMPACT.tex`
2. `PROPOSAL_COMPACT_2026_11_30/02_DATABASE_COMPACT.tex`
3. `PROPOSAL_COMPACT_2026_11_30/03_RT_CHARACTERIZATION_COMPACT.tex`
4. `PROPOSAL_COMPACT_2026_11_30/04_NCRNA_CHARACTERIZATION_COMPACT_V2.tex` **UPDATED**
5. `PROPOSAL_COMPACT_2026_11_30/05_NATIVE_CORRESPONDENCE_COMPACT_V2.tex` **UPDATED**
6. `PROPOSAL_COMPACT_2026_11_30/06_MODELLING_COMPACT.tex`

The master also includes `07_SYNTHESIS_AND_NEXT_STEPS_PROPOSED.tex` as a proposed synthesis (not completed experiments), all existing supporting appendices, and `APPENDIX_COMPACT_EXHIBITS.tex` for seven transferred figure/table blocks.

## Scientific updates synchronized on 30 November 2026

- **Task B:** The 74 length-/GC-matched negatives are a subset of 112 unique non-retron RT-anchored ncRNAs in a broader pool. The 62 group-II-intron and 22 DGR counts apply to the **112-pool**, not necessarily the matched 74. This replaces the outdated denominator TODO.
- **Task C:** Preserves the corrected 43,255 full-release versus 43,252 canonical definition; cluster-representative RT/RNA retrieval with same-family and same-genus decoys; linked-gene and homology controls; independence attrition; lineage-preserving MI null limitations; planted-signal power analysis; and the Ec86 RNA recognition-fragment evidence. The new `fig3_mi_null_ladder_v2.pdf` is referenced. The supplementary rank-correlation figure stays in the compact appendix.
- Scientific counts were not re-derived in this editing pass; the accepted producing evidence and original updated TeX remain the authority.

## How to see the proposal in Overleaf

**Existing GitHub-connected Overleaf project:** synchronize/pull the latest GitHub changes into Overleaf, select `Thesis_PROPOSAL_COMPACT_REVIEW_V2.tex` as the Main document in project settings, and Recompile. Do not also include original versions of these six chapters.

**No GitHub integration:** download the repository as a ZIP from GitHub (Code → Download ZIP), upload it as an Overleaf project or import its files into your existing project preserving directories, select the same V2 master, and Recompile. Uploading only the six `.tex` files will miss figure assets, supporting appendices and bibliography.

## What has been checked

- Every file included by the V2 master exists in the repository.
- Zero duplicate LaTeX labels, unresolved internal cross-references, missing citation keys or missing referenced image files in source-level inspection.
- The updated MI figure is present.

**Not yet checked:** a complete LaTeX/BibTeX build, printed figure readability, float placement, PDF page count or compliance with university formatting. The intended ~70–73 main-body pages is not verified.

## Deferred, nonblocking editorial issues

- Confirm the six-system panel selection provenance if desired.
- The final exact-pair dataset crosswalk remains a commented research TODO by author request.
- Check third-party figure permissions, bibliography metadata and compiled page geometry before submission.
- The original abstract is still excluded from compilation. The optional compact synthesis chapter is included.

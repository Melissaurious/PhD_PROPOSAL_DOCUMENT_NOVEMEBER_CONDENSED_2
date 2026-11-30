# Chapter-ordered appendices — proposal review V3

**Main document:** `Thesis_PROPOSAL_COMPACT_REVIEW_V3.tex` in the repository root.

This revision is non-destructive: `Thesis_PROPOSAL_COMPACT_REVIEW_V2.tex`, `Thesis.tex`, all six original chapters, the previous compact chapter copies and the original appendix files remain unchanged.

## Appendix order and provenance

| Appendix | Topic | Reorganized file | Original supporting content |
| --- | --- | --- | --- |
| A | Biological background: biotech applications, Mestre classification methods and tool comparison/workflow | `APPENDIX_A_BACKGROUND_V3.tex` | `Appendix_A.tex`, `Appendix_B.tex`, two moved exhibits from the previous extra appendix |
| B | Database: counting-unit overview, source distributions, tool concordance, RNA model inventory, placement geometry | `APPENDIX_B_DATABASE_V3.tex` | `Appendix_C_RETRON_MINING_SUPPORT.tex` and two moved figures |
| C | ncRNA: calibration methods, branch-site criterion, functional structure comparison, atypical CM hits | `APPENDIX_C_NCRNA_V3.tex` | `APPENDIX_NCRNA_MOLECULAR_SUPPORT.tex` |
| D | Native RT--RNA correspondence: supplementary rank-correlation comparison | `APPENDIX_D_CORRESPONDENCE_V3.tex` | Supplementary Task C figure from previous extra appendix |
| E | RT--ncRNA modelling: six-system controls, tested method inventory, score decomposition, conditional modelling and assay controls | `APPENDIX_E_MODELLING_V3.tex` | `APPENDIX_DL_CORRESPONDENCE_SUPPORT_2026_11_29.tex` and two moved exhibits |

The RT molecular-characterization chapter is self-contained in the current proposal and has no separate appendix. A separate **Papers** appendix is omitted in V3 only because the legacy `Papers.tex` contains no content.

## Main-text cross-references

The V3 background chapter points to Appendix A for applications and the Mestre methods table. The database chapter already cites the contents of Appendix B. The latest ncRNA chapter retains references to Appendix C, and the correspondence chapter now links directly to the additional rank-correlation control in Appendix D. The modelling chapter directs the reader to Appendix E and to its supporting control sections.

To preserve the references, all **25 original figure/table/longtable environments** and every referenced exhibit label were transferred; the previous generic `appendix:compact-exhibits` chapter label was retired because its exhibits are now in their topic-based appendices.

## Compile in Overleaf

1. Synchronize or upload the latest GitHub repository.
2. In the project settings, set **Main document** to `Thesis_PROPOSAL_COMPACT_REVIEW_V3.tex`.
3. Recompile and check the table of contents under Appendices A--E, the supplementary figure placements and printed table readability.

The source-level check found **zero duplicated labels, missing references, missing citation keys or missing image paths**. A full LaTeX/BibTeX build and PDF inspection have not been completed, so final page count and float layout remain to be verified.

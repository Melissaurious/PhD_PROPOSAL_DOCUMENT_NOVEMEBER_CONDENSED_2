# DL chapter — bibliography, LaTeX cross-reference and figure audit (29 November 2026)

## Current files and compilation

- `Thesis.tex` includes `RETRON_DL_CORRESPONDENCE_UNIFIED_CONDENSED_2026_11_29.tex` and `APPENDIX_DL_CORRESPONDENCE_SUPPORT_2026_11_29.tex`.
- It now loads `References_CLEANED_2026_11_29.bib` together with `DL_BIBLIOGRAPHY_CANDIDATES_2026_11_29.bib` using `\\bibliographystyle{IEEEtran}`.
- Original `References.bib` was **not overwritten**.
- The cleaned file contains 103 unique reference keys from the original 147 entries. **44 duplicate entries** involving **21 duplicate keys** were omitted; the original bibliography remains the audit trail. The original `sharon2018` key collides between two different titles/DOIs. The cleaned version retains the verifiable *Cell* paper associated with `10.1016/j.cell.2018.08.057`, and does not silently assert the other record is correct.
- The DL bibliography addendum contains **19 distinct entries**, including a separately verified original RNA-FM citation. The old `dl_rnafm2024` item has been corrected to credit Shen *et al.* and refers to RhoFold+, not the foundational RNA-FM article.

## Static inspection of the current active thesis

From `Thesis.tex` and all ten active `\\include`/`\\input` files:

| Check | Result |
|---|---|
| Missing citation keys in the two loaded .bib files | **0** |
| Missing labels referenced by `\\ref`, `\\eqref`, `\\cref`, etc. | **0** |
| Duplicate labels across active files | **0** |
| Duplicate keys across the two compiled .bib files | **0** |
| Unbalanced braces within bibliography entry blocks | **0** |
| Existing `\\includegraphics` assets missing from tracked GitHub files | **0 of 15** |
| Newly requested Study I and Study II figures already drawn and included | **No; these are pending figures** |

These are static checks, **not proof that Overleaf completed a correct BibTeX/LaTeX build**. A real compile log and its BibTeX stage must be inspected to diagnose a displayed `?` conclusively.

## When the document still shows '?'

1. In Overleaf, choose **Recompile from scratch** (or clear cached files) and compile with the proper bibliography pass. Typical BibTeX order is LaTeX, BibTeX, LaTeX, LaTeX; Overleaf normally manages this, but a cached `.aux` or `.bbl` from earlier bibliography filenames can remain stale.
2. Inspect the first actual error in the **raw log** and BibTeX output (`.blg`), not only the final PDF. Distinguish `Citation 'key' undefined` from `Reference 'label' undefined`, duplicate entry errors, failed `\\bibliography` file loading, and unresolved external figure path.
3. Confirm `References_CLEANED_2026_11_29.bib` and `DL_BIBLIOGRAPHY_CANDIDATES_2026_11_29.bib` are present in the Overleaf working tree, and that the **current** `Thesis.tex` was pulled.
4. If any `?` persists, capture its surrounding sentence in the PDF and the corresponding `Citation ... undefined` or `Reference ... undefined` log line. The cause cannot be established from repository source alone.

## Bibliographic provenance still open (does not itself imply a missing citation)

- **RPIPred:** The executed W1/W2 ProteinBERT/one-hot cross-attention release was not unambiguously linked to a primary paper. **Do not cite the unrelated 2015 SVM method RPI-Pred (DOI 10.1093/nar/gkv020) as if it were the same architecture.** Until the exact implementation URL, commit and associated paper are supplied, the main table names the executed method without inventing a primary reference.
- **lncrnaPI:** The 2026 *Frontiers in Bioinformatics* publication and authors are now cited, but the exact correspondence of the three executed release variants to the publication's evaluated arms should be confirmed from recorded code artifacts.
- **Inherited bibliography metadata:** The cleaned file preserves one of the original entries per old key; it is not a complete independent DOI/author audit of all 103 entries. The original historical bibliography may include incorrect author spellings and overlapping titles (e.g. early Simon 2008 record), so a final citation-level proofread remains useful.
- **Model-paper citation versus encoder citation:** Citing ProteinBERT supports the description of its encoder, not the authorship of the unidentified RPIPred implementation.

## Methods table

The current `tab:dl_method_summary_main` combines the two source tables from `NOVEMBER_25_DL_PART.tex`: input features/fusion, published learning objective, executed checkpoint/retraining/corpus, and type of output. There are nine named methods: seven scalar-producing and two position-resolved. The appendix no longer duplicates the methods table; it retains only version/scoring conventions and selected quantitative sensitivity checks. The two original tables remain archived in `NOVEMBER_25_DL_PART.tex`.

## New figure status

All **existing** active `\\includegraphics` assets were found in the GitHub repository. The optional suggested Study I and Study II result figures have not been created and are **not referenced in `Thesis.tex`**, so they cannot explain existing `?` markers. Use `DL_FIGURE_REQUESTS_BORG_2026_11_29.md` to commission them.

**Verification scope:** GitHub source inspection plus publisher/preprint metadata verification for selected DL citations; no complete TeX/PDF build or original result rerun was performed in this session.

## Appendix placement and condensation (29 November update)

`Appendix_C_RETRON_MINING_SUPPORT.tex` now anchors `F03_melissa_preferred_FINAL_v01.png` immediately after the bacterial/archaeal comparison text, within `landscape` and a non-floating `[H]` figure. The extra commented F03 block and forced page-break lines were removed. The figure is otherwise unchanged; the correction addresses float placement, not the evidence represented in the original figure.

The four compiled appendices retain the Mestre source-method table, application overview, genomic source/RT-family/RNA/geometry tables and figures, and selected DL numerical checks. Redundant prefatory explanations and the repeated DL method table were cut. The main scientific claims and original producer texts were not changed in this pass. Static source checks again found zero missing citation keys, missing active cross-references, duplicate labels or missing referenced image paths; actual rendering still requires a fresh LaTeX build.

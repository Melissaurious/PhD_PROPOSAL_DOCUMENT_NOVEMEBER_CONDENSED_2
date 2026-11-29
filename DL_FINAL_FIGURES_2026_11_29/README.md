# DL final figures — delivery, 2026-11-29

Two **approved thesis figures** for `RETRON_DL_CORRESPONDENCE_UNIFIED_CONDENSED_2026_11_29.tex`,
with their captions, scripts, source data and receipts. Answers
`DL_FIGURE_REQUESTS_BORG_2026_11_29.md`.

🔴 **No LaTeX has been edited.** Review the two PNGs and the captions first; insertion of the
PDFs is a separate, deliberate step.

---

## 1 · What to insert into the thesis

Exactly **two** figure files, both vector PDF:

| | file | caption | suggested anchor |
|---|---|---|---|
| Figure 1 | `figures/Figure1_StudyI_predictor_diagnostic.pdf` | `captions/CAPTIONS_LATEX_READY.md` § Figure 1 | within `subsec:dl_result_two`, or after its interpretation, before Study II |
| Figure 2 | `figures/Figure2_StudyII_conditional_correspondence.pdf` | `captions/CAPTIONS_LATEX_READY.md` § Figure 2 | after `tab:dl_study_b_retrieval`, or at the end of `subsec:dl_conditional_lofo` |

Each figure already carries **both of its panels (a) and (b)** in one file. Do not split them:
the panels are deliberately drawn as separate evaluation populations and are captioned as one
unit.

The `.png` files are for on-screen review and slides. **Use the PDFs in the thesis.**

**Include paths.** The chapter's existing figure is included by bare filename, so its figures
resolve at the repository root. If this folder is kept intact in the repository, the include
path is `DL_FINAL_FIGURES_2026_11_29/figures/Figure1_StudyI_predictor_diagnostic.pdf`; if the two
PDFs are instead copied to wherever the other thesis figures live, the bare filename works. Either
is fine — just keep the pair of PDFs together with their captions.

`captions/APPENDIX_TECHNICAL_NOTES.md` holds the longer methodological material — the selection
rule, the two controls, what the error bars are, the denominators, direction naming and the
training corpus — for the DL appendix
(`APPENDIX_DL_CORRESPONDENCE_SUPPORT_2026_11_29.tex`). Nothing was pasted in.

## 2 · These two figures, and everything else

**Approved for the thesis — the two files above.** Both were built in this workspace, both are
registered in the chapter plate namespace, both passed a value-by-value check against their
authoritative artefacts at the moment of drawing, and both carry their caveats on the figure face
as well as in the caption.

**Producer plates — research records, not thesis figures.** Five plates exist in the openCRISPR
reporting tree (`F1`–`F5`). They are **not** included here and should stay as research records.
`F3` and `F4` panel (a) cover the same values as Figure 2, but without the denominators, the
correct control naming, the sampling caveat and the row-matched TypeIB1 point — which is why
Figure 2 was drawn rather than reused directly. The producer originals are untouched in their
read-only tree and remain the better account of *how* the work was done. If a specific scientific
reason later justifies including one, it needs its own verification pass first.

**Other CH2 plates.** The chapter's plate namespace holds 17 registered plates; the other 15
belong to Study A and to the methods background, and are unaffected by this delivery.

## 3 · Reproducibility

```
reproducibility/
  scripts/      fig_predictor_diagnostic.py          builds Figure 1
                fig_conditional_correspondence.py    builds Figure 2
  source_data/  additive_decomposition.json          Study I: the 6x6 matrices and their decomposition
                figure_data_verified.json            Study II: 2AFC and held-out-family results
                sr12_joint_relabelling_test.tsv      the joint label-permutation test
  receipts/     CH2_predictor_diagnostic_values.tsv      36 cells + 13 view readings, full precision
                CH2_predictor_diagnostic_selection.tsv   the selection rule over all four candidates
                CH2_conditional_correspondence_values.tsv 13 plotted values, each with its design
  CH2_PLATE_MAP.tsv                                   the chapter plate namespace, 17 plates
  CHECKSUMS.sha256                                    every file in this folder
```

Both scripts are **read-only on every upstream artefact**: no model is loaded, no inference is
run, nothing is refitted. Every plotted value is read at full precision from the files in
`source_data/`. To rebuild, run either script with a Python carrying matplotlib, numpy and scipy;
they write to the chapter's `figures/` and `receipts/` directories, whose absolute paths are set
at the top of each script.

Both scripts **assert their own key facts before drawing** and stop rather than produce a
misleading figure: Figure 1 asserts that the selection rule still returns A01L and that the
view counts are still (8 at the baseline, 3 above, 2 below); Figure 2 asserts the 400-locus
count, the exclusion of byte-identical comparisons and the two denominators 20,336 / 139,172.

## 4 · Verification performed

- Every plotted value traced to its authoritative artefact at the moment of drawing.
- Both PDFs: single page, unencrypted, true vector output with embedded fonts, rasterise cleanly.
- Both PNGs: 300 dpi.
- `check_plate_freshness.py`: **17 of 17 plates fresh** — upstream, local copy and recorded hash agree.
- Delivered figure files confirmed byte-identical to the registered chapter plates.
- Prohibited constructions checked absent: no "row 2AFC" or "column 2AFC" as direction names
  outside the statement banning them, and no cross-panel arithmetic anywhere.

## 5 · Known open items

1. **Review gate** — the two PNGs and the captions, before the PDFs go in.
2. **`LOFO` → `LOCO`** — `\label{subsec:dl_conditional_lofo}` is the last place the old name
   survives. Both figures, both captions and the appendix notes use LOCO, defined explicitly.
3. **Insertion** — the `\includegraphics` lines, once the review gate clears.

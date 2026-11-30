# Technical notes for the DL appendix

Destined for `APPENDIX_DL_CORRESPONDENCE_SUPPORT_2026_11_29.tex`. **Nothing has been pasted in:
no LaTeX was edited.** This is the material that would overload the two figure captions but
should not be lost.

---

## A · How the illustrative view in Figure 1(a) was chosen

The rule was fixed before any view was inspected: among the four saved $6\times6$ views, take the
one with the largest single main-effect share of the total sum of squares, computed on that
view's own **native** output scale, with ascending view identifier as a deterministic tie-break.
The rule selects for molecule-wide score dominance, which is the diagnostic the figure exists to
show — not for genomic-partner recovery.

| rank | view | method · arm | native scale | SS$_{\text{RT}}$ | SS$_{\text{ncRNA}}$ | max | pair-specific | Recall@1 | selected |
|---:|---|---|---|---:|---:|---:|---:|---:|:--:|
| 1 | **A01L** | CORAL · coral-epoch-9, pre-softmax class contrast | logit | 10.68 % | **83.28 %** | **83.28 %** | 6.04 % | 0.1667 | **yes** |
| 2 | A15 | ProRB · affinity head | kcal mol⁻¹ | 77.71 % | 22.19 % | 77.71 % | 0.10 % | 0.1667 | |
| 3 | A12R | lncrnaPI · DACC + ESM-2 t30 | catboost raw logit | 50.54 % | 36.75 % | 50.54 % | 12.71 % | 0.5000 | |
| 4 | A09 | RPIPred · W2 ProteinBERT | probability | 12.04 % | 26.55 % | 26.55 % | 61.40 % | 0.3333 | |

No tie occurred, so the tie-break was not exercised. The selected view's own Recall@1 is exactly
the additive baseline, and A12R — the only candidate reaching 0.5000 — was **not** selected. The
rule is recomputed and asserted on every run of the plotting script; if the underlying artefact
ever changes such that A01L is no longer selected, the script stops rather than silently
redrawing a different view.

## B · The two controls in Figure 2(b), and why the distinction matters

Two different controls exist, and they answer different questions.

| | rows removed | groups removed | family rows left in training | draws |
|---|---:|---:|---:|---|
| held-out family (LOCO), TypeIB1 | 454 | 63 | 0 | single |
| **group-matched** control, TypeIB1 | 285 | 63 | 454 | single |
| **row-matched** control, TypeIB1 | 454 | — | 454 | **three independent** |

The group-matched control equalises the number of genomic training **groups** removed (63, 95,
48 and 64 for the four families) but **not** the number of training rows, and it leaves the
evaluation family represented in training. It does not control phylogenetic independence at all.
The row-matched control equalises rows and exists for TypeIB1 only. Reporting the group-matched
arm as though it were row-matched would imply that the sole difference between arms is *which*
rows were removed, which is true only for the one family where the row-matched arm was actually
run.

Two further details, both on the figure and recorded here:

- The TypeXIII\_Mx65 group-matched arm retained **282 of 315** family training rows: 33 family
  rows were caught by the random removal. "Family left in training" is literal, but not every
  family row was kept.
- `rand_TypeIV_s2` is an unexplained validation-loss outlier (1.015 against 1.159 and 1.190 for
  the sibling seeds). It is retained rather than smoothed away.

## C · What the error bars are, and are not

On the held-out-family and group-matched arms the bars are the spread of **three model
initialisations over one removal draw**. They describe how much the answer moves when the random
seed changes, not how much it would move under a different draw of which data to remove, and
certainly not how much it would move on a different sample of retrons.

The row-matched TypeIB1 arm is the only one with three **independent removal draws**. Its spread
is visibly wider, and it is the better guide to the real uncertainty on this design. The gap
between the held-out and group-matched arms should be read with that in mind.

## D · Populations and denominators

| | population | comparisons |
|---|---|---|
| Figure 2(a), different family | 400 held-out loci | 139,172 ordered |
| Figure 2(a), same family | 400 held-out loci | 20,336 ordered (92 byte-identical-ncRNA comparisons excluded) |
| Figure 2(b) | four separate per-family sets | $114^2$, $82^2$, $78^2$, $73^2$ |

The panel (a) comparisons reuse the same 400 loci and are therefore not independent, and 19.5 %
of test rows have a same-family neighbour at $\geq 0.9$ containment **inside the test set** — an
evolutionary-dependence caveat, not train/test leakage.

🔴 Panels (a) and (b) are different evaluation populations. The shared 0.5 chance line is a
reference, not a bridge: no difference, gap or ratio between them is meaningful, and in
particular $0.8081 - 0.6017$ is not a quantity.

## E · Direction naming

The producer code and the stage-4 figure disagree about which 2AFC direction is the "row" and
which the "column"; the stored data records this conflict in its own direction-definitions field.
Neither figure, caption nor appendix note uses "row" or "column" as a direction name. Only:

- **RT-choice** — fix the ncRNA, choose the RT.
- **RNA-choice** — fix the RT, choose the ncRNA.

## F · Training corpus

Both studies' conditional model was trained on the **12,720-record pilot corpus** (21 families),
not the final reconciled genomic resource. Results should not be quoted as properties of the
final resource.

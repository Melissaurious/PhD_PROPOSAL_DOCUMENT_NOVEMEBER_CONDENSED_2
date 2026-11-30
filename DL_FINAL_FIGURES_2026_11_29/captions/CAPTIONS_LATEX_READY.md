# LaTeX-ready captions — Study I and Study II figures

**2026-11-29.** Two approved thesis figures. Paste the `\caption{...}` bodies as they stand;
every clause in them is load-bearing. Longer technical material has been moved to
`APPENDIX_TECHNICAL_NOTES.md` in this folder, for the DL appendix
(`APPENDIX_DL_CORRESPONDENCE_SUPPORT_2026_11_29.tex`).

🔴 **Do not shorten a caption by deleting a caveat.** If space is tight, shorten the descriptive
clauses; the caveats are what keep each figure honest once it is separated from this folder.

**LOCO, defined once** — used consistently in both figures, both captions and the appendix notes:
*leave-one-cluster-out.* Every genomic training **group** belonging to the evaluation family is
withheld from training, and the model is then evaluated on that family's held-out loci. The
producer artefacts use this name; "LOFO" in earlier chapter drafts refers to the same procedure.

---

## Figure 1 · `Figure1_StudyI_predictor_diagnostic.pdf`

```latex
\begin{figure}[tbp]
  \centering
  \includegraphics[width=\textwidth]{figures/Figure1_StudyI_predictor_diagnostic.pdf}
  \caption[Generic interaction scores do not consistently recover retron genomic partners]{%
    \textbf{Generic interaction scores do not consistently recover retron genomic partners.}
    \textbf{(a)} The $6\times6$ protein-by-RNA score grid for one illustrative view, chosen by a
    rule fixed before inspection: of the four saved views, the one with the largest main-effect
    share of the total sum of squares on its own native output scale (CORAL, author-trained
    coral-epoch-9, pre-softmax class contrast; ncRNA main effect $83.3\%$, RT main effect
    $10.7\%$, pair-specific residual $6.0\%$). Outlines mark the six \emph{nominated} genomic
    associations; the thirty off-diagonal cells are \emph{experimentally untested} --- activity
    unknown, and never biological negatives. The marginal bars are the fitted main effects, and
    the ncRNA bars dominate: most of this nominally pairwise score is a persistent per-ncRNA
    tendency rather than a property of the pair. This view illustrates a diagnostic and is not
    representative of every method; its own Recall@1 is exactly the additive baseline, and the
    candidate with the best partner recovery was not selected.
    \textbf{(b)} Recall@1 for each of the thirteen distinct ranking views, fixing the RT protein
    and ranking the six ncRNAs, against the additive-score reference $1/6 = 0.1667$ --- an exact
    identity rather than an estimate, since a balanced $6\times6$ with no pair term yields
    cognate ranks that are a permutation of $1\ldots6$. Eight views sit exactly on the reference,
    three above and two below. A selection-aware joint label-permutation test, applying one
    relabelling of the ncRNA axis simultaneously to every view, places the best observed rank at
    8 of 720, giving $p = 96/720 = 0.1333$; that rank is a rank, not a $p$-value.}
  \label{fig:dl_predictor_diagnostic}
\end{figure}
```

## Figure 2 · `Figure2_StudyII_conditional_correspondence.pdf`

```latex
\begin{figure}[tbp]
  \centering
  \includegraphics[width=\textwidth]{figures/Figure2_StudyII_conditional_correspondence.pdf}
  \caption[Conditional retron RNA likelihood recovers genomic associations, with limits]{%
    \textbf{Conditional retron RNA likelihood recovers genomic associations, with limits to
    within-family discrimination and unseen-family transfer.}
    \textbf{(a)} Two-alternative forced-choice accuracy on the in-domain panel of 400 held-out
    loci, for both query directions and both classes of alternative; chance is $0.5$. Points are
    means over five model initialisations, each shown, and bars are their spread. Discrimination
    against a different-family alternative is high in both directions (RT-choice
    $0.9839 \pm 0.0013$, RNA-choice $0.9304 \pm 0.0069$, over $139{,}172$ ordered comparisons)
    and falls asymmetrically against a same-family alternative (RT-choice $0.8081 \pm 0.0139$,
    RNA-choice $0.6035 \pm 0.0067$, over $20{,}336$ ordered comparisons after excluding 92
    byte-identical-ncRNA comparisons). These comparisons reuse the same 400 loci and are not
    independent, and $19.5\%$ of test rows have a same-family neighbour at $\geq 0.9$ containment
    \emph{within the test set} --- evolutionary dependence, not train/test leakage.
    \textbf{(b)} The held-out-family (LOCO) design: every genomic training group of the
    evaluation family is withheld, and the resulting arm is read against a control removing the
    same number of training \emph{groups} while leaving that family represented in training. For
    TypeIB1 only, a row-matched control removing the same number of training \emph{rows} over
    three independent removal draws is shown separately ($0.7113 \pm 0.0260$); its wider spread
    is the honest one. Error bars on the held-out and group-matched arms are the spread of three
    model initialisations over a \emph{single} removal draw, not independent sampling
    uncertainty. Each family is its own evaluation population ($114^2$, $82^2$, $78^2$, $73^2$
    comparisons); panels (a) and (b) are therefore different populations, and the shared chance
    line is a reference, not a bridge --- no difference, gap or ratio between them is meaningful.
    Scores throughout are preferences for genomic partner assignments, not measured binding,
    biochemical activity or functional specificity.}
  \label{fig:dl_conditional_correspondence}
\end{figure}
```

---

## Caveat checklist — what must survive any shortening

| caveat | Fig | in caption | on figure |
|---|:--:|:--:|:--:|
| thirty off-diagonal cells experimentally untested, never negatives | 1 | yes | yes |
| six diagonal cells *nominated*, not measured actives | 1 | yes | yes |
| rank 8 of 720 is a rank, not a $p$-value | 1 | yes | yes |
| view is illustrative, not representative; best-recovery view not selected | 1 | yes | yes |
| group-matched $\neq$ row-matched control | 2 | yes | yes |
| error bars = initialisation spread on one removal draw | 2 | yes | yes |
| denominators 20,336 / 139,172, comparisons not independent | 2 | yes | yes |
| 19.5 % within-test containment, not leakage | 2 | yes | yes |
| panels (a) and (b) are different populations; no cross-panel arithmetic | 2 | yes | yes |
| preferences, not biochemical activity | 2 | yes | yes |
| 12,720-record pilot corpus, not the final resource | 2 | appendix | yes |
| TypeXIII 282/315; `rand_TypeIV_s2` outlier | 2 | appendix | yes |

The last two are on the figure itself and in the appendix notes, so nothing is lost by their
absence from the caption body.

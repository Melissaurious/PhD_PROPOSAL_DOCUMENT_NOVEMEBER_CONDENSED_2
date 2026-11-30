# Changed lines relative to b7fa68d (TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex)

```diff
diff --git a/TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex b/TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex
index 2695716..62660b2 100644
--- a/TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex
+++ b/TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex
@@ -129 +129,2 @@ protein were taken from the same set of representative systems, aligned,
-and converted into pairwise sequence distances. The correlation between
+and converted into pairwise sequence distances (proportion of differing
+aligned positions). The correlation between
@@ -147,3 +148,2 @@ neighbour ($\Delta r=-0.110$; 95\,\% interval $-0.163$ to $-0.066$).
-Fourteen of the 15 point estimates were negative. Judged individually,
-nine groups supported a neighbour advantage, six were indeterminate and
-none supported an RT advantage. Keeping one comparator group per RNA
+Fourteen of the 15 point estimates were negative, and both the median
+group and the mean without the two most extreme groups agree. Keeping one comparator group per RNA
@@ -153,15 +153,12 @@ family, drawn from all 19 eligible groups, gave the same direction
-The asymmetry is clearest when one molecule is held constant
-statistically. Accounting for the neighbour reduced the mean RT--RNA
-correlation from 0.597 to 0.099; accounting for the RT reduced the mean
-neighbour--RNA correlation only from 0.707 to 0.521. Most of what the RT
-shares with the RNA is also shared by the neighbour. The small residual
-cannot be interpreted as coadaptation, because shared phylogeny can
-inflate such partial correlations and no single neighbour records the
-whole history of a cassette.
-
-The neighbour's advantage also depended on genomic arrangement: it grew
-with the fraction of a group assigned to the RT's predicted operon. In
-the four groups lying outside or only partly within it, the estimate
-changed sign ($\Delta r=+0.058$), but the interval included zero. This
-is an exploratory contrast based on predicted operons, not a measurement
-of co-transcription or of how cassettes are transmitted. A retrieval
+Partial correlations restate this contrast. Accounting for the neighbour
+reduced the mean RT--RNA correlation from 0.597 to 0.099, whereas
+accounting for the RT reduced the mean neighbour--RNA correlation only
+from 0.707 to 0.521. This follows from the neighbour's higher correlation
+with the RNA together with its high correlation with the RT, and would
+equally arise if RT distances were the noisier record of shared history.
+It is therefore not separate support, and the small residual cannot be
+interpreted as coadaptation.
+
+In four exploratory groups whose neighbours lie mostly outside the
+predicted operon, $\Delta r$ was near zero or positive; these groups are
+too few and too heterogeneous to test the operon prediction. A retrieval
@@ -181 +178 @@ whole-sequence distances.
-\begin{figure}[tbp]
+\begin{figure}[p]
@@ -183,14 +180,33 @@ whole-sequence distances.
-\includegraphics[width=\linewidth,height=0.78\textheight,keepaspectratio]{figures_task_c/drafts/fig2_congruence_comparator}
-\caption[RT--RNA correspondence compared with a neighbouring protein]{
-\textbf{A neighbouring protein follows the evolution of the ncRNA at
-least as closely as the RT does.} $\Delta r$ is the RT--RNA correlation
-of pairwise sequence distances minus the neighbour--RNA correlation, over
-the same representative systems; negative values favour the neighbour.
-A ``tip'' is one representative system.
-\textbf{(a)} Means by stratum with bootstrap intervals, on correlation
-(upper mark) and rank (lower mark) scales.
-\textbf{(b)} The 15 groups with neighbours predicted to share the RT's
-operon.
-\textbf{(c)} Number of groups with statistical support for each
-direction. The operon assignments are predictions, and the neighbour is
-not a demonstrated non-interacting protein.}
+\includegraphics[width=\linewidth]{figures_task_c/drafts/fig2_congruence_comparator_v2}
+\caption[RT--RNA correspondence compared with a neighbouring protein]{\footnotesize
+\textbf{The RT agrees with the ncRNA's evolutionary history no more
+closely than a co-inherited neighbouring protein does.} If RT--ncRNA
+sequence covariation reflected molecular coadaptation, the RT's history
+should agree with the RNA's more closely than the history of another
+protein inherited with the same locus. For each comparator group, the RT,
+ncRNA and a recurrent neighbouring protein were taken from the same
+representative systems, and pairwise distances (proportion of differing
+aligned positions) were computed for each molecule. $\Delta r$ is the
+correlation between RT and RNA distances minus that between neighbour and
+RNA distances; negative values mean the neighbour agrees with the RNA at
+least as well as the RT.
+\textbf{(A)} All 19 comparator groups that passed the divergence
+criteria, labelled by RNA family and neighbour group. Bars show the range
+of $\Delta r$ over random 70\,\% subsets of systems; this is a descriptive
+measure of stability, not a confidence interval. Fifteen groups have
+neighbours predicted to lie in the RT's operon ($\geq 80$\,\% of systems;
+9 RNA families, 792 systems); 14 of their 15 estimates are negative. Four
+groups with neighbours mostly outside the operon are shown for
+completeness; they are too few and too heterogeneous to test whether
+operon position matters.
+\textbf{(B)} Mean $\Delta r$ weighted by number of systems, with 95\,\%
+bootstrap intervals over groups, for the in-operon groups and for one
+group per RNA family (the largest of each family among all 19, not a
+subset of the in-operon set). Rank correlations give the same result
+(Fig.~\ref{fig:taskc:supp-rank}). Operon membership is predicted, not
+measured. The neighbour is a linked-history comparator, not a
+demonstrated non-interacting protein, and molecules evolving at different
+rates record shared history with different precision. Whole-sequence
+distances therefore neither establish how the cassette was inherited nor
+exclude interaction-specific constraints at a small number of RT or RNA
+positions.}
@@ -351 +367 @@ Does the RT follow RNA evolution more closely than a neighbour? &
-$r=0.597$ (RT) against 0.707 (neighbour); 0 of 15 groups favour the RT &
+$r=0.597$ (RT) against 0.707 (neighbour); 14 of 15 estimates negative &
@@ -373,0 +390,16 @@ Activity of genomic combinations\\
+
+\clearpage
+\section*{Supplementary figure}
+
+\begin{figure}[H]
+\centering
+\includegraphics[width=\linewidth]{figures_task_c/drafts/figS_congruence_rank_v2}
+\caption[Rank-correlation version of the neighbour comparison]{\footnotesize
+\textbf{The comparison with a neighbouring protein on a rank scale.}
+Layout as in Fig.~\ref{fig:taskc:m4-congruence}, with $\Delta\rho$, the
+difference between rank correlations. \textbf{(A)} Individual comparator
+groups; no per-group ranges were produced on this scale.
+\textbf{(B)} System-weighted means with 95\,\% bootstrap intervals over
+groups.}
+\label{fig:taskc:supp-rank}
+\end{figure}
```

## Fixes after re-review of 9893aaa (relative to 9893aaa)
```diff
diff --git a/TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex b/TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex
index 62660b2..abc1d95 100644
--- a/TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex
+++ b/TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex
@@ -148,2 +148,3 @@ neighbour ($\Delta r=-0.110$; 95\,\% interval $-0.163$ to $-0.066$).
-Fourteen of the 15 point estimates were negative, and both the median
-group and the mean without the two most extreme groups agree. Keeping one comparator group per RNA
+Fourteen of the 15 point estimates were negative
+(median $-0.082$; $-0.084$ without the two most extreme groups, 12 of 13
+negative). Keeping one comparator group per RNA
@@ -164,2 +165,3 @@ predicted operon, $\Delta r$ was near zero or positive; these groups are
-too few and too heterogeneous to test the operon prediction. A retrieval
-test pointed the same way: when a neighbouring protein replaced the RT
+too few and too heterogeneous to test the operon prediction.
+
+A retrieval test also favoured the neighbour: when a neighbouring protein replaced the RT
@@ -206 +208 @@ subset of the in-operon set). Rank correlations give the same result
-(Fig.~\ref{fig:taskc:supp-rank}). Operon membership is predicted, not
+(\cref{fig:taskc:supp-rank}). Operon membership is predicted, not
@@ -399 +401 @@ Activity of genomic combinations\\
-Layout as in Fig.~\ref{fig:taskc:m4-congruence}, with $\Delta\rho$, the
+Layout as in \cref{fig:taskc:m4-congruence}, with $\Delta\rho$, the
@@ -403 +405,4 @@ groups; no per-group ranges were produced on this scale.
-groups.}
+groups. On this scale 12 of 15 in-operon estimates are negative. All four
+exploratory groups are positive; as in \cref{fig:taskc:m4-congruence} they
+are too few and too heterogeneous to test whether operon position
+matters.}
diff --git a/figures_task_c/src/fig2_congruence_comparator_v2.py b/figures_task_c/src/fig2_congruence_comparator_v2.py
index a3aa101..572a769 100644
--- a/figures_task_c/src/fig2_congruence_comparator_v2.py
+++ b/figures_task_c/src/fig2_congruence_comparator_v2.py
@@ -76 +76,2 @@ def build(stem, key, rank):
-                    ha="left", va="center", fontsize=9.0, fontweight="bold")
+                    ha="left", va="center", fontsize=9.0, fontweight="bold",
+                    bbox=dict(facecolor=SURFACE, edgecolor="none", pad=1.0))
```

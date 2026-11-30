# Changed lines relative to origin/main (fb63142), review-fix round

```diff
diff --git a/TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex b/TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex
index abc1d95..0daa2b1 100644
--- a/TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex
+++ b/TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex
@@ -23 +23 @@ that differ between them matter for recognition. We therefore asked, in
-turn, whether RT sequence helps identify the RNA found beside it;
+turn, whether RT sequence helps identify the RNA associated with it;
@@ -50 +50 @@ The starting set contains 43,255 exact combinations of a protein anchor
-and a candidate RNA observed together. It is not a catalogue of retron
+and a candidate RNA observed together (the full release; the canonical set used in \cref{rt-mining-characterization} has 43,252). It is not a catalogue of retron
@@ -71,11 +71,17 @@ If an RT's sequence carries information about its RNA, it should help
-pick the RNA found beside it out of a line-up. For each query RT, the
-line-up contained the RNA observed in its own genome and alternative
-\emph{decoy} RNAs. The decoys were real candidate retron RNAs found
-beside other RTs, not shuffled sequences, so the task was harder than
-telling a retron RNA from arbitrary sequence. Candidates were ranked
-using the RNAs that accompany the query's closest RT relatives.
-Performance is expressed as the area under the receiver-operating
-characteristic curve (AUC), the probability that the co-observed RNA is
-ranked above a decoy: 0.5 is chance. Decoys were drawn from hosts of the
-same genus, which limits broad taxonomic differences but does not hold
-RT ancestry or cassette history constant.
+pick the RNA associated with it out of a line-up. Each query paired a
+representative RT, from a cluster of RTs sharing at least 50\,\%
+identity, with a representative RNA, from a cluster sharing at least
+80\,\% identity, found with members of that RT cluster; for most queries
+these two representatives were not themselves observed together. The
+line-up contained that RNA and \emph{decoy} RNAs of the same
+covariance-model family and the same host genus that were not partners of
+the query RT. The decoys were real candidate retron RNAs, not shuffled
+sequences, so the task was harder than telling a retron RNA from
+arbitrary sequence. Candidates were ranked by a vote of the query's five
+closest RT relatives, excluding relatives that share a partner with the
+query: each candidate was scored by how close it lay to the RNAs that
+accompany those relatives. Performance is expressed as the area under the
+receiver-operating characteristic curve (AUC), the probability that the
+associated RNA is ranked above a decoy: 0.5 is chance. Restricting decoys
+to one genus limits broad taxonomic differences but does not hold RT
+ancestry or cassette history constant.
@@ -85 +91 @@ validated host genus, ranking by full RNA sequence gave an AUC of 0.554
-against 0.490 for randomised rankings. A second design that varied how
+against 0.490 for a random-score check; no interval was computed for the validated set. A second design that varied how
@@ -87 +93 @@ the molecules were described gave 0.617 against 0.524 over 274 queries.
-These are two separate experiments, not bounds on one effect.
+These are two separate experiments, not bounds on one effect. In the second design, full RNA sequence ranked above both length (by 0.055 AUC) and 3-mer composition (by 0.041), the reverse of the order in the first, so the order of the controls is not stable between designs.
@@ -91,4 +97,2 @@ Describing each candidate RNA only by its length gave an AUC of 0.577,
-and by its short-word (3-mer) composition 0.566, both above the full
-sequence. A score that ignored the RT altogether, ranking each RNA by
-how typical it was of its family, reached 0.532. RNA families differ
-systematically, and related RTs tend to occur with RNAs of the same
+and by its short-word (3-mer) composition 0.566, both at least as high as the full sequence. A score that ignored the RT altogether, ranking each RNA by
+how typical it was of its family, reached 0.532. Subtypes of RNA within a family differ systematically, and related RTs tend to occur with RNAs of the same
@@ -100,4 +104 @@ ranking and their margins cannot be added or subtracted.
-Two checks matter for interpretation. Counting each cluster of closely
-related RTs once, instead of each query, left the full-sequence margin
-essentially unchanged, although the order of the controls shifted.
-Conversely, validating the genus labels mattered greatly. Many queries
+Validating the genus labels mattered greatly. Many queries
@@ -168,2 +169,2 @@ A retrieval test also favoured the neighbour: when a neighbouring protein replac
-as the query, it ranked the co-observed RNA at least as well as the RT
-did, both with same-genus decoys (52 queries; RT minus neighbour AUC
+as the query, it ranked the cluster-associated RNA at least as well as the RT
+did, both with same-genus decoys (52 queries in three groups from two RNA families; RT minus neighbour AUC
@@ -231,5 +232,2 @@ similarity to WGR--HEAT proteins and a SWIM zinc-binding-domain protein
-precede the RT in 928 distinct genomic windows, with the candidate RNA
-on the opposite strand. A Type~V-associated four-gene interval recurs in
-216 windows spanning only three genera, and 40\,\% of them carry one
-identical gene set. Several of the domain families involved bind nucleic
-acids in other systems. Neither arrangement has demonstrated
+precede the RT in 928 distinct genomic windows, with an opposite-strand RNA call from one covariance-model family, whose relationship to the RT is unresolved. A Type~V-associated four-gene interval recurs in
+216 windows spanning only three genera, and 40\,\% of them carry one identical gene set, so it is near-clonal. Some of the domain families involved are nucleic-acid-binding in other systems (for example the NikA-like mobilisation-protein family, PF21983), but no function in retrons is inferred. Neither arrangement has demonstrated
@@ -249,2 +247 @@ rather than plausible retron accessory factors. No excess change in
-neighbouring content was detected with RNA change. After accounting for
-relatedness the independent comparisons are far fewer, no outgroup
+neighbouring content was detected with RNA change. After accounting for relatedness the independent comparisons fall to 19 at the exact-RT grain and 12 at the 30\,\%-identity RT-cluster grain, and to 2 when exact-RT comparisons exclude pairs from one genus; no outgroup
@@ -266,2 +263 @@ whether observed dependence exceeds what relatedness would produce.
-To estimate that, RNAs were reassigned among RTs while preserving a
-chosen relationship. We report the \emph{residual}: the fraction of the
+To estimate that, RNAs were reassigned among RTs while preserving a chosen relationship; the preserved groups were single-linkage components at the stated identity, and for the host-genus rung members without a valid genus formed one block. We report the \emph{residual}: the fraction of the
@@ -270,2 +266 @@ were aligned over 191 conserved positions of the retron RT profile, and
-each RNA family to its covariance-model consensus. Five groups were
-examined, one of them an outgroup.
+each RNA family to its covariance-model consensus. Five groups were examined, one of them an outgroup. They contained 443--1,522 systems each; the effective number of independent sequences (at 80\,\% identity) was 241--550 in the four groups for which it was computed, and 161--170 RT-core positions and 120--215 RNA consensus positions varied.
@@ -274,5 +269,8 @@ Preserving host genus left a mean residual of 44\,\% (range
-36--64\,\% across groups), whereas preserving groups of RTs with at least
-80\,\% identity left 2.6\,\%, and groups with at least 95\,\% identity
-0.07\,\% (\cref{fig:taskc:mi-ladder}). The apparent dependence thus
-follows fine-scale RT relatedness much more than host taxonomy. A
-separate analysis of three groups, which reassigned RNAs according to
+36--64\,\% across groups); this is an upper bound, because members without
+a valid genus (6--44\,\% of members, by group) were shuffled together as
+one block. Preserving groups of RTs with at least 80\,\% identity left
+2.6\,\%, and groups with at least 95\,\% identity 0.07\,\%
+(\cref{fig:taskc:mi-ladder}). The apparent dependence is largely
+reproduced when RNAs are reassigned only among close RT relatives,
+although at that level many systems have no relative to exchange with
+(25--54\,\% of systems at 95\,\% identity). A separate analysis of three RNA families (two of them among the five groups above), which reassigned RNAs according to
@@ -283,3 +281,3 @@ per setting, so very small probabilities cannot be resolved.
-Reassignment among identical genomic windows was largely uninformative,
-because most systems have a unique window and there is nothing to
-exchange.
+Reassignment among identical genomic windows (not shown) was largely
+uninformative, because most systems have a unique window and there is
+nothing to exchange.
@@ -288,3 +286,4 @@ Two further approaches were consistent. A search for RT positions that
-differ when related RTs carry different RNAs had adequate case numbers in
-only five of 18 family groups and found no robust coordinated
-substitution. In reconstructions of change along RT trees, none of 75
+differ when related RTs carry different RNAs gave a testable result in
+only four of 18 family groups (three found no candidate positions; the
+fourth gave candidate positions that were confounded with host lineage)
+and found no robust coordinated substitution. In reconstructions of change along RT trees, none of 75
@@ -299 +298 @@ effectively independent sequence, and no such model was fitted.
-These are failures to detect, not demonstrations of absence. Controls
+These residuals are small but not zero: with RNAs reassigned among RTs of at least 80\,\% identity, 1--5\,\% of the mean dependence remained and exceeded every replicate in all five groups; at 95\,\% identity, 0.03--0.11\,\% remained, exceeding every replicate in three groups. They are unexplained, not evidence of coupling. In a planted-signal test on one family (Type~I-C1/I-C2), a coupling carried by all or 75\,\% of systems was recovered (rank 1 of 17,472 pairs), but one carried by 50\,\% or 25\,\% was not (ranks 8 and 79; $p=1.0$ against a clade-preserving null), so coupling confined to a minority of lineages would not have been detected. Controls
@@ -302,4 +301,6 @@ them. More fundamentally, the aligned RT core omits regions that may
-matter for recognition. An RNA-binding fragment of the
-\emph{Escherichia coli} Ec86 RT spanning residues 255--320
-\cite{inouye2004} lies entirely outside the 191 positions compared, so
-these tests could not examine that interaction.
+matter for recognition. A purified C-terminal thumb-domain fragment of the \emph{Escherichia coli}
+Ec86 RT (residues 255--320) binds the recognition stem-loop of its own
+ncRNA, and the corresponding fragment of another retron RT binds its own
+stem-loop but not Ec86's \cite{inouye2004}. This region lies entirely
+outside the 191 positions compared, so these tests could not examine the
+part of the RT with direct evidence of partner discrimination.
@@ -309,11 +310,14 @@ these tests could not examine that interaction.
-\includegraphics[width=\linewidth]{figures_task_c/drafts/fig3_mi_null_ladder}
-\caption[Mutual information and preserved relationships]{
-\textbf{Apparent amino-acid--nucleotide dependence follows RT
-relatedness more than host taxonomy.} Each point is the residual: the
-fraction of the observed mean mutual information not reproduced when
-RNAs are reassigned while one relationship is preserved. A low value
-means the preserved relationship accounts for most of the dependence.
-\textbf{(a)} Preserving nothing, host genus, or RT identity groups.
-\textbf{(b)} Window-based reassignments, which are largely degenerate
-and should not be read as results. Preserving close relatives can also
-absorb genuine coupling among them.}
+\includegraphics[width=\linewidth]{figures_task_c/drafts/fig3_mi_null_ladder_v2}
+\caption[Mutual information and preserved relationships]{\footnotesize
+\textbf{Apparent amino-acid--nucleotide dependence is largely reproduced by
+reassignment among close RT relatives.} \textbf{(a)} Each point is the
+residual: the fraction of the observed mean mutual information not
+reproduced when RNAs are reassigned while one relationship is preserved
+(RT: RT sequence identity). A low value means the preserved relationship
+reproduces most of the dependence. RT-identity groups are single-linkage
+components at the stated identity; members without a valid host genus
+formed one block, so the host-genus residual is an upper bound.
+\textbf{(b)} The percentage of systems that sit alone in their block at
+each preserved relationship: these cannot be moved, so the more there are,
+the more of the dependence a reassignment leaves in place. Preserving close
+relatives can also absorb genuine coupling among them.}
@@ -331,2 +335 @@ neighbouring protein follows the RNA's evolution at least as well as the
-RT, and positional dependence largely disappears when close RT
-relatives are held together. The two results use different methods, but
+RT, and positional dependence is largely reproduced when RNAs are reassigned only among close RT relatives. The two results use different methods, but
@@ -363,4 +366,4 @@ analyses, observations and the limit of each conclusion.}
-Does RT sequence rank the co-observed RNA among real decoys? &
-AUC 0.554 against 0.490 (1,520 queries); RNA length alone 0.577 &
-Association above randomised ranking &
-Partner-specific information or recognition\\
+Does RT sequence rank the cluster-associated RNA among same-family, same-genus decoys? &
+AUC 0.554 (random-score check 0.490; no interval; 1,520 queries); RNA length alone 0.577 &
+Association above a random-score check &
+Partner specificity or recognition; the order of the controls differs between the two designs\\
@@ -377 +380 @@ No excess change detected &
-Accessory function or direction of change\\
+Accessory function, direction of change, or power (12 RT lineages)\\
@@ -380,4 +383,4 @@ Do positions co-vary beyond ancestry? &
-MI residual 44\,\% (host genus preserved), 0.07\,\% (RT identity
-95\,\% preserved) &
-Dependence tracks RT relatedness &
-Absence of contacts, especially outside the aligned RT core\\
+MI residual at most 44\,\% (host genus preserved), 0.07\,\% (RT identity
+$\geq$ 95\,\% preserved); permutation floor reached &
+Dependence largely reproduced by close RT relatedness &
+Absence of contacts: low power, coupling in a minority of lineages, aligned RT core excludes the Ec86 binding fragment\\
@@ -386 +389 @@ Do published systems anchor the candidates? &
-12 exact RNA matches, 10 with the assayed RT &
+12 exact RNA matches, 10 with the assayed RT (of 43,255 combinations) &
```

## Re-review edits (relative to 427dc55)
```diff
diff --git a/TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex b/TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex
index 0daa2b1..1a3ec70 100644
--- a/TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex
+++ b/TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex
@@ -95 +95 @@ These are two separate experiments, not bounds on one effect. In the second desi
-The controls show that this signal cannot be read as partner-specific.
+In the larger design, the controls do not allow this signal to be read as partner-specific.
@@ -228,0 +229 @@ does not by itself show that it is a retron component.
+{\emergencystretch=2em
@@ -236 +237 @@ rather than found by an unbiased survey, and neither defines a new
-retron class.
+retron class.\par}
@@ -244,3 +245 @@ differed (13\,\%). The corresponding figure for pairs with identical
-RNAs was 201 of 1,270 (16\,\%). The two sets are not matched controls,
-and the few differing proteins were mostly general cellular functions
-rather than plausible retron accessory factors. No excess change in
+RNAs was 201 of 1,270 (16\,\%). The two sets are not matched controls. No excess change in
@@ -384 +383 @@ MI residual at most 44\,\% (host genus preserved), 0.07\,\% (RT identity
-$\geq$ 95\,\% preserved); permutation floor reached &
+$\geq$ 95\,\% preserved); residual exceeds the null at $\geq$ 80\,\% identity in all five groups &
```

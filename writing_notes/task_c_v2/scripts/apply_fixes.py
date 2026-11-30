import re, sys
p = sys.argv[1]; s = open(p).read()
def sub(old, new):
    global s
    pat = r'\s+'.join(re.escape(t) for t in old.split())
    m = re.findall(pat, s)
    assert len(m) == 1, (len(m), old[:70])
    s = re.sub(pat, lambda _: new, s, count=1)

# R1 wording
sub("whether RT sequence helps identify the RNA found beside it;", "whether RT sequence helps identify the RNA associated with it;")
sub("and a candidate RNA observed together. It is not a catalogue of retron",
    "and a candidate RNA observed together (the full release; the canonical set used in \\cref{rt-mining-characterization} has 43,252). It is not a catalogue of retron")
# retrieval design paragraph
a = s.index("If an RT's sequence carries information about its RNA, it should help")
b = s.index("The association was detectable but modest.")
s = s[:a] + """If an RT's sequence carries information about its RNA, it should help
pick the RNA associated with it out of a line-up. Each query paired a
representative RT, from a cluster of RTs sharing at least 50\\,\\%
identity, with a representative RNA, from a cluster sharing at least
80\\,\\% identity, found with members of that RT cluster; for most queries
these two representatives were not themselves observed together. The
line-up contained that RNA and \\emph{decoy} RNAs of the same
covariance-model family and the same host genus that were not partners of
the query RT. The decoys were real candidate retron RNAs, not shuffled
sequences, so the task was harder than telling a retron RNA from
arbitrary sequence. Candidates were ranked by a vote of the query's five
closest RT relatives, excluding relatives that share a partner with the
query: each candidate was scored by how close it lay to the RNAs that
accompany those relatives. Performance is expressed as the area under the
receiver-operating characteristic curve (AUC), the probability that the
associated RNA is ranked above a decoy: 0.5 is chance. Restricting decoys
to one genus limits broad taxonomic differences but does not hold RT
ancestry or cassette history constant.

""" + s[b:]
sub("against 0.490 for randomised rankings.", "against 0.490 for a random-score check; no interval was computed for the validated set.")
sub("These are two separate experiments, not bounds on one effect.",
    "These are two separate experiments, not bounds on one effect. In the second design, full RNA sequence ranked above both length (by 0.055 AUC) and 3-mer composition (by 0.041), the reverse of the order in the first, so the order of the controls is not stable between designs.")
sub("both above the full sequence.", "both at least as high as the full sequence.")
sub("RNA families differ systematically, and related RTs", "Subtypes of RNA within a family differ systematically, and related RTs")
sub("""Two checks matter for interpretation. Counting each cluster of closely
related RTs once, instead of each query, left the full-sequence margin
essentially unchanged, although the order of the controls shifted.
Conversely, validating the genus labels mattered greatly.""", "Validating the genus labels mattered greatly.")
sub("it ranked the co-observed RNA at least as well", "it ranked the cluster-associated RNA at least as well")
sub("same-genus decoys (52 queries; RT minus neighbour AUC", "same-genus decoys (52 queries in three groups from two RNA families; RT minus neighbour AUC")
# architecture
sub("with the candidate RNA on the opposite strand.", "with an opposite-strand RNA call from one covariance-model family, whose relationship to the RT is unresolved.")
sub("and 40\\,\\% of them carry one identical gene set. Several of the domain families involved bind nucleic acids in other systems.",
    "and 40\\,\\% of them carry one identical gene set, so it is near-clonal. Some of the domain families involved are nucleic-acid-binding in other systems (for example the NikA-like mobilisation-protein family, PF21983), but no function in retrons is inferred.")
sub("After accounting for relatedness the independent comparisons are far fewer, no outgroup",
    "After accounting for relatedness the independent comparisons fall to 19 at the exact-RT grain and 12 at the 30\\,\\%-identity RT-cluster grain, and to 2 when exact-RT comparisons exclude pairs from one genus; no outgroup")
# MI
sub("Five groups were examined, one of them an outgroup.",
    "Five groups were examined, one of them an outgroup. They contained 443--1,522 systems each; the effective number of independent sequences (at 80\\,\\% identity) was 241--550 in the four groups for which it was computed, and 161--170 RT-core positions and 120--215 RNA consensus positions varied.")
sub("RNAs were reassigned among RTs while preserving a chosen relationship.",
    "RNAs were reassigned among RTs while preserving a chosen relationship; the preserved groups were single-linkage components at the stated identity, and for the host-genus rung members without a valid genus formed one block.")
sub("""Preserving host genus left a mean residual of 44\\,\\% (range
36--64\\,\\% across groups), whereas preserving groups of RTs with at least
80\\,\\% identity left 2.6\\,\\%, and groups with at least 95\\,\\% identity
0.07\\,\\% (\\cref{fig:taskc:mi-ladder}). The apparent dependence thus
follows fine-scale RT relatedness much more than host taxonomy.""",
"""Preserving host genus left a mean residual of 44\\,\\% (range
36--64\\,\\% across groups); this is an upper bound, because members without
a valid genus (6--44\\,\\% of members, by group) were shuffled together as
one block. Preserving groups of RTs with at least 80\\,\\% identity left
2.6\\,\\%, and groups with at least 95\\,\\% identity 0.07\\,\\%
(\\cref{fig:taskc:mi-ladder}). The apparent dependence is largely
reproduced when RNAs are reassigned only among close RT relatives,
although at that level many systems have no relative to exchange with
(25--54\\,\\% of systems at 95\\,\\% identity).""")
sub("A separate analysis of three groups, which reassigned", "A separate analysis of three RNA families (two of them among the five groups above), which reassigned")
sub("""Reassignment among identical genomic windows was largely uninformative,
because most systems have a unique window and there is nothing to
exchange.""", """Reassignment among identical genomic windows (not shown) was largely
uninformative, because most systems have a unique window and there is
nothing to exchange.""")
sub("""had adequate case numbers in
only five of 18 family groups and found no robust coordinated
substitution.""", """gave a testable result in
only four of 18 family groups (three found no candidate positions; the
fourth gave candidate positions that were confounded with host lineage)
and found no robust coordinated substitution.""")
sub("""These are failures to detect, not demonstrations of absence. Controls""",
"""These residuals are small but not zero: with RNAs reassigned among RTs of at least 80\\,\\% identity, 1--5\\,\\% of the mean dependence remained and exceeded every replicate in all five groups; at 95\\,\\% identity, 0.03--0.11\\,\\% remained, exceeding every replicate in three groups. They are unexplained, not evidence of coupling. In a planted-signal test on one family (Type~I-C1/I-C2), a coupling carried by all or 75\\,\\% of systems was recovered (rank 1 of 17,472 pairs), but one carried by 50\\,\\% or 25\\,\\% was not (ranks 8 and 79; $p=1.0$ against a clade-preserving null), so coupling confined to a minority of lineages would not have been detected. Controls""")
sub("""An RNA-binding fragment of the
\\emph{Escherichia coli} Ec86 RT spanning residues 255--320
\\cite{inouye2004} lies entirely outside the 191 positions compared, so
these tests could not examine that interaction.""",
"""A purified C-terminal thumb-domain fragment of the \\emph{Escherichia coli}
Ec86 RT (residues 255--320) binds the recognition stem-loop of its own
ncRNA, and the corresponding fragment of another retron RT binds its own
stem-loop but not Ec86's \\cite{inouye2004}. This region lies entirely
outside the 191 positions compared, so these tests could not examine the
part of the RT with direct evidence of partner discrimination.""")
# figure 3
sub("figures_task_c/drafts/fig3_mi_null_ladder}", "figures_task_c/drafts/fig3_mi_null_ladder_v2}")
a = s.index("\\caption[Mutual information and preserved relationships]{")
b = s.index("\\label{fig:taskc:mi-ladder}")
s = s[:a] + """\\caption[Mutual information and preserved relationships]{\\footnotesize
\\textbf{Apparent amino-acid--nucleotide dependence is largely reproduced by
reassignment among close RT relatives.} \\textbf{(a)} Each point is the
residual: the fraction of the observed mean mutual information not
reproduced when RNAs are reassigned while one relationship is preserved
(RT: RT sequence identity). A low value means the preserved relationship
reproduces most of the dependence. RT-identity groups are single-linkage
components at the stated identity; members without a valid host genus
formed one block, so the host-genus residual is an upper bound.
\\textbf{(b)} The percentage of systems that sit alone in their block at
each preserved relationship: these cannot be moved, so the more there are,
the more of the dependence a reassignment leaves in place. Preserving close
relatives can also absorb genuine coupling among them.}
""" + s[b:]
sub("and positional dependence largely disappears when close RT relatives are held together.",
    "and positional dependence is largely reproduced when RNAs are reassigned only among close RT relatives.")
# table
sub("""Does RT sequence rank the co-observed RNA among real decoys? &
AUC 0.554 against 0.490 (1,520 queries); RNA length alone 0.577 &
Association above randomised ranking &
Partner-specific information or recognition\\\\""",
"""Does RT sequence rank the cluster-associated RNA among same-family, same-genus decoys? &
AUC 0.554 (random-score check 0.490; no interval; 1,520 queries); RNA length alone 0.577 &
Association above a random-score check &
Partner specificity or recognition; the order of the controls differs between the two designs\\\\""")
sub("""RNA-identical pairs &
No excess change detected &
Accessory function or direction of change\\\\""",
"""RNA-identical pairs &
No excess change detected &
Accessory function, direction of change, or power (12 RT lineages)\\\\""")
sub("""MI residual 44\\,\\% (host genus preserved), 0.07\\,\\% (RT identity
95\\,\\% preserved) &
Dependence tracks RT relatedness &
Absence of contacts, especially outside the aligned RT core\\\\""",
"""MI residual at most 44\\,\\% (host genus preserved), 0.07\\,\\% (RT identity
$\\geq$ 95\\,\\% preserved); permutation floor reached &
Dependence largely reproduced by close RT relatedness &
Absence of contacts: low power, coupling in a minority of lineages, aligned RT core excludes the Ec86 binding fragment\\\\""")
sub("""12 exact RNA matches, 10 with the assayed RT &
Sequence correspondence &""", """12 exact RNA matches, 10 with the assayed RT (of 43,255 combinations) &
Sequence correspondence &""")
open(p, "w").write(s)

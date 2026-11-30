# Amendments to TASK_C_V2_FINAL_REVIEW.md (independent check, 2026-11-30)

Checked against:
- `O09_null_ladder.tsv` (starter bundle);
- the chapter on `main`;
- Inouye et al. 2004, *J. Biol. Chem.* 279:50735–50742, doi:10.1074/jbc.M408462200 (abstract).

**Overall.** Approve the review's direction. Implement it with the four corrections and two decisions below. Items marked [A] that would put a number into the chapter need a read-only check before they go in.

## Verified as stated
- 44 % = mean of the five N2c (host-genus) residuals: 0.355, 0.396, 0.640, 0.450, 0.369.
- 2.6 % = mean of N2a (RT ≥ 80 %); 0.07 % = mean of N2b (RT ≥ 95 %). The chapter's numbers are correct.
- The direction of M2 is correct. Pooling members with no valid genus into one block lets the genus null shuffle them freely. The null then destroys more dependence, so the 44 % genus residual is an upper bound.
- Ec86 (D3, item 27) is resolved; see §3.

## 1. Corrections to the review's proposed wording (necessary)

**C1. M1 / item 6: the proposed sentence is wrong on two points.** The review proposes: "stayed marginally above every buildable lineage null (1–5 % of the mean; permutation floor reached); no individual pair exceeded it." O09 shows:

| Rung | Mean residual | Mean-MI p | Strongest single pair (p_mi_max) |
|---|---|---|---|
| RT ≥ 80 % (N2a) | 1.1–4.5 % | 0.0099 (floor) in all 5 | 0.0099 TypeIA_IIAI, 0.030 OutgroupA; 0.32–1.0 elsewhere |
| RT ≥ 95 % (N2b) | 0.03–0.11 % | floor in 3; 0.020 XIII-B; **0.099 TypeIA_IIAI** | 0.76–1.0 |

So "1–5 %" holds only at 80 %, the floor is not reached in every group at 95 %, and single pairs *did* exceed the 80 % null in two groups. Use instead:

> "These residuals are small but not zero: with RNAs reassigned among RTs of at least 80 % identity, 1–5 % of the mean dependence remained and exceeded every replicate in all five groups; at 95 % identity, 0.03–0.11 % remained, exceeding every replicate in three groups. They are unexplained, not evidence of coupling."

This replaces "These are failures to detect, not demonstrations of absence". Keep the sentence that follows.

**C2. M2: the figure title and synthesis row must change, not only the methods.** At RT ≥ 95 %, 1,003 of 1,522 rows form separate blocks (the review gives 25–54 % singletons), against 187 blocks for host genus. A null that can move fewer rows reproduces more of the observed dependence by construction. The contrast "follows RT relatedness more than host taxonomy" therefore partly reflects block granularity.
- *Figure 3 title:* "Apparent amino-acid–nucleotide dependence is largely reproduced by reassignment among close RT relatives."
- *Text, l. 276–277:* replace "follows fine-scale RT relatedness much more than host taxonomy" with "is largely reproduced when RNAs are reassigned only among close RT relatives, although at that level many systems have no relative to exchange with".
- *Synthesis row 4 "Supported":* "Dependence largely reproduced by close RT relatedness" (replacing "Dependence tracks RT relatedness").

**C3. R4: "OutgroupA is 0.3913 (0.246–0.536), below chance" is wrong.** The interval includes 0.5. Write "the outgroup family did not exceed chance (0.39; interval 0.25–0.54)" or omit it. The ordering reversal between the two designs (full sequence above length and 3-mer in the 274-query design) stands, from `P10_ablation_contrasts.tsv` [V by the session].

**C4. R1 / item 2: do not put "about one third" into the chapter.** It comes from an unscripted upper-bound tabulation [A], which the review's own rule excludes. Describe the unit instead:

> "Each query paired a representative RT (50 % identity cluster) with a representative RNA (80 % identity cluster) found with members of that cluster; for most queries these representatives were not themselves observed together."

The "most" rests on the producer's own code comment (`c02:11–17`) [V].

## 2. Smaller points
- **R3:** "the margin over 0.5 is 0.054, not 0.064" corrects a claim the chapter does not make. It reports 0.554 against 0.490, which is accurate once 0.490 is called a random-score check. Apply only the naming change and the "no interval" clause.
- **A1:** before deleting the sentence, check which Pfam family "NikA-like" is. The nickel-transport binding protein NikA and the conjugative-relaxosome protein NikA (a DNA-binding ribbon-helix-helix protein) share the name. If it is the latter, the reviewer's reason is wrong, although deleting or qualifying the sentence is still right.
- **M3 / item 8:** the effective sequence numbers and alignment columns are [A]. Verify them from producer tables before they enter the text, or keep only the qualitative sentence ("coupling confined to a minority of lineages would not have been detected"), which the planted-signal table supports.
- **A2, A4:** the wording changes need no new numbers in the text, so they can go in as proposed.

## 3. Ec86 (D3), resolved
Inouye et al. (2004) purified the 66-residue C-terminal fragment RT-Ec86-(255–320), a putative thumb domain. It bound a 28-base RNA containing the branching G and a recognition stem-loop (Kd 5 × 10⁻⁸ M). The corresponding fragment of another *E. coli* RT (Ec73, 251–316) did not bind the Ec86 RNA but bound its own stem-loop.

The chapter's sentence is accurate. I recommend strengthening it (optional, but high value), because this is the one piece of direct evidence for partner-specific recognition, and it lies outside the region tested:

> "A purified C-terminal thumb-domain fragment of the *Escherichia coli* Ec86 RT (residues 255–320) binds the recognition stem-loop of its own ncRNA, and the corresponding fragment of another retron RT binds its own stem-loop but not Ec86's \cite{inouye2004}. This region lies entirely outside the 191 positions compared, so these tests could not examine the part of the RT with direct evidence of partner discrimination."

## 4. Author decisions
- **D1:** keep 43,255 and add "(full release; 43,252 in the canonical set used in chapter 2)". The analyses were run on 43,255.
- **D4, D5:** leave the wording unchanged until the session quotes the specific lines of `targeted_v2` (for the HEAT component) and states the Pfam search status of the differing groups.
- **Optional items 21–24:** item 21 is worthwhile (singleton fractions make panel (a) interpretable and support C2). The rest are at your discretion.

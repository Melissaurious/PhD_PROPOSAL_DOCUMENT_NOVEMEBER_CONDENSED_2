# PhD proposal — first-practice presentation storyboard

**1 December 2026 — editorial draft, not slides.** This is a rapid build guide based on the full study guide, the externally supplied PROPOSAL_TALK_PLAN_v2.md and the existing scientific chapters. The committee's actual time allocation is not known. A 15-slide route is proposed; for a short practice, combine or move slides 4, 10 and 13 to backup. **Do not remove slide 14: the proposed functional experiment is central to the proposal.**

**One-sentence research story:** We want to understand and predict which retron RT–ncRNA combinations productively make RT-DNA. Mining supplies candidate native associations, molecular analysis suggests determinants and uncertainties, evolutionary controls distinguish lineage history from partner information, models probe correspondence, and experiments must establish productive compatibility and cross-reactivity.

**Status rule:** Mark every panel as [COMPLETED COMPUTATIONAL], [PUBLISHED EXTERNAL], [PROPOSED EXPERIMENT], or [INTERNAL LAB — STATUS TO VERIFY]. Do not show all four as though they were one evidence class.

## Main practice route: 15 candidate slides

| # | Title and claim | Main visual | One central speaking point / avoid |
|---|---|---|---|
| 1 | **Predicting productive RT–ncRNA compatibility** — the project in one biological question | Simplified RT + ncRNA → RT-DNA mechanism | We seek functional rules, not just natural partner retrieval |
| 2 | **Retrons connect RNA recognition to DNA production** — why this system? | Annotated retron RT, a1/a2, msr/msd, branch G and RT-DNA | Distinguish precursor, processed product and effector; know the 2′–5′ branching chemistry |
| 3 | **Sequence divergence is not an orthogonality guarantee** | Published Mva1/Efe1 cross-use finding with editing assay label | Mva1 cross-use at roughly 33–36% RT identity; Efe1 more cognate-selective in tested panel at higher identity; this is not a purified binding or RT-DNA matrix |
| 4 | **Different protein–RNA datasets answer different questions** [optional] | Small table: CLIP site, in-vitro affinity, structure, retron genomic association, measured RT-DNA | Task mismatch motivates an association resource but does not make its labels biochemical truth |
| 5 | **Research objectives and evidence boundary** | Five-step question → evidence flow | Discovery → molecular features → evolutionary correspondence → prediction → future functional validation; binding is separate |
| 6 | **Building a traceable molecular resource** | Existing counting-unit ladder + compact pipeline | 3,059,700 RT-anchored records ≠ 78,287 exact retron-labelled RTs ≠ 563,701 retron-labelled physical loci; all are not experimentally proven retrons |
| 7 | **What the RT tells us—and what it cannot** | Position-aware region-X motif result; optional feature matrix | On 65,924 measurable proteins: mapped region-X His about 95.2% versus literal NAxxH about 68.7%. Correct position is not retron exclusivity |
| 8 | **The RNA has a boundary and evidence problem** | Existing Task B F1 + one precursor/CM/mature state schematic | 89/175 reference ncRNAs detected by retron CM; 40 of the missed group have no matching model in library. A CM interval is not a verified precursor |
| 9 | **Shared cassette ancestry can mimic RT–RNA coevolution** | Task C neighbour-versus-RT congruence Figure 2 | Mean correlation with neighbour 0.707 versus 0.597 with RT in examined groups; historical linked-gene control is not a binding negative |
| 10 | **The null has a molecular-window limit** [optional] | Task C MI-null ladder / Ec86 binding-fragment annotation | Close-relative restrictions remove much MI but reduce shufflability; experimentally implicated Ec86 RT 255–320 lies outside the tested 191 aligned core positions |
| 11 | **Do generic interaction scores actually select the partner?** | Study I 6×6 predictor diagnostic | Pair scores frequently dominated by molecule-wide effects; exactly additive rankings can have Recall@1 = 1/6 with no partner specificity |
| 12 | **Conditional RNA modelling learns associations, not activity** | Study II figure + simple protein encoder → RNA decoder | Pilot RNA-choice 2AFC: different family 0.9304, same family 0.6035; lower NLL is learned sequence likelihood, not functional compatibility |
| 13 | **What the completed work taught us** | Compact 4-row Problem → Control → Lesson → Next decision table | Better annotation windows, ancestry controls, molecular-only baselines and measured outcomes are actionable consequences, not separate limitations |
| 14 | **Next: measure native and alternative RT–RNA function** | Blank 6×6 RT–RNA matrix with six intended outlined and thirty unknown cells; assay control decision gate | Establish competent native reactions, product identity, limits and reproducibility before calling alternatives low/nonfunctional; Yara leads lab execution |
| 15 | **A conditional, collaborative research programme** | 30-month roadmap + small contribution key | Your leadership: resource, biological priors, evidence, evaluation and candidate selection; Yara experimental measurements; Junfan architecture; exact attribution to be confirmed |

### Practice closing sentence
**I have established a large, auditable candidate resource and tested which molecular and evolutionary evidence is informative. The next decisive step is to measure RT-DNA production across controlled combinations, then test whether the molecular features improve prediction and design beyond simple sequence and ancestry baselines.**

## The minimum visual set — paths verified in GitHub

The paths listed here were checked against the current repository tree on 1 December 2026.

| Purpose | Existing verified asset |
|---|---|
| Unit ladder | `figures_db_thesis_section/A1_unit_ladder.png` |
| Redundancy example | `OVERLEAF_FIGURES_2026-11-23/figures/N23_retron_only_multiplicity_v01.png` |
| RT feature matrix | `figures_task_a/FigC_feature_matrix.pdf` |
| RT phylogenetic placement (backup) | `figures_task_a/F46c_tierA_placement.pdf` |
| RNA sequence discrimination | `figures_task_b/drafts/F1_discrimination_vs_deployability.pdf` |
| RNA architecture (backup or mechanism) | `figures_task_b/drafts/F3_Ec67_Ec86_architecture_map.pdf` |
| RNA covariation/power (backup) | `figures_task_b/drafts/F4_covariation_vs_power.pdf` |
| Native correspondence vs neighbour | `figures_task_c/drafts/fig2_congruence_comparator_v2.pdf` |
| Updated MI null ladder | `figures_task_c/drafts/fig3_mi_null_ladder_v2.pdf` |
| Generic predictor 6×6 diagnostics | `DL_FINAL_FIGURES_2026_11_29/figures/Figure1_StudyI_predictor_diagnostic.pdf` |
| Conditional RNA model results | `DL_FINAL_FIGURES_2026_11_29/figures/Figure2_StudyII_conditional_correspondence.pdf` |

The published cross-use example, unified retron mechanism, compact evidence ladder and proposed functional matrix may need simple redrawn diagrams. Do not use unpublished laboratory outcomes or invented activity heatmaps. Use proper attribution for external published panels.

## What to exclude in this first practice

Full myRT/PADLOC parameter table; complete type frequencies; all Taxonomy plots; all RT cohort rates; every RNA structure/covariation control; every mutual-information model configuration; full model leaderboard; every benchmark metric; speculative new complex architectures. These belong in explanations or backup. The main talk needs the best evidence and the experiment it motivates.

## Specific facts to check before speaking

1. The in-house barcode workflow: actual code, selection register and product measurements. **Not yet verified**.
2. Exact assay status: have cognate positives, purified or cell-free preparations, RT-DNA product identification and negative controls been demonstrated? **Do not assume completion**.
3. Whether Yara's diagnostic requires molecular RT–RNA orthogonality, distinguishable barcode outputs or multiplexed sensor isolation; these are different.
4. Dataset crosswalk for Task C full-release 43,255, canonical 43,252 and historic 30,924 pairs; **do not pick one as the final validated training set**.
5. Who designed and ran each model evaluation or experimental step; collaborator attribution requires your confirmation.

## A five-hour preparation allocation for the user

| Block | Focus | Output |
|---|---|---|
| First 30 minutes | Freeze 12–15-slide route, highlight the primary story, select existing figures | Titles and slide order |
| Next 2 hours 30 minutes | Build the main visuals and minimal text directly; copy only verified source plots | Complete rough deck |
| Next 45 minutes | Check slide claims, labels, evidence status, readable plot typography | Scientifically defensible draft |
| Next 45 minutes | Give a full practice out loud without reading; identify weak transitions | Speaker notes and edits |
| Final 30 minutes | Tighten opener/conclusion and the most confusing 2–3 slides; leave backup for later | Practice-ready presentation |

Do not spend the first several hours reading all 15,000 words of the study guide. Read it selectively when you are uncertain about an explanation. Keep original sources open for detailed questions.

## Day-after refinement

After the initial practice: improve graphics and citations, reconcile source numbers, review the scientific status of the laboratory/barcode work, and practice handling the main conceptual questions: why genomic association is not activity, how ancestry creates correlation, why retrieval can be additive, why conditional NLL is not affinity, and what an undetected RT-DNA product means.

**Underlying scientific source:** original six thesis chapters in this GitHub repository, the standalone study guide and the uploaded external plan. The storyboard is an editorial synthesis and contains no new numerical calculation or experiment.

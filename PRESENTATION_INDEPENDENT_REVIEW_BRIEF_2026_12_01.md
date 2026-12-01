# Independent committee-style review of the consolidated PhD presentation

## Your assignment

Act as a scientifically critical professor and mid-evaluation committee reviewer. The author is studying and refining an oral PhD proposal presentation about retron RT–ncRNA molecular characterization, native correspondence, DL prediction, and functional compatibility.

**Do not silently rewrite or overwrite files.** The primary work now resides in `PRESENTATION_REFINED_SLIDES_MAIN_2026_12_01.tex`, which includes its subject modules in scientific order. Return a focused review report with proposed changes and evidence locations; submit edits in a separate branch or as a PR only if invited.

## Authoritative sources

Read the exact latest content of:

- `PRESENTATION_REFINED_SLIDES_MAIN_2026_12_01.tex` and its nine included files.
- `RT_MOLECULAR_CHARACTERIZATION_V2.tex`
- `ncRNA_MOLECULAR_CHARACTERIZATION__FINAL_ITERATION.tex`
- `TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE_V2.tex`
- `RETRON_DL_CORRESPONDENCE_UNIFIED_CONDENSED_2026_11_29.tex`
- `PROPOSAL_COMPACT_2026_11_30/02_DATABASE_COMPACT.tex`
- `PRESENTATION_PRACTICE_STORYBOARD_2026_12_01.md`

The longer background chapters `01_RESEARCH_ARGUMENT.tex` through `10_DEFENSE_AND_READING.tex` are references, **not** material to append wholesale to the new focused guide.

## Review criteria

1. **Narrative:** Does the order convincingly move from biological aim to evidence production, limits of inference, and the next discriminating experiment? Is each experiment motivated rather than enumerated?
2. **Slide substance:** For each proposed main slide, is there an understandable, legible figure and one falsifiable or bounded conclusion? Identify unnecessary technical material for backup.
3. **Molecular biology:** Are X/Y historical regions, RT0–RT7, RT catalytic versus retron identity, msr/msd, branching G, RNA structures and incomplete precursor boundaries explained accurately and without universalization?
4. **Populations and units:** Do not conflate 501,561 all-RT exact sequences with 78,287 retron-labelled exact RTs; 23,133 broad 21-model RNAs with the narrower 19-model retron-RNA analyses; or 563,701 physical loci with an independent experimentally verified RT–RNA functional dataset.
5. **RNA detection:** The 175-reference audit has 106 detections from 21 retron-related CMs (89 main retron + 17 additional non-defence retron-like only), 40 references with no corresponding subtype model, 27 model-available misses, and 2 unresolved subtypes. Avoid treating missed calls as absence.
6. **Correspondence:** The full-sequence retrieval AUC was 0.554 in 1,520 valid-genus queries and RNA length alone was 0.577. The neighbour-to-RNA correlation (0.707) exceeded RT-to-RNA (0.597) in the tested 15 groups. Null-preserved RT ancestry explains much of RT/RNA MI; recognition-associated Ec86 residues 255–320 lie outside the 191-position RT core analysis. Do not claim absence of recognition or definitive molecular contacts.
7. **DL Study I:** The generic models were not trained for retron RT-DNA production. Its 6×6 off-diagonal combinations are not experimentally verified inactive. Additive-score Recall@1 is 1/6, and the best selection-adjusted one-to-one test is 96/720.
8. **DL Study II:** NLL and 2AFC are RNA sequence likelihood / genomic association measures, not biochemical activity. Between-family RNA-choice was 0.9304 versus 0.6035 within family; unseen-family generalization has matching limitations and the pilot test includes 16 exact training-pair duplicates among 1,268 test records.
9. **Functional prospect:** Are prospective RT-DNA product identity, positive controls, no-RT/no-RNA controls, RNA boundaries, negative-call detection limits, independence and orthogonality definitions specified?
10. **Attribution and accuracy:** Identify unpublished or unverified lab statuses; distinguish published experimental measurements from the author's computational work and proposed experiments.

## Required output (no files edited by default)

Provide a maximum of twelve prioritized issues. For each, report (a) severity, (b) precise slide/source location, (c) scientific or communication risk, (d) a minimal correction, and (e) whether the correction changes the spoken explanation, projected slide, or backup material. Then provide a revised 12–18-slide storyboard and the three most important likely committee questions.

## Optional deep-learning dossier audit

If the author supplies a ~30,000-word dedicated DL dossier, do **not** simply incorporate its length into slides. Use it to verify data partitions, model outputs, baseline formulations, negative-label assumptions, scoring transformations, pseudoreplication, exact pair leakage, 720-assignment adjustment, conditional NLL interpretation, 2AFC construction, within-family controls, and family holdout composition. Report only findings that would materially change main-slide claims, and move fine technical derivations to backup. Clearly identify any claims that cannot be verified from the available source evidence.

## Coordination

One session should edit the canonical slide guide. This reviewer should submit suggestions, evidence disputes and replacement wording in a review document or a separate branch, never simultaneous writes to the same GitHub file.

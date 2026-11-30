# Task C V2 — re-review of the congruence-figure revision

*Commit `9893aaadede2fa8144bdf067c7bd41df8f7583f6` on `task-c/v2-concise-2026-11-30`, against review version 2. Read-only; nothing changed.*

## Verdict: approve after three small text fixes

The figure, caption and text implement the approved review faithfully. Every number traces to P08/P09. The branch merges cleanly into current `main`.

**Urgency.** `main` already includes the V2 chapter at `b7fa68d` (`Thesis.tex` line 307). The thesis compiled from `main` therefore still shows the old three-panel figure and the withdrawn "nine groups supported" sentence. Merge the fixes soon.

## Verified

| Check | Result |
|---|---|
| Review copy in `writing_notes/task_c_v2/review/` | byte-identical to the approved version 2 |
| P08 hash pinned in the script (`7226098d…`) | matches the producer export |
| P09 hash (`6121b7c2…`) | matches; P09 reproduces from P08 |
| Script hash in sidecar | matches the committed script |
| `style_taskc.py` | identical to the reviewed house style |
| Row selection | producer's only: eligible, then `frac_in_operon >= 0.80`; asserts 19 = 15 + 4 |
| Main figure | 145 × 148 mm; text 8.8–9.5 pt; matches the approved design; no per-group significance |
| Rank supplement | values match P08 `delta_rho` and P09 rank intervals |
| Text edits (review §8) | all six applied as worded |
| Synthesis table | "14 of 15 estimates negative" |

The session's own judgement calls are all acceptable:
- full group IDs;
- the P08 hash taken from the export;
- 148 mm height;
- a `\footnotesize` caption (10 pt at 12 pt body);
- a hard-coded Borg path (not secret; provenance is by hash).

## Necessary before merging

1. **Quantify or delete the robustness clause.** "Both the median group and the mean without the two most extreme groups agree" states a result without numbers.
   - *Preferred:* "(median −0.082; −0.084 without the two most extreme groups, 12 of 13 negative)". Record both in `NUMBER_VERIFICATION.tsv`, with source P08 and `check_p08.py`, and copy that script and its output into `writing_notes/task_c_v2/review/`. They are simple descriptive statistics of P08 values.
   - *Alternative:* delete the clause.
2. **Fix an ambiguous reference.** "A retrieval test pointed the same way" now follows the sentence about the four exploratory groups, so "the same way" can be read as referring to them. Start a new paragraph: "A retrieval test also favoured the neighbour: …".
3. **Make the supplementary caption state what its panel shows.** Moving the rank scale to the supplement was approved on condition that the outside-operon rank result stays visible. Add: "On this scale 12 of 15 in-operon estimates are negative. All four exploratory groups are positive; as in Fig. X they are too few and too heterogeneous to test whether operon position matters." (Verified from P08.)

## Optional

- Move the supplementary figure from an in-chapter `\section*` to the thesis appendix. The chapter would drop to about 11 pages.
- Give the block headers a white background: in the rank figure, "Neighbour mostly outside…" runs across the zero line.
- Loosen the line spacing of panel B's row labels.
- Use `\cref` instead of `Fig.~\ref` for consistency with the chapter.
- Supplementary tables from review §5: none is now needed to defend a claim, because the slope is gone and the partial correlations are in the text. A single appendix table of the 19 groups would support the caption's caveat about evolutionary rate. It would list ID, family, systems, % in operon, r(RT,RNA), r(nb,RNA), Δr, Δρ, mean distance per molecule and aligned columns.
- The sidecar records `built_on_commit b7fa68d` (the parent). That is acceptable because the script is hash-pinned.

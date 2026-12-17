---
type: reference
owner: AIIC
updated: 2026-12-10
sources: [doc:AI04-technical-report-20260630, doc:AI04-presentation-20260707, doc:AI04-RC-report-20260312, doc:cleavage_visualizer-notebook, doc:dc_visualizer-notebook]
---
# AI04: Reverse Cleavage (RC)

Sources: AI04-R (technical report AI04, 2026-06-30) · AI04-S (AI04 presentation, 2026-07-07) · AI04-M (AI04 (RC) report, 2026-03-12) · NB-CV, NB-DC (visualisation notebooks). The originals are listed in the [external documents register](../../../shared/registers/external-documents.md); figures and formulas are only in the originals ("see original"). The models are described, never their weights or internal values. Later results per phase: the [project timeline](../timeline/README.md).
## Summary

- AI04 detects Reverse Cleavage: blastomeres that had separated merge again or fail to separate completely in early cleavage (AI04-R - Giới thiệu).
  - RC1: cell reduction or failed division at the 1st division. RC2: at the 2nd or 3rd division onward (AI04-R - Giới thiệu). ASTEC's wording in Phase 4: RC1 = reduction / failed division (AC) in the first division; RC2 = in the 2nd division onward (AI04-R - F-RC v4.0).
  - The other cleavage abnormality, Direct Cleavage (DC), is AI03 (AI04-R - Giới thiệu).
- Pipeline input: 1 timelapse (many frames); output: Normal, RC1 or RC2 (AI04-R - Pipeline; AI04-S - slide 2).
- Three modules (AI04-S - slide 3; AI04-M - slide 6):
  - AI Module (AI05): counts cells per frame (classifier DINOv2 & Mask2Former, AI04-R - F-RC v1.0).
  - Smooth Module: post-processing that smooths the AI05 sequence (CRF, from F-RC v2.0).
  - Logic Module: applies rules to the smoothed output and gives the final class.
- Logic versions: ASTEC-RC (A-RC, rule from ASTEC Q&A answered 16/10/2025, No.15) → F-RC v1.0 → v2.0 (+ Smooth) → v2.1 (called v3.1 in `AI04-M`) → v4.0 (Phase 4) (AI04-R, AI04-M).
- Latest results: on the 229-embryo set, logic v2.1 gives Normal 100% / RC1 93.22% / RC2 92.85%, full pipeline 93% / 83.05% / 70% (AI04-R - F-RC v3.1 results). v4.0 gains "~6%" for logic and pipeline, mostly in RC1 (AI04-S - slide 20); v4.0 tables: see original, `AI04-R` and `AI04-S` slides 12-13.
- Main blocker in Phase 4: label ≠ data (Normal samples that contain RC; RC2 samples that match the RC1 pattern); ASTEC response time ~1 month (AI04-S - slides 19-20).

## Details

### Pipeline modules

| Module | Task | Ref |
|---|---|---|
| AI Module (AI05) | counts cells per frame; writes json with the cell count per frame | AI04-R - Pipeline; AI04-S - slide 3 |
| Smooth Module | CRF (Conditional Random Field) trained with L-BFGS on ASTEC-labelled sequences; removes spikes such as 1→3→2 → 1→2, and 5→4→5 → 5→5→5 when the 4-cell probability after CRF is low (0.33); keeps it when high (0.87) | AI04-R - F-RC v2.0; AI04-M - slides 30-31 |
| Logic Module | rules on the smoothed counts → Normal / RC1 / RC2 | AI04-S - slide 3 |

- Smooth training steps: split data and labels into train / val → train CRF → infer new data. Learning and inference are the same as the DC Smooth Module; only the training data differ (AI04-R - F-RC v2.0).
- The pipeline is unchanged since the report to ASTEC on 18/11/2025; only the Logic Module changed afterwards (AI04-M - slide 4; AI04-R - F-RC v3.1).
- Old customer design says AI04 = "RC Detection, whole period"; engine code differs (see [TIMEAXIS](../external-docs/timeaxis.md), code wins) — not re-checked here.

### Versions

| Version | Date | Change | Metrics (logic; pipeline) | Ref |
|---|---|---|---|---|
| A-RC (ASTEC rule) | rule from Q&A 16/10/2025 | RC1: cell count drops after fully separating at the 1-cell stage; RC2: drop seen at 2-3 cells (formulas: see original, `AI04-R`) | 158-set logic: Normal 100% / RC1 43.9% / RC2 97.78%, overall 80.56%; 191-set pipeline: 59.02% / 25.45% / 78.12% | AI04-R - Kết quả thử nghiệm logic; F-RC v1.0 |
| F-RC v1.0 | not stated | RC must occur within ~4 h after reaching the first stage; extra conditions on increasing times and a minimum gap between observations (formulas: see original). Designed to separate Normal vs RC first, so RC2 not prioritised | 158-set logic: 100% / 78.05% / 84.44%, RC total 81.39% (A-RC RC total 71.09%); pipeline: 60.66% / 74.55% / 62.50% | AI04-R - F-RC v1.0 |
| F-RC v2.0 | not stated (before 18/11/2025 report) | + Smooth Module (CRF); window 0-68 h → 0-52 h; rules to separate RC1 / RC2 by cell count at the change point. "In deployment on TL3/4" | 158-set logic: 100% / 95.12% / 86.67%, RC total 90.69%; 191-set pipeline: 90% / 81.82% / 67.19% | AI04-R - F-RC v2.0; AI04-M - slides 13-15 |
| F-RC v2.1 (= v3.1 in AI04-M) | data to 23/01/2026 | Logic only: function for label-vs-definition conflicts; fast 2-cell stage (<5 h) handling per ASTEC Q&A; hard logic for a few special RC embryos; extra rules for RC2 patterns, DC1 → RC mostly RC1, time-span check for RC1/RC2 disputes, maximise RC catching to protect Normal | 229-set logic: 100% / 93.22% / 92.85%, 95.36%; pipeline: 93% / 83.05% / 70%, 82.02% | AI04-R - F-RC v3.1; AI04-M - slides 12-17 |
| F-RC v4.0 | Phase 4 (02-06/2026); relabel QA 18/05/2026 | First division may be a stage other than 2-cell: if the stage after 1-cell lasts > 5 h it counts as a successful first division (earlier: a 2-cell stage > 5 h was required, else RC1). RC2 logic changed (formula: see original, `AI04-S` slide 11) | v3.1 vs v4.0 tables: see original, `AI04-R` and `AI04-S` slides 12-13; text: logic and pipeline ↑ ~6%, strong in RC1, RC2 unchanged (most wrong RC2 moved to RC1) | AI04-R - F-RC v4.0; AI04-S - slides 11-13, 20 |

- Per-set results (`AI04-M`): 234-embryo logic set: A-RC 100% / 46.93% / 97.26% (81.39%), v1.0 100% / 81.63% / 86.3% (89.27%), v2.0 100% / 95.91% / 83.56% (93.15%), v3.1 100% / 95.91% / 84.93% (93.61%) (slide 13). 255-embryo pipeline set: v2.0 91% / 82.53% / 66.3% (79.94%), v3.1 93% / 82.53% / 70.65% (82.06%) (slide 16).
- 229-set logic v2.0: 100% / 86.44% / 88.57% (AI04-R - F-RC v3.1 results; AI04-M - slide 14); pipeline v2.0: 93% / 81.36% / 67.14%, 80.5% (AI04-R; AI04-M - slide 17).
- Phase 4 gap logic → full pipeline (AI04-S - slide 4): Normal ~7%, RC1 ~10,07%, RC2 ~22,85%. Phase 4 goals: improve RC accuracy; widen the test set, check generalisation, assess Normal embryos (slide 4). Open Phase 4 tasks: wider test set, new Smooth version to solve over-smoothing — not finished (slide 16).

### Datasets (embryos)

| Set | Total | Normal | RC1 | RC2 | Note | Ref |
|---|---|---|---|---|---|---|
| Phase 1 (2024/06 → 2025/03), before processing | 145 | 0 | 68 | 77 | FJS labelled, customer confirmed | AI04-R - Dữ liệu |
| Phase 1, after processing | 33 | 0 | 14 | 19 | labels confirmed by ASTEC | AI04-R - Dữ liệu |
| Phase 2 (2025/04 → 2025/11), before processing | 191 | 72 | 55 | 64 | confirmed by doctor | AI04-R - Dữ liệu |
| Phase 2, after processing | 158 | 72 | 41 | 45 | removed AC wells and under-labelled ones | AI04-R - Dữ liệu |
| RC-LG-1 (logic test, early) | 158 | 72 | 41 | 45 | 33 excluded: RC1/RC2 confusion (no consistent rule), export lost the first part, AC wells (Normal → RC confusion) | AI04-R - Dữ liệu |
| RC-FP-1 (full pipeline test, early) | 179 | 60 | 55 | 64 | all inferred by AI05; 12 Normal from the AI03 (DC) set excluded (model predicts drops → RC) | AI04-R - Dữ liệu |
| Logic = pipeline test set (v2.1 base) | 151 | 60 | 47 | 44 | Normal −12 (RC factor); RC1 +5 error embryos (export lost the start) +1 relabelled RC2 → RC1; RC2 −1 | AI04-R - F-RC v3.1 |
| Supplement 2025/11/19-2025/12/20 | 38 | 0 | 12 | 26 | unused embryos found while FJS re-reviewed train + test + val; labelled and confirmed by ASTEC | AI04-R; AI04-M - slide 8 |
| Supplement 2025/12/21-2026/01/23 | 40 | 40 | 0 | 0 | Normal taken from the AI03 test set; 90% Normal in DC, 10% may be DC | AI04-R; AI04-M - slide 9 |
| Total test set (logic = full pipeline) | 229 | 100 | 59 | 70 | used through Phase 3 | AI04-R; AI04-M - slide 11 |
| Phase 4 total (same 229 embryos) | 229 | 100 | 70 | 59 | 11 embryos relabelled RC2 → RC1 (ASTEC QA 18/05/2026) | AI04-R - F-RC v4.0; AI04-S - slide 7 |
| Phase 3 (batch 2, 2026/02/18) before processing | 547 | 339 | 107 | 101 | | AI04-R; AI04-S - slide 7 |
| Phase 3 after processing (PART 3, FJS labelled) | 135 | 92 | 16 | 27 | being confirmed step by step (label / data mismatch) | AI04-R; AI04-S - slide 7 |
| PART 3 after ASTEC label change | 135 | 79 | 26 | 30 | confirm file covers 17 RC0 embryos, 13 confirmed as FJS judged | AI04-S - slide 17 |
| PART 3 temporary test (logic = pipeline) | 79 | 46 | 19 | 14 | double-checked; the other 56 embryos still have label problems | AI04-S - slide 17 |

### Phase 4 causes and ASTEC confirmations

- Cause 1, RC2 → RC1: data do not match labels; error samples have an RC1 pattern but label RC2 (time conditions: see original, `AI04-S` slide 5) (AI04-S - slides 5-6).
- Cause 2, RC2 → RC1: case 1 with a 2-cell stage (< 5 h), case 2 without a 2-cell stage; case 3 is RC1 → RC2 (formulas: see original, `AI04-S` slides 8-10). Case 2 is a minority in part 1&2 data, so the RC2 formula was changed and re-checked on PART 3 RC2 samples (AI04-S - slide 11).
- Label re-confirmation by ASTEC (AI04-S - slides 6, 19):

| Batch | Samples | Change | Accept rate |
|---|---|---|---|
| `VN_20260303_RC_Confirm` file | 8 | RC2 → RC1 | 62,5% (5 embryos); 37,5% not reviewed (missing later days; resent) |
| `VN_RC1&2_NewErrorAnalysis` file | 15 | RC2 → RC1 | 73,3% (11 embryos) |
| PART 3 Normal (RC0) → RC | 17 in confirm file | RC0 → RC | 76,47% (13 confirmed) |

- PART 3 wrong samples: Normal (RC0) 46 samples, 16 wrong (data contain RC, label Normal → ask ASTEC to change the label); RC2 14 samples, 5 wrong (RC1-like pattern) + 2 (label has no drop point → ask ASTEC to label per frame). Only checked embryos are counted (AI04-S - slide 19). In `AI04-R`: 36 Normal-labelled samples filtered, first batch 17 sent, 13 truly RC1 (76,47%) (AI04-R - F-RC v4.0, Khó khăn).
- Phase 4 priority: avoid serious Normal → RC confusion (medical nature) and raise generality (AI04-R - F-RC v4.0, Khó khăn).
- Conclusion: logic and pipeline ↑ ~6% (strong RC1); on PART 3, RC1 stable vs v4.0, RC0 and RC2 have mismatch / conflict; request: clean data with ASTEC before assessing generality and upgrading Smooth (AI04-S - slide 20).

## Rule logic in the visualisation notebooks (early 2025)

The visualisation notebooks (NB-CV and NB-DC, Google Colab, code only, outputs removed) apply rule logic to the per-frame cell-count results of AI05. Accuracies are those written in the notebook (test set of 2025-02-25, 219 wells, 15-minute frames); no computed result survives.

| Logic | Rule | Normal | RC1 | RC2 | Overall |
|---|---|---|---|---|---|
| Naive | Any decrease between two consecutive frames = RC | — | — | — | — |
| ASTEC original | From the first decreases and increases: RC1 if the first decrease falls between the first and second increase; RC2 if there is more than one decrease, or the last decrease comes after the second increase | 100 % | 38.2 % | 93.8 % | 82.6 % |
| FJS experiment 1 | RC1: a decrease within 4 h of the first increase, followed by 3 stable frames. RC2: any decrease followed by 3 stable frames | 100 % | 100 % | 68.8 % | 90.9 % |

- NB-CV only shades every decrease span: green when it agrees with the RC label (drop to 1 cell with RC1, drop to more than 1 cell with RC2), red when it does not.
- Wells removed from the evaluation are listed with reasons such as "no decrease seen" or "FJS label differs from ASTEC label". Inference (medium): FJS and ASTEC labels were compared per well.

## Conflicts

- ⚠️ F-RC v3.1 on the 229-TL set, two result sets: logic 95,36% with RC1 59 / RC2 70, pipeline 82,02% (P3-R - slides 53-54) vs logic 87,86% with RC1 70 / RC2 59, pipeline 80,53% (P4-R - slides 72-73). P4-R explains only that 11 embryos moved from RC2 to RC1, not the lower v3.1 result ([Phase 3–4](../timeline/2026-phase-3-4.md); [Q-AAI-005](../open-questions.md); old KB OP-055).
- ⚠️ Phase 4 label: "F-RC v5.0" 80,53% → 85,29% (milestone report) vs F-RC v4.0 80,53% → 86,42% (Phase 4 report) ([AI R&D milestones](../../../shared/knowledge/domain/ai-rd-process-and-milestones.md)).
- ⚠️ Version name: `AI04-R` section title "F-RC (v3.1)" but its text and result rows say "v2.1"; `AI04-M` calls the same numbers (229 set: 100% / 93.22% / 92.85% / 95.36%) "v3.1" (AI04-R - F-RC v3.1 vs AI04-M - slide 14). Not resolved; page uses "v2.1 (= v3.1)".
- ⚠️ Phase 3 supplement set: 38 embryos (0 / 12 / 26) (AI04-R; AI04-M - slides 8, 11) vs 36 embryos (0 / 8 / 28, "Phase 3.1") in `AI04-M` slide 10, whose totals are 234 / 255 instead of 229 (AI04-M - slide 10). Both kept; slide 10 numbers are not used above.
- ⚠️ Early full pipeline, A-RC: Normal 59.02% / RC1 25.45% / RC2 78.12% on 60 / 55 / 64 (AI04-R - F-RC v1.0) vs Normal 68.06% / RC1 73.65% / RC2 1.35% (AI04-M - slide 15; 35 / 14 / 50 correct in both).
- ⚠️ Same early set, v1.0 Normal: 36 correct, 60.66% (AI04-R - F-RC v1.0) vs 35 correct, 60.66% (AI04-M - slide 15).
- ⚠️ `AI04-R` dataset table "TỔNG, dữ liệu sau xử lý": 191 / 72 / 109 / 122 — class sums (303) do not equal 191 (AI04-R - Dữ liệu); Phase 1 + Phase 2 rows sum to Normal 72, RC1 55, RC2 64.
- ⚠️ A-RC logic overall: 80,56% on the 158 set (AI04-R - Kết quả thử nghiệm logic) vs 81.39% on the 234 set (AI04-M - slide 13); `AI04-M` slide 14 repeats the 234-set A-RC and v1.0 rows under the 229-set header.
- ⚠️ Phase 4 gap logic → pipeline RC1 "~10,07%" (AI04-S - slide 4) vs 93.22% − 83.05% = 10.17 points from `AI04-R` (F-RC v3.1 tables).

## Open points

- AI04-R / AI04-S slides 12-13 — v3.1 vs v4.0 result tables are images; read the original before quoting v4.0 numbers.
- AI04-R — RC1 / RC2 formulas (A-RC, F-RC v1.0, v4.0) are lost in the extract; read the original.
- AI04-R F-RC v3.1 tables — the "RC (RC1&RC2)" column on the 229 set shows 91.67% / 95.36% with total 229 (looks like an overall including Normal); label unclear. Inference (medium): it is overall accuracy.
- AI04-R — F-RC v1.0 and v2.0 have no date in the extract. Inference (medium): both predate the 18/11/2025 report.

## Phase 5 (report 2026/12/03)

- RC Phase 5: F-RC v4.0 on Part 3 logic 94.30 %, full pipeline 80.65 %; 16 / 22 errors from AI05: the [project timeline](../timeline/README.md).

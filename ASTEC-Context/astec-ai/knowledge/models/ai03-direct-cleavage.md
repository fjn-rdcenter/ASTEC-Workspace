---
type: reference
owner: AIIC
updated: 2026-12-10
sources: [doc:AI03-technical-report-20260701, doc:AI03-presentation-20260707, doc:dc_visualizer-notebook]
---
# AI03: Direct Cleavage (DC)

Sources: AI03-R (technical report AI03, 2026-07-01) · AI03-S (AI03 presentation, 2026-07-07) · NB-DC (DC / RC visualisation notebook). The originals are listed in the [external documents register](../../../shared/registers/external-documents.md); figures and formulas are only in the originals ("see original"). The models are described, never their weights or internal values. Later results per phase: the [project timeline](../timeline/README.md).
## Summary

- Direct cleavage (DC) = abnormal early division: the embryo does not divide by powers of 2 but goes 1 → 3 blastomeres or 2 → 5; such embryos tend to have low blastocyst potential and low pregnancy rate (AI03-R - Giới thiệu).
- Goal of AI03: automatically classify the division pattern of one timelapse (TL) as **DC1, DC2 or Normal** (AI03-R - Mục tiêu).
- Final pipeline = 3 modules: AI Module (AI05, cell count per frame) → Smooth Module (CRF) → Logic Module (F-DC rules). Input: 1 timelapse; output: Normal / DC1 / DC2 (AI03-S - slide 4, 9; AI03-R - F-DC v2.0).
- Latest result: full pipeline Classifier Model (DINOv2 & Mask2Former) + Logic F-DC (v4.1) = 98,43% overall (126/128 TL; Normal 100%, DC1 100%, DC2 92%) on the Phase 3 set of 128 TL (AI03-R - F-DC v4.1; AI03-S - slide 26, 28).
- The ASTEC rule logic ("ASTEC pipeline", built after the ASTEC Q&A of 02/10/2024, on 18/10/2024) scores far lower, mainly on DC2 (AI03-R - ASTEC Pipeline).

## Details

### Definitions and decision logic

| Item | Value / behaviour | Ref |
|---|---|---|
| Normal | divides by multiples of 2: 1 → 2 → 4 → 8 … | AI03-R - Giới thiệu |
| DC1 (ASTEC rule) | in the first 24 h, 1st division: 1 → 3 or more blastomeres; or 2nd division: 2 → 3 or more in < 5 h | AI03-R - ③ DirectCleavage (Logic) |
| DC2 (ASTEC rule) | 2nd division: 2 → 5 or more blastomeres | AI03-R - ③ DirectCleavage (Logic) |
| F-DC logic (FJS) | rewritten as math formulas on the first time each cell count appears (format DHHmmss), with exclusion constraints and a "frames within the next window" condition; formulas not in the extract | AI03-R - F-DC v1.0 (see original) |
| AI Module (⑤ 割卵数の特定 = AI05) | counts blastomeres per frame; output = json of time and cell count per frame | AI03-R - Dữ liệu; AI03-S - slide 13 |
| Smooth Module | post-processing: smooths the AI05 sequence, reduces local noise | AI03-S - slide 4 |
| Logic Module | takes the smoothed output, applies rules, gives the final class | AI03-S - slide 4 |

### Timeline preprocessing (F-DC v1.0)

- Added to clean and normalise input before the DC1 / DC2 logic. Motivation: AI05 misclassifies the cell count in some frames, many repeated frames, times wrong or out of order; e.g. 3 → 2 cells does not occur within AI03 (that is AI04 Reverse Cleavage) (AI03-R - Tiền xử lý Chuỗi thời gian).
- Steps: (1) find the milestones = first time n cells appear; (2) skip redundant / noisy frames (no new information, gap over a limit, paradoxical order); (3) keep the sequence increasing in time (AI03-R - same section).

### Smooth Module (from v2.0)

- Model: Conditional Random Field (CRF), library sklearn-crfsuite; learns from the doctors' labelling experience which points to smooth; input = frame elements (cell count, frame time); output = same elements with only the cell count changed (AI03-R - F-DC v2.0 - Smooth Module).
- Training: split data and labels into train / val → train CRF → infer new data. CRF learns feature weights (emission and transition) as a log-linear function; inference = global optimum over the sequence with Viterbi (AI03-R - same section).
- Training data: raw data from the label tool labelled by ASTEC experts, then "enriched data" (adds previous value and difference per time step) (AI03-S - slide 19).
- CRF learns that spikes are rare, e.g. pattern 5 → 4 → 5 with a low probability of the 4-cell frame is treated as noise (AI03-S - slide 22; numeric example there).
- Example: a Normal embryo whose AI05 output goes …1 → 3 → 2… would be concluded DC1 (DC2 in AI03-S slide 23); after Smooth it becomes …1 → 2… and is concluded Normal (AI03-R - Real Case; AI03-S - slide 23). Figures: see original, slides 16, 23.
- AI05 weak cases: fragmentation, overlapping embryos, division not completed (AI03-S - slide 17).

### Data (embryo counts)

| Set | Normal | DC1 | DC2 | Total | Note | Ref |
|---|---|---|---|---|---|---|
| Phase 1 (2024/06 → 2025/03) before processing | 61 | 61 | 15 | 141 (+3 DC3) | FJS labelled, customer confirmed | AI03-R - Dữ liệu |
| Phase 1 after processing | 22 | 14 | 10 | 36 | ASTEC confirmed | AI03-R - Dữ liệu |
| Phase 2 (2025/04 → 2025/11) before | 191 | 148 | 74 | 413 | labelled by doctors | AI03-R - Dữ liệu |
| Phase 2 after (DC-LG-1, logic test) | 169 | 134 | 64 | 367 | 46 TL removed: Normal 8 faulty + 17 to re-confirm; DC1 8 missing + 4 to re-confirm; DC2 4 missing + 5 to re-confirm (no abnormality seen) | AI03-R - Dữ liệu Kiểm thử Logic |
| Full pipeline set DC-FP-1 | 191 | 148 | 74 | 413 | inferred by AI05 | AI03-R - Dữ liệu Kiểm thử Full Pipeline |
| Phase 2 supplement (2025/11/19 → 2026/01/23) | 106 | 79 | 1 | 186 | to improve per-class accuracy | AI03-R - F-DC v3.1 |
| Logic total (v3.1 test) | 275 | 213 | 65 | 553 | 367 + 186 | AI03-R - F-DC v3.1 |
| Phase 3 batch 1 and 2 (2026/01/20 → 2026/02/18), DC-FP | 63 | 40 | 25 | 128 | no per-frame cell-count labels, so logic cannot be tested | AI03-R - F-DC v4.1; AI03-S - slide 24 |
| Full pipeline total | 338 | 253 | 90 | 681 | 553 + 128 | AI03-R - F-DC v4.1 |

### Versions

Per-class accuracy = correct count / class size. "Logic" = labels from ASTEC experts as input; "pipeline" = AI05 output as input.

| Version | Date | Change | Logic test | Full pipeline test | Ref |
|---|---|---|---|---|---|
| ASTEC pipeline / rule (A-DC) | 18/10/2024 | 2 modules: AI Module + Logic Module | 367 TL: Normal 97,63% (165/169), DC1 37,31% (50/134), DC2 23,44% (15/64), overall 52,79% | 413 TL: Normal 68,06% (130/191), DC1 73,65% (109/148), DC2 1,35% (1/74), overall 47,68% | AI03-R - ASTEC Pipeline |
| F-DC v1.0 | not stated | FJS rewrote logic as formulas + timeline preprocessing; pipeline unchanged | Normal 98,82% (167/169), DC1 83,58% (112/134), DC2 70,31% (45/64) | Normal 90,58% (173/191), DC1 87,84% (130/148), DC2 74,32% (55/74) | AI03-R - F-DC v1.0 |
| F-DC v2.0 | not stated | adds Smooth Module (CRF); preprocessing: smaller gap between the two frames, reference frame = nearest earlier frame with a different cell count; DC1 / DC2 decision logic unchanged | Normal 99,41% (168/169), DC1 83,58% (112/134), DC2 78,12% (50/64) | Normal 91,10% (174/191), DC1 91,22% (135/148), DC2 79,73% (59/74) | AI03-R - F-DC v2.0 |
| F-DC v3.1 | reported to ASTEC 18/11/2025; deployed on TL3/4 2026/03/12 | only Logic Module changed: disputed DC1 / DC2 cases are split and judged by time interval; AI05 and Smooth unchanged | 553 TL: v2.0 83,26% (485/553) → v3.1 85,43% (490/553); DC2 72,31% → 78,46% | 553 TL: v2.0 90,27% (512/553) → v3.1 91,05% (515/553); DC2 83,08% → 84,62% | AI03-R - F-DC v3.1; AI03-S - slide 26 |
| F-DC v4.1 | 30/06/2026 – 01/07/2026 | Logic Module changed again (AI05 and Smooth unchanged); no detail given in the text | not tested (no per-frame labels) | 128 TL: v3.1 96,87% (124/128) → v4.1 98,43% (126/128); Normal 96,32% → 100%, DC1 100%, DC2 92% | AI03-R - F-DC v4.1; AI03-S - slide 26, 28 |

- Full pipeline test on 553 TL (AI03-S slide 27): A-DC (ASTEC rule) 49,29% (358/553; Normal 73,09%, DC1 73,24%, DC2 1,53%); F-DC-01 "đang triển khai" 90,27%; F-DC-01 91,05% (same figures as v2.0 / v3.1 above).
- Status before the 2026 changes: about 90% on a small set; FJS wanted wider generality on the customer-labelled data (AI03-S - slide 3).

## Rule logic in the visualisation notebook (early 2025)

The DC / RC visualisation notebook (NB-DC, Google Colab, code only, outputs removed) applies rule logic to the per-frame cell-count results of AI05 and compares the prediction with the ASTEC label per well. `t[n]` = first frame where the count equals n. Accuracies are those written in the notebook (test set of 2024-12-31, 328 wells); no computed result survives.

| Logic | Rule | Normal | DC1 | DC2 | Overall |
|---|---|---|---|---|---|
| ASTEC original | DC1 if t2 is missing and t1 < t3, or t3 − t2 < 5 h. DC2 if t2 < t5 and t3, t4 are missing | 98 % | 73.4 % | 14.3 % | 81.4 % |
| FJS experiment 1 | Frames filtered in a 5 h window; t[n] later than t[n+1] dropped. DC1: t2 missing, or the first time with ≥ 3 cells comes < 1 h after t2 with more than 10 frames of ≥ 3 cells in the next 5 h, or ≤ 5 h after t2. DC2: the same with ≥ 5 cells relative to t2 | 100 % | 100 % | 0 % | 87.2 % |
| FJS experiment 2 | As experiment 1, but DC2 compares the first time with ≥ 5 cells to the first time with ≥ 3 cells instead of t2 | 99.5 % | 100 % | 100 % | 99.7 % |

- The notebook also holds an HMM smoothing trial (mostly sample code of the hmmlearn library). Whether it was adopted is not stated. The later pipeline uses a CRF smoothing module instead.
- Inference (high): experiment 2 is the latest of the three DC logics. The notebook does not say which logic is delivered.
- The test-set names in the notebook (2024-12-31) differ from the data folders it loads (2025-03).

## Conflicts

- ⚠️ Phase 4 label: "F-DC v5.0" 96,87% → 98,43% on 128 new embryos (milestone report) vs F-DC v4.1 for the same result (Phase 4 report, AI03-R) ([AI R&D milestones](../../../shared/knowledge/domain/ai-rd-process-and-milestones.md); [Q-AAI-005](../open-questions.md)). Phase 5 rewrote the F-DC code as v4.0, same rules and results as v3.1 ([Phase 5](../timeline/2026-phase-5.md)).
- ⚠️ Conflict: F-DC v1.0 Normal logic accuracy 98,82% with 167 correct (AI03-R - F-DC v1.0 result table) vs 97,63% with the same 167 correct (AI03-R - v1.0 / v2.0 comparison table). 167/169 computes to 98,82%; 97,63% is the ASTEC-logic value. Not resolved here.
- ⚠️ Conflict: DC2 accuracy of F-DC v4.1 = 92% with 23 correct of 25 (AI03-R - F-DC v4.1) vs 62% for the same 23 correct (AI03-S - slide 26 table). The same slide also shows totals 367 / 485 / 490 that do not match the 128-TL set; its v3.1 / v4.1 overall rows (96,87% / 98,43%) match AI03-R.
- ⚠️ Conflict: size of the 413-TL set: Normal 191 / DC1 148 / DC2 74 (AI03-R - Dữ liệu) vs 194 / 146 / 73 (AI03-S - slide 25).
- ⚠️ Conflict: DC2 wrong cases in v4.1: "about 7" (AI03-R - F-DC v4.1 "Vấn đề hiện tại") vs 25 − 23 = 2 in the table (AI03-R - same section).
- ⚠️ Conflict: Phase 1 numbers: before processing 61 + 61 + 15 + 3 = 140 vs total 141; after processing 22 + 14 + 10 = 46 vs total 36 (AI03-R - Dữ liệu). The overall total row (413, "after processing") equals Phase 2 before processing.
- ⚠️ Conflict: v3.1 full-pipeline Normal 61/63 computes to 96,83% vs 96,32% written (AI03-R - F-DC v4.1 table; AI03-S - slide 26).
- ⚠️ Conflict: v3.1 full-pipeline test set size: 367 (AI03-R - F-DC v3.1 data table) vs 553 (AI03-R - same section, result table).
- Priority rule: none defined for this topic; both values are kept.

## Open points

- AI03-R — formulas of F-DC v1.0 – v3.1 and parameters (time windows, frame counts) are missing from the text extract; read the original docx.
- AI03-R / AI03-S — what changed in the Logic Module from v3.1 to v4.1 is not described; dates of v1.0 / v2.0 not stated.
- AI03-R - II, III; AI03-S - slide 28 — stated difficulty: DC1 vs DC2 decision still ambiguous, partly wrong labels. Plan: improve logic, send QA to ASTEC for confirmation, relabel data to retrain the CRF model. Cause named: Normal → DC embryos pass through unstable multi-state division; DC2 often mistaken for Normal. ASTEC to support QA and provide more DC data.
- Inference (medium): the old design and the engine code treat DC / RC / cell count as coming from `ai03`; this report names AI05 as the cell-count model feeding AI03. The model-name mapping needs confirmation.
- AI03-R - Dữ liệu — DC3 label (3 TL in Phase 1) appears without a definition.

## Phase 5 (report 2026/12/03)

- DC Phase 5: F-DC v4.0 on Part 3 logic 100 %, full pipeline 97.79 %; 29 / 34 Test 1 errors from AI05: the [project timeline](../timeline/README.md).

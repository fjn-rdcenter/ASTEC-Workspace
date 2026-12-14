---
type: reference
owner: AIIC
updated: 2026-12-10
sources: [doc:Present&Target-ASTEC-Overview_20250212]
---
# Delivery targets versus present state per model

Source: PT = `Present&Target-ASTEC-Overview_20250212.xlsx`, model sheets (the file name says 2025-02-12, the content runs to 2026-03). The summary sheet of the same file is in [AI R&D process and milestones](../../shared/knowledge/domain/ai-rd-process-and-milestones.md). Originals: [external documents register](../../shared/registers/external-documents.md).
## Summary

- Each model sheet has the same layout: model result, data held, delivery target [TARGET GIAO HÀNG], task list with status, and (Phase 3) assessment and next tasks (PT - model sheets).
- Delivery targets (Phase 1, 02/2025): AI01 overall 95% and 2PN 99%; AI02 88%; AI03 Normal 95%; AI04 95% on RC1 and 70% on RC2; cell count 80% overall over 1–12 cells (PT - section 3 of each sheet).
- Present state (Phase 3, 03/2026): AI01 v4.0 87,79% Max 0h→24h; AI02 [IS-SEG-DINO] 91,08% balanced; AI03 F-DC v3.1 logic 85,43% / pipeline 91,05%; AI04 F-RC v3.1 logic 95,36% / pipeline 82,02%; the Phase 1 targets of AI01 and AI03 were not reached in these tables (PT - Phase 3 sections).
- Values below equal the batch-1 / 2 model pages unless a Conflicts bullet says otherwise; this page adds only the target-vs-present view and the task status.

## Targets vs present

| Model | Delivery target (02/2025) | Present, Phase 1 (02–03/2025) | Present, Phase 3 (03/2026) | Ref |
|---|---|---|---|---|
| AI01 PN | overall 95%; 2PN 99%; hard samples need doctor help | 2024-10-04 test, 250 TL (67 DNP frames unidentifiable counted wrong): 0 h→24 h overall 78,22%; at 19 h 95,12%; module accuracy stated 95%; after logic: Max 0–24 h 83,88% (250 TL), 15–19 h 87,70%; stated 91% | v3.0 (2025/10/21) Max 0h→24h 85,11%; v4.0 (2026/02/25) 87,79%; (ASTEC) Max 19h→21h 85,11% → 87,65% | PT - AI01(PN) |
| AI02 microPN | accuracy 88%; rare samples | classifier, 1 slice: accuracy 86,43% (Recall 87,68 / 85,20; F1 86,60 / 86,26) | [IS-SEG] (2025/08/06, deployed) accuracy 89,26%; [IS-SEG-DINO] (2026/02/24) 91,08% (Recall 91,20 / 90,95) | PT - AI02(MicroPN) |
| AI03 DC | raise Normal accuracy to 95% | logic on 328 FJS wells: 81,4% (case 0) → 99,7% (case 2, trial); pipeline on 86 ASTEC wells: 33,33% (case 0) → 90,63% (case 2, trial); DNP 40,67% | F-DC v2.0 → v3.1, 553 TL: logic 83,26% → 85,43%; pipeline 90,27% → 91,05% | PT - AI03(DC) |
| AI04 RC | 95% on RC1, 70% on RC2 (RC2 not the customer target) | logic on 305 FJS wells 98,68% (trial, 2025-02-18); on 219 ASTEC wells 82,64% → 90,86% (trial, 2025-02-25); pipeline 201 wells 91,5% (trial, 2025-03-21) | F-RC v2.0 → v3.1, 229 TL: logic 91,67% → 95,36%; pipeline 80,5% → 82,02% | PT - AI04(RC) |
| Cell count (AI03-04-05 shared) | overall 80% over 1–12 cells | 1–5 cells: 88,87% (stated 88%; target sheet says 92,2%); 12-cell runs: 52% (25/02) → 65% (05/03) → 76,29% (10/03) → 82,25% (20/03/2025) | not on this sheet; see [ai05-cell-count](models/ai05-cell-count.md) | PT - AI03-04-05 |

Test-set sizes differ per row (see Details); percentages are the sheet values as written (decimal 0,xx converted to %).

## Details per model

### AI01 PN (sequence model, n frames → n results)

| Item | Value | Ref |
|---|---|---|
| Phase 1 data received | 2024-06-28 ~2.100.000 images / 700 GB / 2387 embryos; 2024-08-07 ~3.337.962 / 2,4 TB / 4110; 2024-09-08 3,8 TB / 12878; total 19375 embryos | PT - AI01(PN) |
| FJS labels (Phase 1) | 850 timelapses + 560 frames (1PN 333 TL + 127 fr; 2PN 338 + 258; 3PN 179 + 150; 4PN 11 + 21; 5PN 0 + 4) | PT - AI01(PN) |
| ASTEC labels (done 4/9/2024) | 250 TL: 1PN 49; 2PN 50; 3PN 48; 4PN 44; 5PN 11; MultiPN 48 | PT - AI01(PN) |
| Phase 3 train / test | train 3693 (0PN 2199 / 1PN 384 / 2PN 699 / MultiPN 411); test 461 (100 / 100 / 100 / 161) | PT - AI01(PN) |
| Phase 3 ASTEC data | batch 1: 0PN 109, 1PN 95, 2PN 1597, MultiPN 347 TL; batch 2: 0PN 1565, 1PN 76, 2PN 1162, MultiPN 277 TL; added to training batch 1: 109 / 51 / 50 / 10 | PT - AI01(PN) |
| Assessment 03/2026 | 1PN and MultiPN labelled by ASTEC not yet added (135 / 442); improve MultiPN and 1PN (1PN first) as the customer asked in a meeting; re-test on the 1597 2PN set; all 0PN / 1PN / MultiPN data of the year already used | PT - AI01(PN) |

| Next task (2026) | Status | Planned | Ref |
|---|---|---|---|
| Add ASTEC-confirmed 1PN / MultiPN data | in progress | 13/03 ~ 18/03 | PT - AI01(PN) |
| Data processing: more training data, wider evaluation set (fragments) | in progress | 13/03 ~ 19/03 | PT - AI01(PN) |
| Investigate wrong outputs | in progress | 13/03 ~ 18/03 | PT - AI01(PN) |
| Research model architectures | in progress | 20/03 ~ 25/03 | PT - AI01(PN) |
| Label 1PN / MultiPN data (P3 batch 1) | done | 13/02 ~ 3/03 | PT - AI01(PN) |
| Process 2PN data (P3 batch 1), extend 2PN test set | no plan | 17/03 ~ 26/03 | PT - AI01(PN) |

- Phase 1 tasks (02/2025, milestone 1 agreed 12/02/2025): send 300 hard PN to the customer (done); change from segmentation point to keypoint to lighten customer labelling (done, 12–13/02/2025); upload unlabelled PN data and model predictions to Label Studio, relabel wrong embryos (open) (PT - AI01(PN)).
- Sheet "AI01 (PN)-Tech" lists "Version 1 (2025/10/21)" per model AI01–AI05 with "+ Linux"; AI01 also shows "MambaVison" (see original; layout unclear) (PT - AI01 (PN)-Tech).

### AI02 microPN

| Item | Value | Ref |
|---|---|---|
| Phase 1 data (classification) | 2021 Micro 50 / Others 4082 / Empty 3706; 2022: 35 / 2379 / 2626; 2023: 71 / 3105 / 3321; total 156 / 9566 / 9653 | PT - AI02(MicroPN) |
| Labels | FJS did not label microPN (no ability); ASTEC labelled 140 / 148 embryos | PT - AI02(MicroPN) |
| Phase 3 data | before processing 399 (Micro 282 / Non 117); after processing (frames) 7288; train 6850 (243 / 6607); test 438 (39 / 399) | PT - AI02(MicroPN) |
| ASTEC Phase 3 supply | 188 microPN TL, Non-MicroPN 0; 2026/01/05 supply not yet used (not confirmed by a doctor) | PT - AI02(MicroPN) |
| Assessment | current model does not include the new customer data; test set must be widened to rare types (micro halo, micro vesicle …); few data: if rare cases go to test there is no training data | PT - AI02(MicroPN) |
| Proposed ways | (1) rare cases only in test (general check); if poor → larger medical-oriented backbone, augmentation; if good → visualise learned features; (2) few-shot learning (segmentation); (3) research on small data | PT - AI02(MicroPN) |

- Phase 1 tasks (12/02/2025): ask the customer for more data (done); rare samples: generate data (done), train only on common samples (done, milestone 1 12/02/2025), KFold voting model (in progress, to 18/02), tests on microPN duration / distance from PN / time of appearance (not done) (PT - AI02(MicroPN)).
- Phase 3 next tasks (2026): widen test set and few-shot cases (19/03 ~ 23/03, in progress); re-test old model on new test set (24/03 ~ 27/03); VRAM optimisation (19/03 ~ 26/03); feature analysis of rare micro classes (30/03 ~ 03/04); block upgrade, retrain, tuning (27/03 ~ 03/04, done) (PT - AI02(MicroPN)).

### AI03 DC and AI04 RC (logic module + full pipeline)

| Item | AI03 DC | AI04 RC | Ref |
|---|---|---|---|
| Phase 1 data received | 2024-10-23 4.773.184 images / 1,8 TB / 779 embryos; 2024-12-12 3.697.086 / 1,4 TB / 545; total 1535 | 2024-01-06 1,1 TB / 211 embryos | PT - AI03(DC), AI04(RC) |
| Class counts Phase 1 | Part 1: Normal 393 / DC1 279 / DC2 100 / DC3 6; Part 2: 276 / 210 / 55 / 3; total 669 / 489 / 155 / 9 (DC3 not done: out of ASTEC scope) | 2023: RC1 103 / RC2 84; 2024: 3 / 21; total 106 / 105 | PT - AI03(DC), AI04(RC) |
| Labels (13/02/2025 for RC) | ASTEC 141 (61 / 61 / 15 / 4); FJS 347 (209 / 85 / 53 / 0) | ASTEC RC1 68, RC2 77 (after empty files); FJS RC1 67, RC2 85 | PT - AI03(DC), AI04(RC) |
| Test sets Phase 1 | FJS 347 − 19 skipped = 328 wells; ASTEC 86 wells | FJS 319; ASTEC 219 wells (211 − 4 no image − 55 not labelled − 33 special + 100 Normal) | PT - AI03(DC), AI04(RC) |
| Phase 3 test set | 553 TL (Normal 275 / DC1 213 / DC2 65) | 229 TL (Normal 100 / RC1 59 / RC2 70) | PT - AI03(DC), AI04(RC) |
| Phase 3 ASTEC supply | 2026/01/20: 318 TL (202 / 68 / 48); 2026/02/18: 547 TL (339 / 107 / 100); none yet processed for training | same figures (shared DC / RC supply) | PT - AI03(DC), AI04(RC) |

- RC rule noted in the sheet: under 5 cells = RC1, above 5 cells = RC2 (PT - AI04(RC)); 29 wells show no decrease although the customer Excel labels RC, 4 wells are hard failed divisions (PT - AI04(RC)).
- Both sheets assess the same way in 03/2026: enlarge the test set; re-tune the Smooth module with the doctor's extra data; separate cells from fragments and ask the customer to label them (PT - AI03(DC), AI04(RC) - assessment).
- Next tasks (2026), shared list: analyse 1225 DC embryos and pick special ones to label (13/03 ~ 18/03; AI04 sheet shows 26/03 ~ 02/04); label cells vs fragments (13/03 ~ 18/03); investigate errors (19/03 ~ 25/03); upload and send to doctor for confirmation; adjust logic rules and pipeline flow (26/03 ~ 02/04) (PT - AI03(DC), AI04(RC)).
- Phase 1 RC tasks 02/2025: customer logic coded and written up, FJS logic proposed and tested on customer data (done); customer labelled only cells 5–12, so FJS labelled cells 1–5 for the customer wells (done, agreed 17/02/2025); overall RC pipeline test open (cells in the RC file range 1–6, so the 1–5 cell model can be used) (PT - AI04(RC)).

### Cell count (shared AI03 / AI04 / AI05)

| Item | Value | Ref |
|---|---|---|
| Speed / metrics 1–5 cells | 0,0156 s / frame; accuracy 88,8679%; F1 98,40 / 95,41 / 88,14 / 89,28 / 91,87 (cells 1…5) | PT - AI03-04-05 |
| Labels | FJS 347 wells (1–5 cells); ASTEC 141 wells (labelled wrongly at that time, test only); ASTEC labelled total 905 wells (cells 3…12), FJS 2412, ASTEC approved 1527 | PT - AI03-04-05 |
| Segmentation images for training | 1601 (cells 1…12: 135 / 276 / 225 / 232 / 235 / 128 / 126 / 116 / 76 / 27 / 14 / 11), added in 5 batches 2025/02/24 → 03/10 | PT - AI03-04-05 |
| Train / test (10/03/2025) | train 1113 images (986 wells); test 12441 images (429 wells); well-level split ~8:2; test taken from ASTEC approved + confirmed wells | PT - AI03-04-05 |
| Progress reports | 18/02: cells 5–8 about 55%, 9–12 not recognised; multi-slice attention 1–5 ~80%, 6–9 40–50%, 10–12 0%; 25/02 DINOv2-large + Mask2Former 52%; 05/03 65%; 10/03 76,29% (cells 9–12 merged as "9+"); 20/03 82,25% | PT - AI03-04-05 |
| Reason given | cells above 5 are harder, with less data and different image features; the model cannot reuse features learned on cells ≤ 5 | PT - AI03-04-05 |

- Tasks 02/2025: train the model on 12 cells; modify the pixel_decoder of Mask2Former; try new training-data generation for 12 cells (in progress) (PT - AI03-04-05).

## Conflicts

- ⚠️ AI01 Phase 1 accuracy: module stated 95% (at 19 h: 95,12%) vs "91%" stated after logic, while the logic rows give 83,88% (Max 0–24 h) to 87,70% (15–19 h) on 250 TL and about 90% on 183 TL (15–19 h: 90,19%) within the same sheet (PT - AI01(PN)); the delivery target 95% overall / 99% on 2PN is not reached by the logic rows.
- ⚠️ Cell count 1–5: accuracy table 88,87% (stated "88%") vs target sheet "92,2% overall for 1–5 cells" (PT - AI03-04-05).
- ⚠️ AI04 Phase 3 pipeline table is headed "Normal / DC1 / DC2" although it is the RC sheet (PT - AI04(RC)); read as Normal / RC1 / RC2. Next-task table on the RC sheet repeats DC wording ("1225 DC embryos") (PT - AI04(RC)).
- ⚠️ Dates: the file name says 20250212 but Phase 3 sections carry dates to 2026/03 (v3.0 2025/10/21, v4.0 2026/02/25, IS-SEG-DINO 2026/02/24), whereas [ai02-micropn](models/ai02-micropn.md) writes 2025/02/13 for [IS-SEG-DINO] (see [timeline](timeline/README.md) OP on this) (PT - AI02(MicroPN)).
- ⚠️ AI01 v4.0: 87,79% here equals [ai01-pn](models/ai01-pn.md) (P3 value); that page also lists 88,32% (P4); not repeated here.

## Open points
- Sheet "AI05" is empty; AI05 targets exist only in the shared "AI03-04-05" sheet (PT).
- Which date the whole workbook is valid for (file name 20250212; Phase 1 blocks 02–03/2025; Phase 3 blocks 03/2026).
- "Trường hợp 1 / 2 (thử nghiệm)" rows of AI03 / AI04 Phase 1 are trial logic variants; the exact rule differences are not described in the text (see original).
- Meaning of "MambaVison" and "+ Linux" in sheet "AI01 (PN)-Tech" (PT).
- Whether the Phase 1 targets (AI01 95% / 99%, AI03 Normal 95%, AI04 95% RC1) were formally changed later; no later target table in these sources.

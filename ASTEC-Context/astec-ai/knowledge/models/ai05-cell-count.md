---
type: reference
owner: AIIC
updated: 2026-12-17
sources: [doc:AI05-technical-report-20260630]
---
# AI05: cell count (割卵数の特定)

Sources: AI05-R (technical report AI05, 2026-06-30 batch). The originals are listed in the [external documents register](../../../shared/registers/external-documents.md); figures and formulas are only in the originals ("see original"). The models are described, never their weights or internal values. Later results per phase: the [project timeline](../timeline/README.md).
## Summary

- AI05 gets one embryo frame during cleavage and outputs the position of each cell (blastomere) and the number of cells (AI05-R - Phát biểu bài toán). Old customer design: AI05 = 割卵数の特定, each frame judged independently; see [TIMEAXIS](../external-docs/timeaxis.md).
- Approach is Instance Segmentation: Mask2Former on a DINOv2 backbone; from phase 3 a ViT-Adapter is added, and from phase 4 each decoder block attends to all 3 slices (AI05-R - Phase 1~2, 3, 4).
- Overall accuracy: 82,25% (phase 1~2) → 85,72% (phase 3) (AI05-R - Kết quả tables). No accuracy table is given for phase 4; the report only says the model predicts better and more stably and can be integrated into the DC / RC logic (AI05-R - Phase 4, Vấn đề).
- Training frames grew 1555 → 2444 → 3599 (AI05-R - Bảng 1, 3, 4).
- The phase 3 model is "very sensitive" and not suitable for the DC / RC logic; phase 4 is stable enough to use there (AI05-R - Phase 3 / Phase 4, Vấn đề).

## Details

### Task definition (AI05-R - Phát biểu bài toán)

| Item | Value | Ref |
|---|---|---|
| Input | One frame of the embryo during division; 1 frame = 11 slices (11 images at different focal lengths) | AI05-R - Đầu vào |
| Image size | 400x400 | AI05-R - Đầu vào |
| Input characteristic | Image of cells, already detected by the cell-detection module | AI05-R - Đầu vào |
| Output | Position of each cell (cell ~ blastomere); number of cells in the image sequence | AI05-R - Đầu ra |
| Clinical context | Cleavage-stage morphology: division rate, symmetry / blastomere quality, fragmentation, abnormal cleavage (direct cleavage, reverse cleavage, ...) | AI05-R - Bối cảnh |

Challenges named: overlapping cells; cell and fragment look alike; at abnormal cell counts (3, 5, 7) cell shapes are varied and hard to recognise (AI05-R - Thách thức).

### Versions

The report names its sections "Phase 1 ~ 2", "Phase 3", "Phase 4"; no model version numbers or dates are written in it (AI05-R - section headings).

| Version (report phase) | Change | Training frames | Overall accuracy | Ref |
|---|---|---|---|---|
| Phase 1 ~ 2 | Mask2Former + pretrained DINOv2; slices 2, 5, 8 each go through DINOv2, the 3 feature maps act as "multi scale features"; 12 queries; mask / class labels padded with 0 | 1555 | 82,25% (test set 10195 frames) | AI05-R - Phase 1 ~ 2 |
| Phase 3 | ViT-Adapter attached to DINOv2 (only the ViT-Adapter is tuned, DINOv2 frozen); 12 queries; labels kept, no padding; mask label binary → Gaussian mask; 3 feature maps per slice = 9 maps, all go into the transformer decoder; decoder blocks repeated to limit memory / compute | 2444 | 85,72% | AI05-R - Phase 3 |
| Phase 4 | Same skeleton as phase 3; each transformer decoder block cross-attends the features of all 3 slices in turn; result combined with pixel embeddings (lowest-level slice feature, closest to pixels) to predict one mask per slice; the 3 masks are merged into one mask used as "hint" for later decoder blocks; noisy training samples filtered (see Training data) | 3599 | not given in the report | AI05-R - Phase 4 |

Reasons stated: the Gaussian mask raises the learning signal and the separability for the Hungarian algorithm (maps predicted queries to labels) because cells overlap heavily (AI05-R - Phase 3); letting every decoder block see all 3 slices makes the model stable and better, found by experiment (AI05-R - Phase 4). For the architecture figures see original, Hình 1 (phase 1 ~ 2) and Hình 2 (phase 3).

Query decision logic (phase 1 ~ 2): a query is a cell when its mask logits have pixels switched on (> 0.5) (AI05-R - Phase 1 ~ 2). Whether this is unchanged in later phases is not stated.

### Accuracy by cell count

| Cells | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9+ | Overall | Ref |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Phase 1 ~ 2 | 98,77% | 97,24% | 86,83% | 92,23% | 67,00% | 69,98% | 68,18% | 84,01% | 79,08% | 82,25% | AI05-R - Phase 1 ~ 2, Kết quả |
| Phase 3 | 98,56% | 98,71% | 90,12% | 98,72% | 80,32% | 80,17% | 73,50% | 80,82% | 74,52% | 85,72% | AI05-R - Phase 3, Kết quả |

Remaining problem (all phases): accuracy at "abnormal" counts 3, 5 and for frames with more than 5 cells stays far below counts 1, 2, 4 (phase 1 ~ 2: low; phases 3, 4: improved but still far) (AI05-R - Vấn đề of phase 1 ~ 2, 3, 4).

### Training data (frames per cell count)

| Set | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | Total | Ref |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Phase 1 ~ 2 train | 60 | 258 | 197 | 203 | 209 | 124 | 156 | 144 | 99 | 51 | 28 | 25 | 1 | 1555 | AI05-R - Bảng 1 |
| Phase 1 ~ 2 test | 1629 | 1640 | 446 | 1977 | 570 | 1051 | 728 | 1249 | 441 | 151 | 249 | 64 | 0 | 10195 | AI05-R - Bảng 2 |
| Phase 3 train | 71 | 268 | 356 | 406 | 466 | 190 | 214 | 196 | 128 | 76 | 39 | 32 | 2 | 2444 | AI05-R - Bảng 3 |
| Phase 4 train | 418 | 540 | 359 | 428 | 473 | 319 | 277 | 265 | 226 | 140 | 85 | 62 | 7 | 3599 | AI05-R - Bảng 4 |

- Phase 4 data strategy: noisy images were seen in training (labelling errors, embryo in an unstable stage). The trained model was run on the training samples, low-confidence samples were re-checked and noisy ones removed; repeated iteratively; the table above is the data used after this (AI05-R - Phase 4, Dữ liệu).
- The test set for phases 3 and 4 is not described in the report (AI05-R - Phase 3, Phase 4).

### Use in the DC / RC logic

- Phase 3: "very sensitive" because of the model nature and training technique, not suitable for DC, RC logic (AI05-R - Phase 3, Vấn đề).
- Phase 4: predicts better and more stably; can be integrated into DC, RC logic (AI05-R - Phase 4, Vấn đề).

## Conflicts

- Within AI05-R: none (one source). Differences with existing KB are listed under Open points.
- ⚠️ Phase 4 label: "FJS-AI05 v5.0" 87,60% → 88,20% (milestone report) vs v6.0 → v7.0 (Phase 4 report) ([AI R&D milestones](../../../shared/knowledge/domain/ai-rd-process-and-milestones.md); [Q-AAI-005](../open-questions.md)).

## Open points

- AI05-R. Old customer design says AI05 judges each frame independently over the whole period; AI05-R describes per-frame input (3 of 11 slices) but gives no time window. The 20 / 88 h window comes from code (TIMEAXIS), not from AI05-R.
- AI05-R. TIMEAXIS says cell count results come from `ai03` in the engine code; AI05-R does not state which phase / model version is deployed. Inference (medium): this report alone cannot identify the deployed model; check with code.
- AI05-R. No accuracy table for phase 4, no test set for phases 3 and 4, no model version numbers or dates per phase. Other reports of the batch (e.g. the Phase 4 periodic report) may hold them.
- AI05-R. Captions use "giai đoạn 1 / giai đoạn 2" while headings use "Phase 1 ~ 2 / Phase 3". Inference (high): "giai đoạn 1" = architecture of phase 1 ~ 2, "giai đoạn 2" = architecture of phase 3 (Hình 2).

## Phase 5 (report 2026/12/03)

- AI05 v7.0 (30/06/2026) overall 88.20 % (v6.0 87.60 %); Phase 5 plan and label status (from the 16:44 edition; the AI05 slides are not in the 18:08 edition,: the [project timeline](../timeline/README.md).
- Bovine embryos: fine-tune round 1 on public bovine data, count accuracy 47.06 → 90.44 % (1–4 cells): the [bovine evaluation](../bovine-evaluation.md).

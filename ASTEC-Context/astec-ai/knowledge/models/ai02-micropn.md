---
type: reference
owner: AIIC
updated: 2026-12-10
sources: [doc:AI02-technical-report-20260630]
---
# AI02: MicroPN detection

Sources: AI02-R (technical report AI02, 2026-06-30 batch). The originals are listed in the [external documents register](../../../shared/registers/external-documents.md); figures and formulas are only in the originals ("see original"). The models are described, never their weights or internal values. Later results per phase: the [project timeline](../timeline/README.md).
## Summary

- AI02 detects Micro Pronucleus (MicroPN) on embryo time-lapse; goal = segment MicroPN per frame, then derive one label per timelapse (well-level prediction), and evaluate on real data (AI02-R - §Mục tiêu).
- Problem definition: a timelapse T has N frames, each frame has 11 slice images; predict a segmentation mask per frame and infer a label for the whole timelapse (AI02-R - §Mục tiêu).
- Two pipelines: (1) Frame-level Segmentation pipeline; (2) Timelapse-level Decision pipeline (AI02-R - §Tổng quan pipeline).
- Model: binary semantic segmentation on a DINOv2 Large with Registers backbone (self-supervised), 11 slices stacked on the channel axis; this version uses multi-layer feature extraction + L-Decoder (Lightweight Decoder) (AI02-R - §Segmentation model).
- Result on the test set (388 embryos, all phase 3): [IS-SEG-MultiState] (2026/06/30) Accuracy 87,65%, against 80,36% for the previous model [IS-SEG-DINO] (2025/02/13) (AI02-R - §Kết quả).
- Engine side: the models are run by the engine code, see [engine settings](../../../image-intelligence/knowledge/engine-settings.md); old customer time axis: [TIMEAXIS](../external-docs/timeaxis.md).

## Details

### Pipeline

| Stage | Content | Ref |
|---|---|---|
| Input | One frame = 11 slices | AI02-R - §Frame-level pipeline |
| Cropped Embryo Module | Normalises and crops the embryo region; returns shape (11,400,400,1); details in the separate "Cropped Embryo" technical document | AI02-R - §Cropped Embryo Module |
| MicroPN Segmentation Module | Preprocessing → Segmentation model → Postprocessing | AI02-R - §Frame-level pipeline |
| Output (frame) | Segmentation mask + frame label | AI02-R - §Frame-level pipeline |
| Decision Logic (timelapse) | Temporal condition on frame labels → timelapse label | AI02-R - §Timelapse-level pipeline |

### Preprocessing

1. Input from Cropped Embryo Module converted to (400, 400, 11) (11 slices stacked by channel) (AI02-R - §Preprocessing).
2. Crop with padding=32 per channel → (11, 336, 336) (AI02-R - §Preprocessing).
3. z-score normalisation, independent per channel (AI02-R - §Preprocessing).
4. Resize to (11, 512, 512) as the standard backbone input (AI02-R - §Preprocessing).

### Model architecture

| Item | Value | Ref |
|---|---|---|
| Backbone | DINOv2 Large with Registers, hidden size 1024; DINOv2 Large with Registers (public pretrained weights), FlashAttention-2 | AI02-R - §Segmentation model |
| Tokens | 1374 = 1 CLS + 4 register + 1369 patch tokens; patch grid 37x37, patch size 14x14 px | AI02-R - §Segmentation model |
| Slice → backbone | each slice replicated to 3 channels to fit the backbone | AI02-R - §Kiến trúc & data flow |
| Multi-layer features | extracted at the same time from 4 layers: 4, 11, 17, 23 | AI02-R - §Segmentation model |
| Token filtering | first 5 tokens (CLS + 4 register) dropped at every layer; only patch tokens kept | AI02-R - §Segmentation model |
| Projection | separate Conv2d 1x1 per layer, 1024 → 256 channels, reshaped to a 37x37 spatial map | AI02-R - §Segmentation model |
| Fusion (L-Decoder) | Reform (4 x 256 channels) → concatenate along channel axis → 1024 channels | AI02-R - §Segmentation model |
| Segment head | a 1x1 convolution → 1 logit channel | AI02-R - §Segmentation model |
| Slice pooling | LogMeanExp (LME) over the 11 slices; "soft" pooling, numerically stable, focuses on strong signals | AI02-R - §Segmentation model |
| Upsample | bilinear interpolation back to the original resolution; output = logit tensor (formula: see original) | AI02-R - §Segmentation model |
| Intended benefit (report's statement) | uses local detail (shallow layers) and semantics (deep layers); better for blurred / noisy boundaries | AI02-R - §Segmentation model |

- Difference from the previous design: the old version pooled features of each slice independently; the new one uses multi-layer extraction + L-Decoder (AI02-R - §Segmentation model, §Cập nhật).

### Postprocessing and training

- Sigmoid → probability map; threshold 0,5 per pixel → boolean mask; any foreground → frame class True, else False (AI02-R - §Postprocessing).
- Loss = Dice Loss + Binary Cross-Entropy (BCEWithLogitsLoss); positive weight 1.2 (1.0 in the previous version) for the foreground / background imbalance (AI02-R - §Huấn luyện).

### Timelapse decision logic

- Run segmentation on all frames of the well; if between 12 h and 19 h at least 12 frames are classified as MicroPN, the timelapse is True (has MicroPN), otherwise False (AI02-R - §Pipeline logic quyết định).
- Note in the report: from ASTEC labels, FJN observed that MicroPN duration varies (short and long); 12–19 h is the period when MicroPN usually forms and disappears; with frame-level conclusions, the number of MicroPN frames only has to exceed 12 (AI02-R - §Pipeline logic quyết định, Note).

### Data

| Group | Embryos | MicroPN | Non-MicroPN | Received | Ref |
|---|---|---|---|---|---|
| Phase 1 (2024/06 → 2025/03), before processing | 147 | 109 | 38 | 2024/06/28-2024/08/09 | AI02-R - §Dữ liệu |
| Phase 2 (2025/04 → 2025/11), before processing | 252 | 173 | 79 | 2025/03/06 | AI02-R - §Dữ liệu |
| Phase 3 - batch 2 (2026/01/05), before processing | 189 | 189 | 0 | 2026/01/05 | AI02-R - §Dữ liệu |
| Phase 3 - labelled by FUJINET | 188 (1 sample missing) | 188 | 0 | – | AI02-R - §Dữ liệu |
| Phase 3 - "data used" row | 0 | 0 | 0 | – | AI02-R - §Dữ liệu |
| Total before processing | 399 | 282 | 117 | – | AI02-R - §Dữ liệu |
| Total after processing | 7288 | 282 | 7006 = 117 + 6889 | – | AI02-R - §Dữ liệu |
| Training | 7288 | 282 | 6889 | – | AI02-R - §Dữ liệu |
| Test | 388 | 188 | 200 | – | AI02-R - §Dữ liệu |

- Training data = train + validation: positives in train come only from phase 2, positives in validation only from phase 1 (AI02-R - §Dữ liệu).
- Test set uses entirely phase 3 data, because phase 3 labels are not yet confirmed and a new test set gives more general results (AI02-R - §Dữ liệu).

## Versions

| Version | Date | Change | Metrics (Accuracy / Recall MicroPN / F1 MicroPN) | Ref |
|---|---|---|---|---|
| previous version "2.1", model [IS-SEG-DINO] | 2025/02/13 | DINOv2 encoder; features pooled per slice independently; positive weight 1.0 | 80,36% / 67,72% / 77,34% (Non-MicroPN: recall 93,00%, F1 83,22%) | AI02-R - §Cập nhật, §Huấn luyện, §Kết quả |
| this version, model [IS-SEG-MultiState] | 2026/06/30 | added phase 3 data (samples of the "day" set used as test); train / validation adjusted, validation enlarged with all phase 1 positives; same DINOv2 backbone, new adapter: multi-layer features (4/11/17/23) + decoder; positive weight 1.2 | 87,65% / 87,30% / 87,3% (Non-MicroPN: recall 88,00%, F1 88%) | AI02-R - §Cập nhật, §Kết quả |

- The report names the previous version "2.1"; the version number of the new edition is not stated (AI02-R - §Cập nhật).
- The report does not say whether both rows were measured on the same test set (see Open points).

## Conflicts

- Compared with old customer design ([TIMEAXIS](../external-docs/timeaxis.md), AI02 row): design says embryo stage 0–20 h, concentrated 11–19 h, judged microPN only if present continuously for a certain time; AI02-R says decision window 12–19 h with at least 12 positive frames ("ít nhất 12 frame", not stated as continuous). Different window start (11 h vs 12 h) and rule wording; neither is picked here (AI02-R - §Pipeline logic quyết định).
- Compared with engine code ([engine settings](../../../image-intelligence/knowledge/engine-settings.md); see also [TIMEAXIS](../external-docs/timeaxis.md) § old design vs code): the C++ side has the window 0 / 20 h; the 12–19 h and ≥ 12-frame logic is not a C++ parameter; if implemented it is inside the Python models, which are not delivered (as recorded in [TIMEAXIS](../external-docs/timeaxis.md)).
- Inside AI02-R: rows "Total after processing" (non-MicroPN 7006 = 117 + 6889) and "Training" (6889) both appear with total 7288; 282 + 6889 = 7171, not 7288. Values kept as written (AI02-R - §Dữ liệu).

## Open points

- AI02-R - §Dữ liệu — the phase 3 "data used" row is 0 / 0 / 0 while the test set is 188 + 200; the 200 negative test samples are not attributed to a phase (phase 3 has 0 non-MicroPN in the table). Need ASTEC / FJS AI team confirmation.
- AI02-R - §Kết quả — Inference (medium): the old-model row was probably measured on the same phase 3 test set, but the report does not say so; do not treat the two accuracies as a like-for-like benchmark until confirmed.
- AI02-R - §Dữ liệu — phase 2 period "2025/04 → 2025/11" but received date "2025/03/06"; phase 3 labels "not yet confirmed" as of the report.
- AI02-R - §Kết quả — the table gives only Recall, F1 and Accuracy; no precision, no confusion matrix; no target value is stated in this edition.
- AI02-R — Inference (medium): the threshold is counted in frames and the frame interval is not stated here, so its time equivalent is unknown from this document.
- AI02-R - §Tài liệu liên quan — the "Cropped Embryo" technical document and the "AI02 data statistics" document are referenced but not part of this source; check whether another ingest batch covers them.

## Phase 5 (report 2026/12/03)

- MicroPN Phase 5: decision-logic newrule (size, PN overlap, tracking, ≥ 4 frames), accuracy 88.66 %, recall Non-MicroPN 93.00 %; not yet in the runtime; astecbio differs (18:08 edition,: the [project timeline](../timeline/README.md).

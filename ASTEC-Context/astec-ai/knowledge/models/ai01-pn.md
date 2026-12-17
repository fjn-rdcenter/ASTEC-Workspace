---
type: reference
owner: AIIC
updated: 2026-12-10
sources: [doc:AI01-technical-report-20260630, doc:AI01-presentation-20260707]
---
# AI01: PN detection

Sources: AI01-R (technical report AI01, 2026-06-30, parts P1–P4) · AI01-S (AI01 presentation, 2026-07-07). The originals are listed in the [external documents register](../../../shared/registers/external-documents.md); figures and formulas are only in the originals ("see original"). The models are described, never their weights or internal values. Later results per phase: the [project timeline](../timeline/README.md).
## Summary

- Task: determine the PN type of an IVF embryo timelapse (0 PN / 1 PN / 2 PN / Multi PN) by instance segmentation of every frame, then a decision logic over the whole timelapse (well) (AI01-R - P1; AI01-S - slide 2).
- Pipeline: Embryo Detection (crop) → PN Segmentation Module (preprocess, segmentation, postprocess) → Decision Logic Module (AI01-R - P1; AI01-S - slide 2).
- Model: Mask2Former variant, 11-channel input, backbone SwinV2-tiny (v1–v3), 2× Mamba2 in the transformer decoder; v4.0 replaced the backbone with a hybrid CNN + Mamba + attention backbone (AI01-R - P1; P3; AI01-S - slides 3, 5).
- Latest version in the sources: FJS-AI01 v5.0 (2026/06/30), Overall 89,13% (logic Max, 0h→24h); architecture unchanged from v4.0, only training procedure and data changed (AI01-R - P4; AI01-S - slide 13).
- v3.0 (P3 table) and v4.0 (P4 table) are both labelled "being deployed on TL3/4" at the time of their tables (AI01-R - P3; P4).

## Pipeline

| Stage | Behaviour | Ref |
|---|---|---|
| Embryo Detection | Locates the embryo; output shape (11, 400, 400, 1). Details are in a separate "Cropped Embryo" technical document (not in these sources) | AI01-R - P1 |
| Input | 1 frame = 11 slices, 400×400 | AI01-R - P1 |
| Preprocessing | Slices stacked as channels (400, 400, 11); z-score normalisation per channel; resize to 256×256 (11 channels) | AI01-R - P1 |
| Segmentation model | Instance segmentation, Mask2Former base, input channels = 11, + 2 Mamba2 modules between transformer-decoder blocks (instead of token-vs-token self-attention, tokens are processed sequentially with a dynamic state) | AI01-R - P1 |
| Tensor shapes | Input (B, 11, 256, 256); class logits (B, num queries, num class), mask logits (B, num queries, H, W); num queries = 7, num class = 2, H = W = 256 | AI01-R - P1 |
| Postprocess (v1) | If PN count > 3 → set to 3 PN (multi PN) | AI01-R - P1 |
| Sequence input (v2+) | Frames enter the segmentation model as a sequence at the same time (not one by one) to use time-series information; the model keeps state over time and updates only changed (motion) mask areas | AI01-R - P2; AI01-S - slide 8 |
| Postprocess (v2+) | Mask processing: drop objects with probability < 0.5, give mask positions, decide PN count per frame. New Smooth module: Gaussian HMM removes small fluctuations in the final result (example: see original, figure 6) | AI01-R - P2; AI01-S - slide 4 |
| Time-weighted loss | Time weight per frame used when recomputing the loss (label loss and mask loss; formulas: see original, slides 10-12) | AI01-R - P2; AI01-S - slides 4, 10-12 |
| Decision logic | Frame results of the whole timelapse → which PN type exists (1 PN / 2 PN / multi PN) by Max or Mode over a time window (table below) | AI01-R - P1 |

Decision logic windows (same 6 rules in all result tables) (AI01-R - P1):

| Logic | Window | Meaning |
|---|---|---|
| Max | 0h→24h | largest PN count in 0–24 h |
| Max | 15h→19h | largest PN count in 15–19 h |
| Mode | 15h→19h | most frequent PN count in 15–19 h |
| Mode | 19h→24h | most frequent PN count in 19–24 h |
| (ASTEC) Mode | 7h→19h | most frequent PN count in 7–19 h |
| (ASTEC) Max | 19h→21h | largest PN count in 19–21 h |

## Backbone change (v4.0)

- Old backbone SwinV2: all stages use self-attention, window attention cost O(N·W²); the source quotes SwinV2-B (256×256) ~15.1 GFLOPs, throughput 535 img/s (AI01-R - P3; AI01-S - slides 5, 7).
- New backbone: CNN (stage 1–2), Mamba-based mixer (stage 3–4, linear O(N)), self-attention only in the last layers (second half of stage 3 and 4) to recover global context (AI01-R - P3; AI01-S - slides 5-6).
- Selective scan implemented with Triton (fused GPU kernel) for inference speed (AI01-S - slides 6, 9).
- VRAM at inference with 32 frames: 4,6 GB → 2,4 GB (AI01-S states about −48%); accuracy not reduced when inferring with 96 frames (AI01-R - P3; AI01-S - slide 5).

## Training (v5.0)

- Two-phase training: phase 1 mask scale 1.2 (cover the PN on all 11 slices), learning rate 1e-4; phase 2 mask scale 1.0 (exact PN size on the clearest slice), learning rate 2e-5 (fine-tune) (AI01-R - P4; AI01-S - slide 4).
- Model architecture: no change from v4.0 (AI01-R - P4).

## Versions

Overall accuracy at logic Max, 0h→24h. Test sets differ per row (see Data); rows with different test sets are not comparable.

| Version | Date | Change | Metrics (Overall) | Ref |
|---|---|---|---|---|
| VERSION 1 | 2025/03/12 (logic table) / 2025/05/14 (frame table) | Per-frame Mask2Former + SwinV2-tiny + 2× Mamba2, 11 channels | 250 tl: 83,88%; 183 tl: 86,68% | AI01-R - P1 |
| VERSION 2 = [FINE]-AI_1.0 | 2025/08/14 | Sequence input + Smooth (Gaussian HMM) + time-weighted loss | 250 tl: 91,54%; 183 tl: 91,40% | AI01-R - P2 |
| VERSION 3 = [FINE]-AI_2.0 | 2025/10/21 | Same architecture as v2, only the training environment differs | 250 tl: 91,78%; 183 tl: 92,75% | AI01-R - P2 |
| FJS-AI01 v3.0 | 2025/10/21 | Evaluated on the new 461-embryo test set (incl. 0 PN); deployed on TL3/4 | 85,11% | AI01-R - P3; AI01-S - slide 13 (85.1%) |
| FJS-AI01 v4.0 | 2026/02/25 (P3) / 2026/02/13 (P4) | Hybrid CNN–Mamba–attention backbone; more 0 PN data + new training technique | 87,79% (P3) / 88,32% (P4) | AI01-R - P3; P4; AI01-S - slide 13 (88.3%) |
| FJS-AI01 v5.0 | 2026/06/30 | Two-phase training (mask scale 1.2→1.0, lr 1e-4→2e-5); MultiPN 72,63% → 76,88% | 89,13% | AI01-R - P4; AI01-S - slides 13-14 |

Naming: "VERSION n / [FINE]-AI_n.0" and "FJS-AI01 vn.0" are used in different parts of AI01-R; the equality VERSION 3 = [FINE]-AI_2.0 follows the same date 2025/10/21 in P2 only; the link to "FJS-AI01 v3.0" is not stated (see Open points).

## Data

Counts are embryos ("phôi") unless noted; embryo / well IDs are not in the extract.

| Set | Total | 0PN | 1PN | 2PN | MultiPN | Ref |
|---|---|---|---|---|---|---|
| P1 train, Phase 1 (after processing) | 1268 | – | 368 | 566 | 334 | AI01-R - P1 |
| P1 train, Phase 2 (before / after) | 310 / 226 | – | 44 / 16 | 161 / 133 | 105 / 77 | AI01-R - P1 |
| P1 train total (after processing) | 1494 | – | 384 | 699 | 411 | AI01-R - P1 |
| P1 train frames (Phase 1 34804 + Phase 2 6773) | 41577 | – | 14707 | 19588 | 7282 | AI01-R - P1 |
| P1 frames by pattern (multi: 3PN 6896, 4PN 344, 5PN 24, >5PN 18) | 41557 | – | 14707 | 19588 | 7282 | AI01-R - P1 |
| P1 test | 250 | 0 | 49 | 50 | 151 (3PN 48, 4PN 44, 5PN 11, >5PN 48) | AI01-R - P1; P3 |
| P3 train (phases 1–3, 0PN added) | 3693 | 2199 (844 + 1346 added) | 384 | 699 | 411 | AI01-R - P3 |
| P3 test (new) | 461 | 100 | 100 | 100 | 161 | AI01-R - P3 |
| P4 train | 3750 | 2199 | 384 | 699 | 491 (411 old + 57 new) | AI01-R - P4 |
| P4 test | 460 | 100 | 97 | 102 | 161 | AI01-R - P4; AI01-S - slide 2 (460) |

- Phase 3 batch 1 (2025/12/11): before processing 2148 (0PN 109, 1PN 95, 2PN 1597, Multi 347); FUJINET-labelled 442 + 50 (2PN); used 170 + 50 (2PN) (0PN 109, 1PN 51, 2PN 50, Multi 10). Batch 2 (2026/01/05): before processing 1565 (0PN 76, 1PN 50, 2PN 1162, Multi 277); after processing N/A (AI01-R - P3).
- Phase periods: Phase 1 2024/06 → 2025/03; Phase 2 2025/04 → 2025/11 (AI01-R - P3).
- Wells in train / val, old vs new: train old 0PN 800 / 1PN 351 / 2PN 666 / 3PN 392 = 2209; train new 0PN 2155 (other classes same) = 3564; val 44 / 33 / 33 / 19 = 129 in both (AI01-R - P3).
- The 250-timelapse test set includes 67 unidentified frames from the DNP model; the 183-timelapse set excludes them (AI01-R - P1; DNP content, source report AI01-R).

## Results

Frame-level results without decision rules (AI01-R - P1; P2). Other windows (0–7 h, 7–15 h, 15–24 h) per version: see AI01-R.

| Version · window | 0PN | 1PN | 2PN | MultiPN | Overall |
|---|---|---|---|---|---|
| V1 · 0→24 h | 92,78% | 77,419% | 63,33% | 69,435% | 75,75% |
| V1 · at 16 h | 98,65% | 91,87% | 92,34% | 72,87% | 89% |
| V1 · at 19 h | 80,00% | 94,50% | 81,11% | 78,67% | 83,57% |
| V2 · 0→24 h | 97,68% | 79,26% | 74,89% | 82,77% | 83,25% |
| V2 · at 19 h | 100% | 94,83% | 100% | 86,23% | 95,12% |
| V3 · 0→24 h | 97,32% | 79% | 72,04% | 73,82% | 80,55% |
| V3 · at 19 h | 100% | 94,28% | 100% | 90,57% | 96,21% |

With decision rules, 250 timelapses, Overall (1PN / 2PN / MultiPN per rule: see AI01-R) (AI01-R - P1; P2):

| Logic · window | VERSION 1 (2025/03/12) | [FINE]-AI_1.0 (2025/08/14) | [FINE]-AI_2.0 (2025/10/21) |
|---|---|---|---|
| Max 0–24 h | 83,88% | 91,54% | 91,78% |
| Max 15–19 h | 87,70% | 91,10% | 91,34% |
| Mode 15–19 h | 85,96% | 87,82% | 87,56% |
| Mode 19–24 h | 87,75% | 83,91% | 89,91% |
| (ASTEC) Mode 7–19 h | 76,64% | 79,76% | 80,22% |
| (ASTEC) Max 19–21 h | 87,03% | 88,85% | 89,91% |

183 timelapses, Overall, same row order (AI01-R - P1; P2): VERSION 1 86,68 / 90,19 / 90,42 / 90,96 / 84,07 / 89,29%; [FINE]-AI_1.0 91,40 / 91,17 / 91,14 / 90,44 / 87,64 / 95,53%; [FINE]-AI_2.0 92,75 / 92,5 / 91,82 / 92,16 / 86,66 / 92,16%.

461 / 460-embryo test set, with decision rules, Overall (0PN / 1PN / 2PN / MultiPN per rule: see AI01-R) (AI01-R - P3; P4):

| Logic · window | v3.0 | v4.0 (P3) | v4.0 (P4) | v5.0 (P4) |
|---|---|---|---|---|
| Max 0–24 h | 85,11% | 87,79% | 88,32% | 89,13% |
| Max 15–19 h | 78,94% | 79,68% | 80,97% | 87,12% |
| Mode 15–19 h | 78,9% | 81,32% | 82,84% | 87,63% |
| Mode 19–24 h | 88,65% | 91% | 89,99% | 91,54% |
| (ASTEC) Mode 7–19 h | 75,22% | 80,13% | 81,19% | 81,19% |
| (ASTEC) Max 19–21 h | 85,11% | 87,65% | 88,32% | 89,38% |

- MultiPN at Max 0–24 h: v3.0 72,5%; v4.0 72,63%; v5.0 76,88%. v5.0 at Max 0–24 h: 0PN 93,97%, 1PN 88,65%, 2PN 98,03% (AI01-R - P3; P4; AI01-S - slide 13).
- Old customer design (time axis 0–20 h, concentrated 15–19 h): see [TIMEAXIS](../external-docs/timeaxis.md); the 15–19 h rules above cover that window.

## Conflicts

- ⚠️ v4.0 date and metrics: 2026/02/25, Overall 87,79% (AI01-R - P3) vs 2026/02/13, Overall 88,32% (AI01-R - P4); AI01-S slide 13 shows 88.3%, 2026/02.
- ⚠️ v4.0 in other reports: deployed on TL3/4 2026/03/12 (P4-R - slide 8, [Phase 3–4](../timeline/2026-phase-3-4.md)); 2025/12/29, Max 0h→24h 90,43% on the 250-TL set (P2512-R - slide 14, [Phase 2](../timeline/2025-phase-2.md)). No value is final: [Q-AAI-005](../open-questions.md) (old KB OP-006, OP-053).
- ⚠️ VERSION 1 date: 2025/05/14 (frame table, AI01-R - P1) vs 2025/03/12 (decision-logic tables, AI01-R - P1).
- ⚠️ Training frames total: 41577 (AI01-R - P1; also 14707 + 19588 + 7282) vs 41557 (pattern table, AI01-R - P1).
- ⚠️ Test set size: 461 (100 / 100 / 100 / 161, AI01-R - P3) vs 460 (100 / 97 / 102 / 161, AI01-R - P4; AI01-S slide 2 = 460).
- ⚠️ v5.0 training set: 3750 total with MultiPN 491 "(411 old + 57 new)" (AI01-R - P4); but 411 + 57 = 468 and 2199 + 384 + 699 + 491 = 3773.
- ⚠️ Where Mamba2 appears: 2× Mamba2 already in the base (VERSION 1) decoder (AI01-R - P1) vs AI01-S slide 13 lists "2× Mamba2 in decoder + Smooth module" as the change of v3.0.
- ⚠️ Number of classes: num class = 2 in the model (AI01-R - P1) vs 4 PN classes 0 / 1 / 2 / Multi (AI01-S - slide 2); possibly different levels (query class vs PN type), not stated.

## Open points

- AI01-R - P3/P4. Inference (medium): "FJS-AI01 v3.0 (2025/10/21)" is the same model as VERSION 3 / [FINE]-AI_2.0 (same date, same architecture note), but the sources never say so; test sets differ (250 vs 461), so Overall 91,78% and 85,11% are not comparable.
- AI01-R - P3/P4. Which v4.0 numbers are final (2026/02/25 vs 2026/02/13): ask the FJS AI team.
- AI01-S - slides 3, 8, 10-12. Loss formulas and architecture diagrams are images: see original.
- AI01-R - P1. Inference (low): the engine's analysis-version ≥ 2 window 0–24 h (see TIMEAXIS) may correspond to rule Max 0h→24h; not stated in the sources.
- AI01-R - P3. Phase 3 batch 2 results after processing are N/A in the source.

## Phase 5 (report 2026/12/03)

- PN Phase 5: overall Max 0–24h 89.81 %, slice-weighted merge, PN slice located: the [project timeline](../timeline/README.md).
- Open questions to ASTEC on PB vs PN and on vacuole timing (2026/11/27, unanswered on 2026/12/03): the [AI06–AI12 roadmap](../roadmap-ai06-ai12.md).
- Bovine embryos (lipid hides PN; Kyushu lighting 2 centre + 3 surrounding lamps; 2PN right on 5 / 6 images, positions off): the [bovine evaluation](../bovine-evaluation.md).

---
type: explanation
owner: AIIC
updated: 2026-12-10
sources: [doc:P4-R, doc:P5-R2, doc:TR-1203, doc:AI-model-explain-VN_20260707, doc:VN-Astec-Milestone-2026-07]
---
# astec-ai: overview

The AI models that analyse embryo time-lapse images for ASTEC, built by the AIIC AI team since 2024-06. They run inside ASTEC Image Intelligence (the Engine) and in the demo app.

## Main functions

| Model | Task | Kind |
|---|---|---|
| [AI01](models/ai01-pn.md) | PN type of the embryo: 0 / 1 / 2 / MultiPN | Instance segmentation per frame over a frame sequence, smoothing, decision rule (Max or Mode over a time window) |
| [AI02](models/ai02-micropn.md) | MicroPN present or absent | Segmentation per frame (DINOv2 backbone, 11 slices), decision rule over 12–19 h |
| [AI03](models/ai03-direct-cleavage.md) | Normal / DC1 / DC2 | Rules (F-DC) on the AI05 cell counts after CRF smoothing |
| [AI04](models/ai04-reverse-cleavage.md) | Normal / RC1 / RC2 | Rules (F-RC) on the AI05 cell counts after CRF smoothing |
| [AI05](models/ai05-cell-count.md) | Number and position of blastomeres per frame | Instance segmentation (Mask2Former, DINOv2, ViT-Adapter) |
| AI06–AI12 | Foundation model, structure segmentation, stage classification, morphometry, ICM / TE grade, Gardner composer, variability score, Astec Score | New pipeline for the ASTEC request of 2026-07-29 ([roadmap](roadmap-ai06-ai12.md)) |

- Common input: one frame = 11 focal slices. A shared cropped-embryo module crops each slice to 400 × 400 around the embryo ([research](research/shared-modules.md)).
- AI01, AI02 and AI05 are image models. AI03 and AI04 are logic on the AI05 count sequence ([model explanation](model-explanation.md)).
- Labels come from ASTEC and ASD.LC doctors. FJS does not label clinical ground truth by itself; label confirmation by ASTEC is the main bottleneck ([open questions](open-questions.md)).
- Models are described, never their weights or internal values (PL-BrSE, 2026-11-12).

## Results in the latest report (2026-12-03)

| Model | Version | Result |
|---|---|---|
| AI01 PN | Phase 5 | Overall Max 0–24 h 89.81 %; the slice where the PN appears is now located |
| AI02 MicroPN | IS-SEG-MultiState + newrule | Accuracy 88.66 % (not yet in the runtime) |
| AI03 DC | F-DC v4.0 | Part 3: logic 100 %, full pipeline 97.79 % |
| AI04 RC | F-RC v4.0 | Part 3: logic 94.30 %, full pipeline 80.65 % |
| AI05 cell count | v7.0 (2026-06-30) | Overall 88.20 % |
| AI12 demo score | General function | AUROC 0.843 at Day 4 (test) |

History by period: [timeline](timeline/README.md). Targets agreed in 2025-02: [targets versus present](targets-vs-present.md).

## Dependencies on other scopes

| Scope | Contract |
|---|---|
| `image-intelligence` | [image-intelligence-to-astec-ai.md](../../shared/knowledge/interfaces/image-intelligence-to-astec-ai.md): the Engine calls the Python pipelines of analysis versions 2.0–4.2 and writes the result files |
| `tl4` | Indirect: the AI input images are the TL4 composite images ([tl4-to-image-intelligence.md](../../shared/knowledge/interfaces/tl4-to-image-intelligence.md)) |

## Version in delivery

- The AI adapter (Python package of the pipelines) was delivered as develop of 2026-12-07; the Engine default analysis version is 4.2 ([engine settings](../../image-intelligence/knowledge/engine-settings.md)).
- Which model version of each AI runs on TL3 / TL4 is not stated clearly in the reports ([Q-AAI-004](open-questions.md)).
- FJS and ASTEC number versions differently: the original DNP AI counts as version 1 for ASTEC ([shared open questions](../../shared/registers/open-questions.md), Q-SH-014).

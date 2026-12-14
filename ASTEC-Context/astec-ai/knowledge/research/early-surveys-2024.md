---
type: reference
owner: AIIC
updated: 2026-12-10
sources: [doc:SV-AI02, doc:SV-AI03, doc:SV-LOG]
---
# Early surveys 2024: AI02 and AI03 literature

Sources: SV-AI02 (survey of MicroPN features), SV-AI03 (survey of approaches for cell stages), SV-LOG (AI02 U-Net training log, header row only). No date in the files. What was finally built: [AI02](../models/ai02-micropn.md), [AI03](../models/ai03-direct-cleavage.md). Originals: [external documents register](../../../shared/registers/external-documents.md).
## AI02 — microPN survey

- Micro PN: per the ASTEC-provided material, a PN below 13.67 µm is regarded as micro PN (SV-AI02).
- In the customer data, micro PN appears in 3PN, 4PN and 5PN cases; the report shows 3PN easy, 3PN hard and 4PN examples (images: see original) (SV-AI02).
- Papers cited, grouped by the report:
  - Zygote classification (2.1 PN and 3PN): "Capalbo et al. 2017" (SV-AI02).
  - Micro PN size analysis: Nakajima et al. 2022 (SV-AI02).
  - Clinical importance of micro PN: "Are tri-pronuclear embryos that show two normal-sized pronuclei and additional smaller pronuclei useful for embryo transfer?" (2022); "Assessing the clinical viability of micro 3 pronuclei zygotes" (2023); "The utility of human two plus one small pronucleated zygotes (2.1PN) based on clinical outcomes and the focused ploidy analysis" (2024) (SV-AI02).
  - PN classification with deep learning: "Development of an automated two pronuclei detection system on time-lapse embryo images using deep learning techniques" (2020); "Variation of female pronucleus reveal oocyte or embryo abnormality: An expert experience deep learning of non-dark box analysis" (2021); "An explainable deep learning-based algorithm with an attention mechanism for predicting the live birth potential of mouse embryos" (2022) (SV-AI02).
  - Survey of AI in embryo selection: "A brief history of artificial intelligence embryo selection: from black-box to glass-box" (2024) (SV-AI02).
- The sections "Hướng đã tiếp cận" and "Hướng tiếp theo" are headings only, no text in the extract (SV-AI02).

## AI03 — approaches for stage / cleavage

| # | Approach | Data cited | Notes in report | Ref |
|---|---|---|---|---|
| 1 | Single-frame classification (1 frame → model → class) | about 300 time-lapses (114793 frames) | Accuracy relatively good (> 0.9); papers that classify 3-cell stage show stable recall but low precision (0.7) → judged not suitable for AI03 | SV-AI03 |
| 2 | Sequence model (Transformer etc.) over the whole time-lapse | mouse: 100 videos, about 314 images each, 8 stages; human (EmbryoFormer): 440 videos, about 339 images each, 4 stages; human (CNNs+Trans+CRF): 341 train / 73 val / 73 test, about 325 images each, 13 stages; cited total about 440 time-lapses (148918 frames) | On human embryos 3-cell stage is lower: precision and recall about 0.8 (vs 0.95 for other classes) | SV-AI03 |
| 3 | Segmentation / detection of cells per frame, linked by a tracking algorithm (same idea as AI01) | 890 TLT videos; 2785 images in total, 350 images per cell stage | Paper used YOLOv5; 3-cell precision low, but authors state the model can detect direct and reverse cleavage; strength: all cells visualised per frame; counting cells per frame needs very high, stable accuracy (1→2→3 is normal, only 1→3 is direct cleavage) | SV-AI03 |

- Papers named for the approaches: "Towards the automation of early-stage human embryo development detection" (BioMedical Engineering OnLine); "Multi-Task Deep Learning With Dynamic Programming for Embryo Early Development Stage Classification From Time-Lapse Videos" (IEEE); "EmbryosFormer: Deformable Transformer and Collaborative Encoding-Decoding for Embryos Stage Development Classification" (arXiv 2210.04615); "Developmental Stage Classification of Embryos Using Two-Stream Neural Network with Linear-Chain Conditional Random Field"; "Detecting Human Embryo Cleavage Stages Using YOLO V5 Object Detection Algorithm" (SV-AI03).
- Result tables / figures of the papers: see original (SV-AI03).

## AI02 U-Net training log — what it tracks

- Sheet1 columns: Epoch, Training Loss, Validation Loss, Seg Mean Iou, Seg F1 Score, Seg Accuracy, Seg Precision, Seg Recall, False Recall, Accuracy, True Recall; 38 data rows (SV-LOG).
- Trang tính1: Epoch and Accuracy (percent and fraction), 38 data rows (SV-LOG).
- Meaning: per-epoch segmentation metrics plus image-level accuracy with true / false recall. Final values are not taken from this log (values per epoch: see original).

## Conflicts

- Micro PN threshold: below 13.67 µm (ASTEC material, SV-AI02) vs PN diameter below 15 µm (Nakajima et al. 2022 as cited, SV-AI02). Not resolved here; check [AI02](../models/ai02-micropn.md) for the threshold used.

## Open points
- SV-AI02 and SV-AI03 carry no date; "2024" comes from the survey folder context and the latest cited paper years. Inference (medium): they predate the models in the AI02 / AI03 pages.

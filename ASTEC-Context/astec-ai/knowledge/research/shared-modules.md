---
type: explanation
owner: AIIC
updated: 2026-12-10
sources: [doc:CROP-R, doc:ICM-R, doc:GEN-R, doc:IMB-R]
---
# Shared modules and research: cropped embryo, ICM, image generation, imbalanced data

Sources: four AIIC technical reports of 2025 (Word, Vietnamese): CROP-R (cropped embryo module), ICM-R (ICM), GEN-R (image generation), IMB-R (imbalanced data applied to ASTEC). No version; figures and formulas only in the originals. Originals: [external documents register](../../../shared/registers/external-documents.md).
## Summary

- Cropped Embryo is the first module of the pipeline of every AI (before each AI's own "AI Embryo Processing Module"): one frame = 11 slices in, array (11,400,400,1) out (CROP-R - Tổng quan).
- It exists because the captured image shows the whole dish; dish information is unnecessary and would disturb the models (CROP-R - Mục tiêu).
- ICM (inner cell mass) work was at an early stage: 0% labelled data, only a public dataset tried (ICM-R - Tình trạng dữ liệu).
- Image generation (mask → image) was studied in 3 stages; added generated cell images gave only small, non-uniform changes in cell-count accuracy (GEN-R - Thực nghiệm, Kết luận).
- The imbalanced-data report lists the methods applied to AI01–AI03 (augmentation, architecture, generation, training technique, loss) (IMB-R - Phương pháp).

## 1. Cropped Embryo module (shared embryo-crop module) — CROP-R

Components in order: Input → Preprocessing → Embryo detection model → Postprocessing → Cropped Median process → Output (CROP-R - Tổng quan).

| Item | Value / behaviour | Ref |
|---|---|---|
| Input | 1 frame = 11 slices/images of the embryo | CROP-R - Tổng quan |
| Preprocessing | resize to (640,640,3), normalise, transpose (H,W,C) → (C,H,W) = (3,640,640) | CROP-R - Preprocessing |
| Detector | RT-DETR, version `rtdetr_r50vd_6x_coco` (original source code); the training config file is named in the report (path not copied) | CROP-R - Embryo detection model |
| Backbone | PResNet-50vd (ResNet-50 variant-d), 50 layers, 4 stages, features at stride 8, 16, 32; pretrained weights, frozen BatchNorm | CROP-R - Đặc tả kỹ thuật |
| Hybrid Encoder | input channels [512, 1024, 2048]; hidden 256; 1 layer; 8 heads; feed-forward 1024; dropout 0; GELU | CROP-R - Đặc tả kỹ thuật |
| Transformer Decoder | feature channels [256,256,256]; 3 levels; 6 decoder layers; 10 queries; 100 denoising queries; hidden 256 | CROP-R - Đặc tả kỹ thuật |
| Detector post-processing | keep top-2 queries by confidence; evaluation spatial size 640×640; output box = (confident, x_min, y_min, x_max, y_max) | CROP-R - Đặc tả kỹ thuật |
| Postprocessing | convert the N boxes (one per slice) back to coordinates of the original image | CROP-R - Postprocessing |
| Cropped Median | per slice: centre of the box; median of the 11 centres = standard centre of the frame; new 400×400 box on that centre; crop all slices with it. Purpose: keep slice properties and avoid centre shift between slices | CROP-R - Cropped Median |
| Output | tensor (11,400,400,1) | CROP-R - Cropped Median |
| Data / result | train 400 images, test 400 images, accuracy 98% (metric not defined in the report) | CROP-R - Kết quả |

## 2. ICM (detection and grading of inner cell mass) — ICM-R

Scope: report on business meaning, methods, data status and results for detecting and judging ICM quality of blastocysts in IVF (ICM-R - Mục tiêu).

- Pipeline: ICM image → preprocess → segmentation model → ICM output; the hidden state of the segmentation is passed to a classify module for ICM grading (ICM-R - Tổng quan Pipeline).
- Business: experts classify on day 3 (cleavage; ideal cell count about [6, 10], [3, 6] can still be potential) and day 5 (blastocyst; judged by blastocyst expansion, ICM, trophectoderm epithelium TE) (ICM-R - Nghiệp vụ ICM).
- Grades used in the classification data: A / B / C (ICM-R - Tình trạng dữ liệu).

### Decided / applied

- Proposed approach: new backbones in the models below; **Version 1.0 = DINOv2-Mask2Former** (ICM-R - Version 1.0).
- Version 1.0 flow: DINOv2 multi-scale features {C1..C4} → linear projection to {F1..F4} (feature alignment) → Mask2Former pixel decoder → transformer decoder with learnable object queries → mask head + class head → masks M and class logits C (ICM-R - Version 1.0). The report gives no result table for Version 1.0 (ICM-R - Thực nghiệm).

### Data status (labelled share 0% at report time)

| Set | Total (timelapse) | Stage 1 | Stage 2 | Planned |
|---|---|---|---|---|
| ICM-Classification, unlabelled | 450 | 225 (A 75 / B 75 / C 75) | 225 (A 75 / B 75 / C 75) | stage 1 2025/05/08 → 2025/06/06; stage 2 2025/06/09 → 2025/06/20 |
| ICM-Detection, unlabelled | 500 | 250 | 250 | same as above |

Labelled = 0 in both sets, completion time N/A (ICM-R - Tình trạng dữ liệu).

### Public-dataset experiment ("ICM det")

Data: a public dataset shared on Roboflow (URL masked in the extract); not ASTEC data (ICM-R - Bộ dữ liệu roboflow).

| Model | Accuracy | F1 | Precision | Recall |
|---|---|---|---|---|
| Convnextv2-tiny + unet | 0.980824 | 0.808710 | 0.719162 | 0.849035 |
| Convnextv2-base + unet | 0.982083 | 0.822346 | 0.717021 | 0.872505 |
| Resnet50 + unet | 0.980036 | 0.789832 | 0.806750 | 0.805587 |

(ICM-R - Thực nghiệm ICM det)

### Methods considered (list only)

DETR, RF-DETR, Mask2Former, Mask R-CNN (ICM-R - Các phương pháp thử nghiệm hiện tại). Backbones compared: ResNet, Swin, Hiera, DINOv2, DINOv3 (ICM-R - Phương pháp đề xuất). Comparison table: see original.

## 3. Image generation (sinh ảnh / GEN ẢNH) — GEN-R

Topic: generate medical images from detection masks, project ASTEC-AI-RD (GEN-R - cover). The author named on the cover is masked and not recorded.

- Problem: input = mask m (H×W, each pixel a semantic label); output = generated image H×W; goal = a mapping mask → realistic image (GEN-R - 1.2).
- Challenges: (1) few images carry masks, hard for supervised learning; (2) multi-focus capture: focus information is not recorded or is lost between customer and company, and camera settings differ between images (GEN-R - 1.3).
- Use in ASTEC: add generated cell images to the cell-count training data (GEN-R - Thực nghiệm).

### Stages and results

| Stage | Method | SSIM | FID | Note | Ref |
|---|---|---|---|---|---|
| Public-data test | SPADE (GAN) | 0.0270 | 78.7554 | Cleavage Embryo public dataset: 1548 images, split 1232:316, 800×800, single focus, COCO instance labels | GEN-R - 2.3 |
| Public-data test | Conditional DDPM, direct-input fusion | 0.0280 | 58.7130 | same dataset | GEN-R - 2.3.4 |
| 1 | Single-focus model: VAE-style encoder (256-d mean / std) + SPADE ResBlk generator + VGG11-based discriminator; blur post-processing from a pinhole focus formula | 0.0077 | 138.5954 | slice 5 only; slices differ little; applying to other slices adds artifacts | GEN-R - 3.1 |
| 2 | 11 focal planes at once; StyleGAN-based latent space; loss evaluated per focus | 0.3661 | 176.1801 | per-channel FID: 251.27, 221.31, 152.32, 116.89, 116.65, 134.44, 145.81, 161.68, 179.78, 210.68; less noise, more realistic | GEN-R - 3.2 |
| 3 | Diffusion + ControlNet branch; VAE (U-Net based) trained first, then ControlNet; uses unlabelled data to create image + mask pairs | 0.3902 | 151.2889 (mean) | clearer relation between slices | GEN-R - 3.3 |

Stage 1 loss list: GANLoss, MSELoss, L1Loss, VGGLoss, KLDLoss (GEN-R - 3.1.2). Architecture figures and formulas: see original.

### Effect on cell count (experiment)

Customer data: 1555 images (cells 1–9+). Per-cell-count accuracy is in the original table; totals below.

| Model | Added data | Total images | Accuracy before | Accuracy after | Ref |
|---|---|---|---|---|---|
| Hiera2.1 + Mask2Former | (1): +499 (cells 3, 5, 6, 7) | 2054 | 84,09 | 84,28 | GEN-R - Thực nghiệm |
| Hiera2.1 + Mask2Former | (2): +597 (cells 3, 5, 6, 7) | 2152 | 84,09 | 84,47 | GEN-R - Thực nghiệm |
| DINOv2 + Mask2Former | (1): +597 | 2152 | 84,71 | 83,34 | GEN-R - Thực nghiệm |

- Report remark: adding images for low-accuracy classes improved the Hiera result, but the model still did not learn small cells vs large fragments in abnormal images (cells 5, 6, 7) (GEN-R - Nhận xét).
- Report conclusion: the added data does not improve the total on all architectures; it only diversifies rare cases and cannot represent cells with fragments, which may limit learning (GEN-R - Kết luận).

### Methods considered (list only)

GAN branch: Pix2Pix (2017), Pix2PixHD (2018), SharpGAN (2022), SPADE (2019), SIAN (2023), SAFRON (2021), SEAN (2020), CLADE (2021), OASIS (2021). Diffusion branch: Palette (2021), SegGuidedDiff (2024), Med-DDPM (2023), SDM (2022), ControlNet (2023), LayoutDiffusion (2023), Uni-ControlNet (2023). Feasibility by approach in the report: GAN high, Diffusion medium, VAE / Normalizing Flow / Autoregressive low (GEN-R - 2). Full comparison tables: see original.

## 4. Imbalanced-data methods applied to ASTEC — IMB-R

The report is a survey (causes, binary vs multi-class, resampling, loss, augmentation, foundation models) plus one table of what was applied in "ASTEC-Bio" (IMB-R - Phương pháp). Only the applied part is kept.

### Applied (AI01–AI03)

| Task | Augmentation | Architecture | Generated images | Training technique | Loss | Effect (report wording) | Ref |
|---|---|---|---|---|---|---|---|
| AI01 | shift, rotate, scale | Swinv2 + Mamba2 + pixel decoder (mask attention) | no | fine-tune | CE + dice | partly solved; still imbalanced at 1PN | IMB-R - Phương pháp |
| AI02 | shift, rotate, scale | DINOv2 + ViT adapter + pixel decoder | no | domain adaptation + feature extraction | CE + dice | solved to some extent | IMB-R - Phương pháp |
| AI03 | shift, rotate, scale, brightness change | DINOv2 + ViT adapter + pixel decoder | yes | feature extraction | CE + dice | still imbalanced at classes 5 → 7 | IMB-R - Phương pháp |

### Methods considered (list only, with the report's A–D rating)

- Rated A: basic augmentation, generation (GAN / diffusion), Focal Loss; transfer learning by feature extraction and by domain adaptation (IMB-R - 2.1, 2.2).
- Rated B: fine-tuning, loss-based re-weighting (IMB-R - 2.2).
- Rated C: SMOTE, ADASYN, feature-level balancing (IMB-R - 2.1).
- Rated D: undersampling (random, Cluster Centroids, NearMiss), bagging / boosting (IMB-R - 2.1).
- Report position: pretrained foundation models (CLIP, DINOv2, SAM) keep generalisation on small or imbalanced data without classic balancing (IMB-R - 2.2). Architecture families compared: CNN-based, Transformer-based, State Space Model-based (S4, Mamba, MambaVision), Encoder–Decoder (IMB-R - Learning Imbalanced Data With Vision Transformers).
- Paper titles named: "Learning Imbalanced Data With Vision Transformers"; "Data Augmentation of Minority Class with Transfer Learning for Classification of Imbalanced Breast Cancer Dataset Using Inception-V3" (IMB-R - 2, 2.2). Year not given in the report.

## Conflicts

- No numeric conflict between these four sources. Internal points shown for the reviewer, not resolved:
  - ⚠️ GEN-R: the Hiera table's "Data bổ sung (2)" (597, total 2152) has the same size as the DINOv2 table's "(1)" (597, total 2152); accuracy "before" differs by model (84,09 vs 84,71) (GEN-R - Thực nghiệm).
  - ⚠️ ICM-R: Version 1.0 is DINOv2-Mask2Former, but the only measured results are ConvNeXtV2 / ResNet50 + UNet on a public dataset (ICM-R - Thực nghiệm).

## Open points

- CROP-R - Kết quả: "accuracy 98%" has no metric definition; train and test are both 400 images, no dataset description.
- ICM-R - Thực nghiệm: Inference (medium): F1 values do not match F1 computed from the listed Precision and Recall (e.g. ConvNeXtV2-tiny: listed 0.8087; 2PR/(P+R) from 0.719162 and 0.849035 is about 0.779), so F1 may be averaged per class; confirm with the author.
- GEN-R - 3.2: 10 per-channel FID values are listed for 11 focal planes; Inference (medium): their mean is about 169.1, not the stated 176.1801, so one value may be missing.
- ICM-R: labelled ICM data was 0% at report time (dates 2025/05/08 → 2025/06/20); later status is not in these four reports (see period reports of Phase 2).
- IMB-R - Phương pháp: the AI01–AI03 table is undated and AI01 uses Swinv2 + Mamba2 here; compare with [TIMEAXIS](../external-docs/timeaxis.md) and [engine settings](../../../image-intelligence/knowledge/engine-settings.md) for what the engine runs. Inference (medium): report is later than 2025/08 (inventory note), not stated in the report.

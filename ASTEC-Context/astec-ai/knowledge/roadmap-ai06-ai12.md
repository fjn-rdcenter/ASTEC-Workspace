---
type: explanation
owner: AIIC
updated: 2026-12-10
sources: [doc:TR-1203, doc:A12-D, doc:QA-1203]
---
# ASTEC requirements and the AI06–AI12 pipeline

Source: TR-1203, the technical report deck "Báo cáo thực tích dự án ASTEC" for the meeting of 2026-12-03 (53 slides, Vietnamese; "sN" = slide N). Text only, no image taken. The facility is written ASD.LC. Originals: [external documents register](../../shared/registers/external-documents.md).
- AI01–AI04 results of the same meeting: [Phase 5](timeline/2026-phase-5.md). The deck itself covers AI06, AI07, AI09 and AI12.

## 1. Document exchange behind the requirements (s3)

Six exchanges 2026/07/31 → 2026/11/17:

| Date | Direction | Document | Content |
|---|---|---|---|
| 2026/07/31 | from ASTEC | `20260729_胚評価AI_開発依頼書_要件定義・基本設計.pptx` | development request AI01–AI12 |
| 2026/08/10 | from ASTEC | ASD.LC data structure analysis / integrated AI study (pptx, 2026/08/06) | case-data structure for AI |
| 2026/08/18 | to ASTEC | `File_RoadMap.xlsx`, `Compare_method.xlsx`, `Data_Evaluation` | ideas and plan AI01–AI12; ASTEC Score method; data available |
| 2026/09/07 | to ASTEC | File QA | labelling rules for all AI (AI01–AI12) |
| 2026/10/19 | from ASTEC | `annotation 項目 ドラフト.xlsx` | items proposed by the ASD.LC doctors |
| 2026/11/17 | from ASTEC | `20261117_FUJINET打合せ_AI活用のお礼とAI開発の整理.pptx` | 41 evaluation items, AI direction |

## 2. Requirements (s5–s9; source: ASTEC deck 2026/11/17, s19–41)

- **52 items** affect the embryo score: **41** from images (time, count, area, shape — given by AI), **8** human factors (patient, staff; e.g. wife's age, number of treatments), **3** environment factors (culture conditions; e.g. incubator type, gas concentration) (s5).
- The **41** image items: **29** quantitative (time, count, length, area; e.g. PN count, t2–t9+, tB, tEB, expansion), **4** semi-quantitative (%, degree, count; e.g. fragmentation, collapse), **8** qualitative (grade, shape impression; e.g. ICM, TE class). FUJINET works on the 29 quantitative items first (s6).
- Mapping of the 29 to FUJINET AI (s7–s8): **18** already in an AI's scope (10 delivered AI01–AI05, 8 planned AI07 / AI08 / AI10 / AI11), **8** extendable from AI01 / AI05 / AI07 / AI08 (logic, labels), **3** need a new model (tPB2, multinucleation, developmental arrest).

| AI | State (s8) | In scope | Extendable |
|---|---|---|---|
| AI01·02 PN | delivered | PN number, tPNf | PN size asymmetry, asynchronous PNBD |
| AI03 Direct Cleavage | delivered | DC1, DC2 | — |
| AI04 Reverse Cleavage | delivered | RC | — |
| AI05 cell count / timing | delivered | t2, t3·t4·t5, t6·t7, t8, t9+, rapid cleavage | cc2·cc3, s2·s3, blastomere size evenness |
| AI07 stage marking | this report | tSC, tM, tSB, tB, tEB | day of blastulation, early compaction |
| AI08 morphometry | plan 11/2027 | blastocyst area | zona pellucida thickness |
| AI10 Gardner composer | plan 04/2027 | expansion grade (1–6) | — |
| AI11 MVS | not started | morphokinetic variability (MVS) | — |

- Priority by relevance to euploidy (ASTEC deck s35; s9): **first 11** = strong ●●● 6 (PN number; t8, t9+; tB, tEB, day of blastulation) + medium ●● 5 (t6·t7; tSC, tM, tSB; expansion grade); **next 18** = weak ● 5 (DC1 / DC2; t2, t3·t4·t5; new: tPB2, multinucleation), unrelated 4 (tPNf; RC; cc2·cc3, s2·s3), no data 9 (PN size asymmetry, asynchronous PNBD; rapid cleavage, blastomere size evenness; early compaction; blastocyst area, ZP thickness; MVS; new: developmental arrest). All 11 priority items belong to delivered or planned models.
- ASTEC formulas for cc / s (s42): cc2 = t3 − t2, cc3 = t5 − t3; s2 = t4 − t3, s3 = t8 − t5.

## 3. Pipeline (s11–s13)

- Timelapse (5 days) → **AI06 Foundation Model** (base: latent embedding) → AI06 Head (embryo structure masks), **AI07** Head (stage per frame), **AI09** Head (ICM / TE grade); **AI08** rule (morphometry from masks: ZP thickness, blastocoel occupancy), **AI10** rule (Gardner composer, expansion 1–6), **AI11** data analysis (trajectory: MVS, Trajectory Score 0–10); AI01–AI05 (upgrade "AI13"); all results → **AI12** late fusion (Astec Score, 正倍数性に近づくスコア). Case-study factors (8 human + 3 environment) enter as W = Σ αi·xi + b; other clinics keep W frozen and fine-tune with IVF-cycle data (s11; ASTEC deck s40–41).
- Twelve models: old 5 (AI01–AI05), new 7 (AI06–AI12). This report covers AI01–AI04 and AI06, AI07, AI09, AI12 (s12).
- Why AI06 helps: features learned once from ASTEC timelapses; AI07 / AI09 learn only a head on them (fewer labels, more stable); AI08 measures only the masked region; AI10–AI12 gain indirectly. 7 of the 11 priority items belong to AI07 and AI10 (s13).

## 4. AI06 Embryo Structure Segmentation / Foundation Model (s15–s22)

- Goal: a shared foundation model learned without labels from ASTEC timelapses; segmentation of 9 regions requested by ASTEC, **4 done** (ZP, blastocoel, ICM, TE), 5 not yet (whole embryo, cell boundary, fragment, perivitelline space, hatching hole). ASTEC targets: Dice blastocoel and TE ≥ 0.90, ICM ≥ 0.85, diameter error ≤ ±3 % (s16).
- Data (s17): ASTEC timelapses 2,465 embryos · 535 patients · 3 facilities (1,062 / 999 / 404); no mask labels; Gardner grade at the right time only 24 / 473 embryos. Public data: Roboflow Blast Segment v16 (CC BY 4.0), 536 images (train 423 · valid 58 · test 55), labels ICM / TE with A / B / C; FUJINET added blastocoel (from the TE ring) and ZP (Hough circle). Domain gap: colour images, other magnification.
- Method (s18): step 1 self-supervised DINOv2 (ViT-L/14) on 2,465 unlabelled embryos → latent embedding; step 2 frozen backbone, train only the segmentation head on the 536 public images; step 3 pseudo-labels on ASTEC images (473 embryos, 5,798 frames) reviewed by specialists, fed back to step 2. About 235 embryos uploaded to the Label Tool for review.
- Result on the public test set (s19; AI09 head without → with AI06):

| | ICM | TE | Blastocoel | ZP |
|---|---|---|---|---|
| IoU % baseline → AI06 | 72.51 → 75.40 (+2.89) | 68.47 → 71.68 (+3.21) | 70.38 → 73.64 (+3.26) | 89.35 → 92.35 (+3.00) |
| Dice % baseline → AI06 | 80.04 → 83.99 (+3.95) | 79.65 → 83.21 (+3.56) | 80.45 → 83.35 (+2.90) | 90.63 → 94.26 (+3.63) |

- Not evaluated: ASTEC data (no structure labels); diameter error (no device parameters for Roboflow, no region labels for ASTEC) (s21).
- Next (s22): FUJINET — retrain with ASTEC-confirmed labels for all 3 facilities, fine-tune the last backbone blocks (now fully frozen), add the 5 missing regions, upgrade the foundation model (augmentation, hyper-parameters; roadmap needs 2,311 more TL). ASTEC — embryologists confirm masks on the Label Tool (~235 embryos), provide 2,311 embryo timelapses from other facilities.

## 5. AI07 Developmental Stage Classifier (s23–s31)

- Goal: a stage for every frame in biological order. Scope 6 milestones tSC → tHB (ASTEC asked first for tSC → tEB, request 17/11); results for **4**: tM, tSB, tB, tEB; not yet tSC, tHB. ASTEC targets: accuracy per stage > 92 %, timing error < 30 min (s24).
- Data (s25–s26): ASTEC 395 embryos · 135,040 frames (≥ Day 4, containing the 4 stages; slice 6 of 11), no stage labels. Public: Zenodo human-embryo timelapse set, 703 labelled embryos (~200 frames each; train 493 · valid 105 · test 105), 299,383 frames (7 slices, 1 used); labels tM → tHB. Frames with label train / val / test: tM 12,331 / 2,222 / 2,156; tSB 11,516 / 2,813 / 2,407; tB 6,418 / 959 / 1,645; tEB 12,227 / 2,541 / 2,196; tHB 46 / 0 / 0; total 42,538 / 8,535 / 8,404.
- Method (s27): frozen AI06 backbone → one 2,048-dim vector per frame; StageDiff head learns frame stage and change points (16 Zenodo stages merged into 7 classes); biological constraint (stage only stays or rises) smooths and removes backward jumps; specialist review of predicted ASTEC labels fed back. Roadmap (16/08/2026): 600 TL requested, 395 uploaded.
- Result on 105 Zenodo test embryos (s28; %):

| Model | Accuracy | Edit | F1@10 | F1@25 | F1@50 |
|---|---|---|---|---|---|
| AI07 baseline | 74.27 | 77.71 | 78.62 | 74.38 | 65.62 |
| + AI06 backbone | 77.26 | 76.92 | 79.74 | 75.84 | 68.34 |
| + AI06 + order correction | 78.24 | 87.52 | 87.27 | 79.16 | 70.49 |

- Accuracy per stage (s29): t9+ 85.1, tM 81.7, tSB 70.5, tB 67.1, tEB 69.0. Errors only between neighbouring stages (tB ↔ tEB 23–28 %). Target not reached (accuracy 78.24 %, F1@50 70.49); tSC has no label, tHB no test frame. No figure on ASTEC data yet (run done, uploaded to the Label Tool for doctors) (s30).
- Next (s31): FUJINET — more public / ASTEC data toward > 92 %; add tSC; measure timing error (boundary F1) on ASTEC labels; derive day of blastulation. ASTEC — doctors correct AI07 ver.0 milestones tM → tHB on Label Studio; add tSC marks.

## 6. AI09 ICM / TE Grader (s32–s38)

- Goal: segment ICM and TE on the blastocyst image and grade A / B / C (Gardner). Target accuracy 92 % for ICM and TE (a FUJINET target) (s33).
- Data (s34): ASTEC 400 class-balanced embryos, 246 usable (with tB), graded by doctors: ICM 136 A · 96 B · 14 C; TE 39 A · 110 B · 97 C; no masks, so test only. Public: Roboflow Blast Segment v16 (536 images; grade A = 65 % of ICM and 58 % of TE; few C).
- Method (s35): centre slice 448 × 448 → frozen AI06 backbone → AI09 head (A / B / C + class probability); specialists confirm predictions and the grading time.
- Results (s36; accuracy %):

| Data | Model | ICM A / B / C / total | TE A / B / C / total |
|---|---|---|---|
| Roboflow test | baseline | 97.4 / 92.77 / 33.33 / 74.5 | 77.7 / 57.76 / 50 / 61.82 |
| Roboflow test | AI06 + AI09 head | 100 / 67.87 / 66.67 / 78.18 | 87.15 / 59.2 / 50 / 65.45 |
| ASTEC 246 | baseline | 83.17 / 71.22 / 56.02 / 70.13 | 80.00 / 34.65 / 70.61 / 61.80 |
| ASTEC 246 | AI06 + AI09 head | 88.00 / 69.84 / 63.73 / 74.00 | 81.13 / 37.47 / 71.09 / 63.20 |

- ASTEC: ICM right on 182 embryos (74.0 %), TE on 156 (63.2 %); the AI grade is the majority over frames in the 3 h before the blastocyst milestone, while the expert grades one frame (window chosen by FUJINET). Roboflow ICM-B is the only class that drops (92.77 → 67.87); class C has only 3 ICM / 4 TE test images. TE-B weakest on ASTEC (37.47 %): training data lean to A (s36–s37).
- Next (s38): FUJINET — more labelled data (TE B / C first), retrain at 448 × 448 with finer masks (now 56 × 56), try other backbones (e.g. DINOv3). ASTEC — say when ICM / TE masks on ASTEC timelapses can be provided.

## 7. AI12 Astec Score (s39–s52)

- The AI12 part also exists as a separate deck `A12-D` (14 slides = TR-1203 s39–s52, same text) with a Japanese edition used for terms. The PL-BrSE noted on 2026-12-01 that these files are confirmed for AI use; the image and embryo-code rules still apply.

- Goal: one score per embryo from the other AIs' outputs, with the reasons. ASTEC asks two scores (deck 2026/11/17): ① 正倍数性に近づくスコア (label: PGT-A) and ② pregnancy / live-birth score (label: pregnancy, live birth). This period: a **demo score** (transferability: probability that the embryo is eligible for transfer), because pregnancy labels are few (s40).
- Data (s41): one clinic split by first-visit year into 3 simulated clinics, 164 cycles, 70 pregnancies so far. Features from AI output: 16 / 29 quantitative items; human / environment factors 5 / 11 available (not used in the demo).

| Embryos (patients) | Clinic 1 (2019–2020) | Clinic 2 (2021) | Clinic 3 (2022) | Total |
|---|---|---|---|---|
| time-lapse | 311 (18) | 770 (64) | 233 (22) | 1,314 (104) |
| eligible for transfer | 195 (18) | 443 (64) | 133 (22) | 771 (104) |
| train | 171 (7) | 649 (51) | 117 (11) | 937 (69) |
| test | 140 (11) | 121 (13) | 116 (11) | 377 (35) |

- Items with AI output by stage (s42): fertilisation 2 / 5 (PN count, tPNf), cleavage 10 / 13 (t2 … t9+, cc2·cc3, s2·s3, DC, RC), compaction 1 / 3 (tM), blastocyst 3 / 7 (tSB, tB, tEB), whole course 0 / 1 (MVS).
- Method (s43–s45): feature integration (16 features → 24 values per embryo, only data before the scoring time) → general function = gradient boosting trained on Clinic 2, scored at Day 3 (68 hpi) and Day 4 (92 hpi), output 0–1 with reference range and features pushing the score; adapting = keep the general trees and add trees learned on each clinic (custom function), used only when clearly better.
- Results (s46–s47): AUROC general function, cross-validation / test: Day 3 0.789 / 0.734, Day 4 0.838 / **0.843**. Adapting (general → custom): Clinic 1 Day 3 0.696 → 0.704, Day 4 0.849 → 0.861; Clinic 3 Day 3 0.807 → 0.807, Day 4 0.828 → 0.849. Split by patient. Top-10 features (80.1 % of the influence of 24): tSB 14.4 %, tM 13.3 %, t6 10.7 %, t7 9.3 %, t9+ 8.4 %, cc2 7.4 %, t2 4.9 %, t8 4.1 %, t3 3.8 %, t5 3.7 %.
- Evaluation (s48): Day 4 better than Day 3 (morula / blastocyst milestones from AI07); Day 3 test small (13 patients). Limits: 3 clinics simulated from one; demo score, not score ① or ②.
- Foundation-model trial TabICLv2 (s49–s51; in-context learning with labelled embryos as context; fine-tuned on Clinic 2): AUROC custom function / TabICLv2 original / TabICLv2 fine-tuned — Clinic 1 Day 3 0.704 / 0.718 / 0.720, Day 4 0.861 / 0.864 / 0.892; Clinic 3 Day 3 0.807 / 0.823 / 0.838, Day 4 0.849 / 0.856 / 0.876. Fine-tuned best in all four; small test sets, so the differences are not certain; time / scale not compared.
- Next (s52): FUJINET — score ① with PGT-A labels, score ② with pregnancy / live-birth labels, add the 13 missing quantitative items and ICM / TE values and Day 5. ASTEC — PGT-A / pregnancy / live-birth results per embryo, data from two or more clinics, meta data to map the Day 0 (PN stage) and Day 1 (cleavage stage) data.

## 8. Q&A sheet — questions and status as of 2026/12/03 (not decisions)

- State on 2026/12/03: 7 questions, all asked by FUJINET on 2026/11/27, **none answered** (answer, answer date and confirmation columns empty).

| # | Module | Question (summary) |
|---|---|---|
| 1 | AI01 (PN) | Polar body vs PN: can a PB reach PN size, and can granules like NPB appear inside a PB? (FJS now separates them by size — PB smaller — and outline — PB less sharp; PB usually lies in the perivitelline space but may overlap the cytoplasm on timelapse) |
| 2 | AI01 (PN) | Vacuoles: is a new vacuole 7–15 h after insemination common; are most vacuoles in that window pre-existing or new; in which period / stage do new vacuoles appear most? |
| 3 | AI06 (Structure Embryo) | "Whole embryo" region of the request deck (`20260729_胚評価AI_開発依頼書_要件定義・基本設計`, s16): FUJINET reads it as the mask of all embryo structures except zona pellucida and perivitelline space — correct? Example images asked |
| 4 | AI07 (Stage Segmentation) | Blastocyst timing: is time counted from fertilisation (0 hpi) or another point, and which hpi range counts as a formed blastocyst? |
| 5 | AI09 (ICM/TE Grader) | ICM grading time: ASTEC said 110 h (meeting 20/03/2025), but embryos may be transferred earlier or not yet be blastocysts; FUJINET uses frames in a 3 h window — acceptable, or one representative frame (which time / rule)? |
| 6 | AI12 (Astec Embryo Score) | PGT-A score (正倍数性に近づくスコア): may aneuploid embryos, embryos not reaching blastocyst, and low-Gardner / arrested embryos all be negatives? |
| 7 | AI12 (Astec Embryo Score) | Name and meaning of 正倍数性に近づくスコア (ASTEC deck 2026/11/17, s63 「① 最終の出力」): is "Euploidy Score" right, and is it a degree of closeness to euploidy or the probability of being euploid? |

## Open points

- s12 says the report covers "5 AI cũ (AI01–AI04)", but AI01–AI04 are 4 models (4 old + 4 new = 8 / 12). Source kept as written.
- s21 says AI06 "giúp AI06 Head tăng" IoU / Dice; the table on s19 is the AI09 head with the AI06 backbone. Source kept.
- s20 sits in the AI06 section but shows the AI07 table of s28 (same numbers).
- s33 target "92 %" for AI09 is a FUJINET target; the slide notes a reference is still to be added.
- `QA-1203` sheet `Q&A状況のまとめ` counts 7 questions by module but shows 0 in every status column, and sheet `Summary` shows `#NAME?` in its formula column (file state on 2026/12/03); the per-question sheet is used here.
- AI12 (`A12-D` s1 / s5 = TR-1203 s39 / s43): the title slide names section 3 "Cách thực nghiệm", s5 calls it "3. Quy trình thực hiện".
- AI12 (`A12-D` s11 / s12 = TR-1203 s49 / s50): the context is "tập tham khảo của Clinic 2" on s11 and "tập train của Clinic 2" in the s12 note. Inference: both mean the training set used as context.
- AI12 (`A12-D` s9 = TR-1203 s47): "80.1 % of the influence of 24 feature" — elsewhere "16 features → 24 values"; the 10 listed shares add up to 80.0 % (rounding).
- AI12 (`A12-D` s10 = TR-1203 s48): the evaluation does not say for the general function which Day and which comparison it means beyond "test close to cross-validation at Day 4" (JP note G-01).
- AI12 (`A12-D` s11–s13 = TR-1203 s49–s51): it is not stated which model is the TabICLv2 original and how the fine-tuned edition was made beyond "fine-tuned on Clinic 2" (JP note G-02).
- AI12 (`A12-D` s7, s13): layout only — subtitle on the frame edge (s7), double space "TabICLv2  Fine-tuning" (s13).

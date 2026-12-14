---
type: reference
owner: AIIC
updated: 2026-12-10
sources: [doc:QA_ASTEC-AI-RD_20241002, doc:Dataset-Evaluation-AI03_20241008, doc:monthly-reports-20260508, doc:Model-Performance]
---
# Customer Q&A, dataset evaluation and monthly reports

Sources: QA = `QA_ASTEC-AI-RD_20241002.xlsx` (questions FJS → ASTEC, 2024-06-27 → 2024-10-02); DE = dataset evaluation AI03 (2024-10-08); MR-* = monthly reports of April 2026 (folder 2026-05-08: cell count, DC, MicroPN, PN, RC; `MR-D` and `MR-RCt` only header rows readable); MP = `Model Performance.xlsx` (no date, no unit). Embryo-level lists are not copied. Originals: [external documents register](../../shared/registers/external-documents.md).
## Summary

- 14 customer questions were logged from FJS to ASTEC between 2024-06-27 and 2024-10-02 (7 general, 2 AI01, 3 AI02, 2 AI03); 9 have an answer, 5 have none (QA - sheet "Q&Aの内容").
- Answers fixed the early scope: count cells only up to 8 (later work targets 12, see Conflicts), PN count must use the whole timelapse (core 7–19 h), AI01 approach B was chosen (QA - No 1, 3, 9).
- FJS proposed to ASTEC to add 100 more microPN timelapses to balance the rare sub-types (140 / 148 timelapses labelled, 18 sub-types) (QA - sheet "No14").
- The April 2026 monthly reports cover: data receipt and labelling for AI01 / AI02 / AI05 (MR-DC, MR-MP, MR-PN); AI01 test on 140 newly customer-labelled embryos and retraining Train-v1 (20/04/2026) (MR-PN); AI03 logic test on 135 wells, overall 93,26% (MR-DC); AI02 error analysis (MR-MP); cell-count checkpoints (MR-CC); AI04 logic accuracy 88,58% → 94,54% (MR-RC).
- Processing time per frame / per timelapse: FJS is lower than DNP in every row where both exist (MP - sheets "Frame", "Timelapse").

## Customer Q&A (QA)

Questioner and answerer columns are masked ([TÊN]); role only: FJS AI team asks, ASTEC / customer doctor answers.

| No | Date | Module | Question (short) | Answer / decision | Ref |
|---|---|---|---|---|---|
| 1 | 2024-06-27 | ASTEC-AI | Is it enough to distinguish 2, 4, 6, 8 cells (no need to count 16)? | Need to recognise up to 8 cells. Note: Dataset Evaluation sheet ⑤ writes 1PN, 2PN, 4PN… but 1cell, 2cell, 4cell… is correct | QA - No 1 |
| 2 | 2024-06-27 | ASTEC-AI | PN count only increases during fertilisation, never decreases? | Yes: 1 → 2 → 3; 3 is abnormal | QA - No 2 |
| 3 | 2024-06-27 | ASTEC-AI | Is it reasonable to fix the PN count at 16 h? Can PN dissolve before cell division after 16 h? | PN can also disappear before 16 h, so point 1 is not right: fix the PN count from the whole timelapse. Timelapse 0 h → 22 h, core 7 h → 19 h; keep timelapse 7 h → 19 h | QA - No 3 |
| 4 | 2024-06-27 | ASTEC-AI | Meaning of columns "PN検出" and "pn" in the customer's 2023 PN evaluation Excel | "PN検出" = what the previous company did, reference only; "pn" = embryologist's evaluation, the data to use. Notes: Deg = broken; Multi = divided into 6 or more; 分割 = division phenomenon | QA - No 4 |
| 5 | 2024-06-27 | ASTEC-AI | Is there a test data set per model (AI01 first)? | Only part of the data exists; another part to be brought to VN the next week; split train / test from what is received | QA - No 5 |
| 6 | 2024-06-27 | ASTEC-AI | Earliest / latest PN appearance time; time range 1PN → 2PN → 3PN? | Appearance: shortest 4 h, longest 18 h. No information on the 1PN → 2PN → 3PN range | QA - No 6 |
| 7 | 2024-06-27 | ASTEC-AI | Is the AI core in the TL3 source code usable? | FJS sends the information in the source so ASTEC can confirm with the former partner | QA - No 7 |
| 8 | 2024-09-11 | AI02 | Can a 3PN embryo (or 4PN, 5PN, MultiPN) have 2 or more microPN? | Cannot say no, but the doctor has never seen it | QA - No 8 |
| 9 | 2024-09-11 | AI01 | Method A (predict only at 7–19 h, 90% accuracy, unstable graph outside 7–19 h) or method B (predict over the whole timelapse, much more labelling)? | Method B; see also the output layout under block 3 | QA - No 9 |
| 10 | 2024-10-02 | AI01 | TL4 data sent on 19/09 has no Excel describing wells and PN counts like TL3; can it be provided? | No answer recorded | QA - No 10 |
| 11 | 2024-10-02 | AI03 | Doctors to confirm FJS's description of the DC business rule | No answer recorded | QA - No 11 |
| 12 | 2024-10-02 | AI03 | Old TL3 code detects at most DC1 / DC2; is DC3 needed? | No answer recorded | QA - No 12 |
| 13 | 2024-10-02 | AI02 | Well diameter on ASTEC's website is 280 µm; are the supplied images from such wells? | No answer recorded | QA - No 13 |
| 14 | 2024-10-02 | AI02 | Request for 100 more microPN timelapses (training / evaluation) | No answer recorded | QA - No 14 |

- FJS's DC rule in sheet "No11,12": DC1 / DC2 / DC3 are defined for cell cycle 2 / 3 / 4 by a time limit of "less than 5 hours" (the condition text is cut in the extract: see original) (QA - sheet "No11,12").
- Sheet "Q&A状況のまとめ" shows 0 answered for every module although 9 answers exist, and AI01 = 0 questions although 2 exist; sheet "Summary" holds broken formulas (#NAME?) (QA - summary sheets).

### microPN data request (QA - sheet "No14")

| Item | Value | Ref |
|---|---|---|
| MicroPN timelapses available | 140 / 148 | QA - No14 |
| MicroPN sub-types in the data | 18 | QA - No14 |
| Largest sub-types | micro 84; micro halo 17; micro vesicle 16; micro CLCG 13 (the others 1–3 each) | QA - No14 |
| Option 1 | Keep only the frequent sub-types; risk: rare real cases not handled | QA - No14 |
| Option 2 | Add 100 timelapses spread over the rare sub-types; risk: more complex model, learning scattered | QA - No14 |
| FJS proposal to ASTEC | Option 2 | QA - No14 |

## Dataset evaluation (DE)

- Purpose: FJS analysis of ASTEC data for AI01 "①PN" and AI02 "②Micro PN" (DE - sheets "①PN", "②Micro PN").
- ①PN requirement: classify 4 PN types — 0PN (0PN, DegPN, 分割), 1PN, 2PN, Multi (3PN, 4PN, 5PN, Multi-PN); input = a stack of 11 images; output = which of the 4 states (DE - sheet "①PN").
- Data provided (sequence counts in the ASTEC Excel) (DE - sheets "Datasets-EDA", "①PN"):

| Set | 0PN | 1PN | 2PN | 3PN | 4PN | 5PN | MultiPN | DegPN | 分割 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2021 Part 1 | 0 | 0 | 27 | 0 | 0 | 0 | 0 | 0 | 0 | 27 |
| 2021 Part 3 | 379 | 461 | 5849 | 421 | 58 | 18 | 62 | 549 | 41 | 7838 |
| 2022 Part 3 | 277 | 294 | 3718 | 258 | 54 | 22 | 41 | 363 | 13 | 5040 |
| 2023 Part 1 (with images) | 163 | 161 | 1596 | 177 | 45 | 11 | 58 | 166 | 10 | 2387 |
| 2023 Part 2 | 279 | 225 | 2878 | 289 | 52 | 14 | 37 | 313 | 23 | 4110 |
| 2023 total (Excel) | 442 | 386 | 4474 | 466 | 97 | 25 | 95 | 479 | 33 | 6497 |

- By year (2021 / 2022 / 2023): 7865 / 5040 / 6497. By part (1 / 2 / 3): 2414 / 4110 / 12878. Grand total 19402 timelapses (DE - sheet "Datasets-EDA"). The 2021 Part 1 set: 27 embryos, 2 patients, all 2PN, 27 × 11 = 297 images (DE - sheet "①PN").
- 2023 Part 1: the Excel lists 6497 sequences but only 2387 have images after patient / dish ID mapping. Excel vs available: 0PN 442 vs 163, 1PN 386 vs 161, 2PN 4474 vs 1596, 3PN 466 vs 177, 4PN 97 vs 45, 5PN 25 vs 11, MultiPN 95 vs 58, DegPN 479 vs 166, division 33 vs 10 (DE - sheet "①PN").
- Required: 420 sequences per class × 9 classes = 3780, ~330 images per sequence. Missing per class (0PN … 分割): -678 / -721 / -13648 / -725 / 211 / 355 / 222 / -971 / 333 (negative = surplus). Class share 2023: 0PN 7%, 1PN 6%, 2PN 69%, 3PN 7%, 4PN 1%, 5PN 0%, MultiPN 1%, DegPN 7%, 分割 1% (DE - sheet "①PN").
- Decision of the meeting 08/07/2024: merge 0PN = 0PN + DegPN; 1PN; 2PN; Multi = 3PN + 4PN + 5PN + Multi-PN; 分割 listed separately (DE - sheet "①PN").
- Findings: 19402 timelapses far exceed the 3780 needed and class balance improved, but labels do not match the classes requested by the customer, so not all timelapses are usable. Priorities: TL4 data for accuracy tests (ASTEC aims at coreAI on TL4); ASTEC to label via the path FJS provided (DE - sheet "①PN").
- ②Micro PN requirement: detect small nucleoli inside non-standard 2PN cells; input = one image at one time; output = micro-PN position (DE - sheet "②Micro PN").
- Micro labels in comment column (micro / other / empty / total): 2023 71 / 3105 / 3321 / 6497; 2021 50 / 4082 / 3706 / 7838; 2022 35 / 2379 / 2626 / 5040. The 2021 set has no micro-PN information (DE - sheet "②Micro PN").
- Required 100 sequences (~330 images each, quotation of 19/06/2024); provided 156 micro timelapses (surplus 56); labels still missing, so not all usable (DE - sheet "②Micro PN").
- Labelling guide, 5 steps (tool URL masked): open project "MicroPN_1", pick a timelapse, choose label "MicroPN", click its position, move frame by frame until it disappears, Submit (DE - sheet "②Micro PN").

## April 2026 monthly reports (extract 20260508)

| Report | What it tracks | Values visible in extract | Ref |
|---|---|---|---|
| Data | AI01 Phase 3 Part 4 (batch 1, 2025/12/11): label counts per class, Excel vs available raw data | Total 2650 (Excel) vs 2299 available; 2PN 1883 vs 1597 | MR-D |
| Cells Counting | Sheet "Task-1": statistics are in the data report. Sheet "Task-2": accuracy per cell count for two checkpoints | table (2-B) | MR-CC |
| DC | Weekly summary 01–30/04/2026: new DC / RC data, AI05 inference, logic test, QA | Logic DC test on 135 wells: overall 93,26%; Normal recall 91,30%; DC1 100%; DC2 88,46% (2-C) | MR-DC - sheet "Tổng Kết Công việc 42026" |
| MicroPN | Weekly summary 01–30/04/2026: data unzip / statistics, AI02 error analysis on new and old data, retraining in two directions; "completed 90% of assigned work" | no accuracy value; findings in (2-E) | MR-MP - sheet "Tổng Kết Công việc 42026" |
| PN | Overview, weekly summary, test on new customer data, training and experiment tables (embryo lists not copied) | New data 140 embryos; training 3693 → 3726 (+33 MultiPN); test 461 (100 / 100 / 100 / 161); Train-v1 (20/04/2026) overall 88,3 (Max 0h→24h) (2-D) | MR-PN |
| RC (draft) | Error analysis of RC predictions and weekly task table 2026/06/05 (QA to customer: 18 embryos for the NORMAL label; logic fix for 38 embryos confused RC1 ↔ RC2); embryo-list sheets exist, not copied | none beyond tasks | MR-RCt |
| RC | Project timeline (goal +5–10% overall accuracy, Apr–Jun, end of Phase 3), data sets per phase, logic accuracy v1.0–v4.0 | Logic RC accuracy 88,58% → 91,32% → 93,36% → 94,54%, re-tested on the Phase 4 set of 214 embryos (2-F) | MR-RC |

- Technical problems logged in MR-PN: the pytorch / numpy build used by the application does not support RTX 50 series cards; public Windows wheels of causal-conv1d and mamba-ssm exist only for python3.10 + pytorch2.4 + cu124 (the version in use), not for sm101 / sm12 GPUs. Next step: re-package the libraries so the application can install them (MR-PN - sheet "Work Progress Log").
- Week 5 of April (MR-PN): support for environment issues (Triton Windows, Mamba, Flash-attention, CUDA Toolkit) (MR-PN - sheet "Tổng Kết Công việc 42026").

### April 2026 — details from the summary sheets (batch 3b)

#### April 2026 — AI05 cell-count accuracy (MR-CC - sheet "Task-2")

| Checkpoint | overall | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9+ |
|---|---|---|---|---|---|---|---|---|---|---|
| Best checkpoint (Mask2former, slices merged into the final mask) | 88,86 | 99,15 | 99,25 | 91,93 | 98,72 | 81,56 | 80,43 | 75,21 | 80,12 | 82,23 |
| Video-mask2former (attention per slice, one mask per slice) | 87,6 | 99,46 | 99,12 | 90,35 | 98,87 | 80,02 | 80,12 | 74,14 | 80,74 | 80,17 |

- Report assessment: accuracy drops a little but meets the customer's requirement of an output per slice (MR-CC - sheet "Task-2"). Statistics: in the data report (MR-CC - sheet "Task-1").

#### April 2026 — AI03 DC logic test (MR-DC)
- Schedule: week 1 (30/03–03/04) new DC / RC data received, labelling AI01 / AI02 / AI05; week 2 (06–10/04) processing and AI05 inference on 135 wells; week 3 (13–17/04) logic DC test on 135 wells; week 4 (20–23/04) error analysis and QA to ASTEC doctors; week 5 (27–29/04) waiting for ASTEC confirm (MR-DC - sheet "Tổng Kết Công việc 42026").
- Data 135 wells: Normal 69 / DC1 40 / DC2 26; full pipeline test, no doctor ground truth yet. Overall 93,26%; Normal recall 91,30% (4 → DC1, 2 → DC2); DC1 recall 100%; DC2 recall 88,46% (1 → Normal, 2 → DC1) (MR-DC - same sheet).

#### April 2026 — AI01 PN (MR-PN)
- Schedule: week 1 inference source of AI01 handed over; week 2 customer labels pre-processed, 140 wells inferred; week 3 test report; week 4 consolidated report, issue list, retrain Train-v1 (20/04/2026); week 5 environment support (MR-PN - sheet "Tổng Kết Công việc 42026").
- Test on new customer-labelled data: 140 embryos (88 and 52 under the source columns "1PN" and "MultiPN"); vs customer report of 12/3/2026 (Phase 3): Tổng 79,17%; cells as written 0,0 / 0,9167 / 0,0 / 66,67%; detail rows 88 → 2 / 81 / 5 / 0 and 52 → 0 / 0 / 11 / 41 (column labels inconsistent in the source; see OP) (MR-PN - sheet "Kết quả trên dữ liệu mới khách").
- Training data: before 3693 (0PN 2199 / 1PN 384 / 2PN 699 / MultiPN 411); after +33 new MultiPN: 3726 (MultiPN 444 = 411 + 33); test 461 (100 / 100 / 100 / 161) (MR-PN - sheets "Huấn huyện mô hình", "Tổng Kết Công việc 42026").
- Accuracy per logic / time window, VRAM 2,9 GB (MR-PN - sheet "Huấn huyện mô hình"):

| Run | Logic · window | 0PN | 1PN | 2PN | MultiPN | Overall |
|---|---|---|---|---|---|---|
| Customer report 12/3/2026 (Phase 3) | Max · 0h→24h | 93.97 | 86.9 | 97.67 | 72.63 | 87,79 |
| same | Mode · 15h→19h | 97.59 | 80.95 | 89.53 | 50.6 | 79.68 |
| same | Max · 15h→19h | 95.18 | 82.14 | 89.53 | 58.44 | 81.32 |
| same | Mode · 19h→24h | 98.79 | 100.0 | 91.86 | 73.37 | 91.0 |
| same | (ASTEC) Mode · 7h→19h | 98.79 | 73.8 | 95.34 | 52.59 | 80.13 |
| same | (ASTEC) Max · 19h→21h | 93.97 | 86.9 | 97.67 | 72.07 | 87.65 |
| Train-v1 (2026/04/20) | Max · 0h→24h | 91.56 | 86.9 | 93.02 | 80.51 | 88.3 |
| same | Mode · 15h→19h | 95.18 | 84.52 | 88.37 | 57.79 | 81.46 |
| same | Max · 15h→19h | 93.97 | 85.14 | 84.88 | 68.83 | 82.45 |
| same | Mode · 19h→24h | 98.79 | 100.0 | 82.58 | 79.87 | 90.3 |
| same | (ASTEC) Mode · 7h→19h | 97.59 | 79.76 | 93.02 | 52.59 | 80.74 |
| same | (ASTEC) Max · 19h→21h | 92.77 | 86.9 | 93.02 | 80.51 | 88.3 |

- Report conclusion: overall +0,6%; 2PN decreases, MultiPN increases strongly (MR-PN - sheet "Tổng Kết Công việc 42026").

#### April 2026 — AI02 MicroPN findings (MR-MP - sheet "Tổng Kết Công việc 42026")
- Data issues: no efficient download mechanism (solved); storage of the data machine insufficient (temporarily solved); old data partly lost by poor early moves (partly recovered); well information definitions incomplete; ASTEC labelling slower than plan and not matching the well Excel (reported). AI01 / AI02 phase 3 data unzipped in 2 batches; cell counting done for batch 2, batch 1 awaited.
- AI02 findings: real-world result dropped a lot; the model cannot recognise a micro PN overlapping a PN; it confuses micro PN with "cực thể" (polar bodies); logic too simple to generalise.
- Labelling cause noted: in phase 1 ASTEC labelled by a centre dot and the first Label Studio version did not distinguish slices; FJS re-labelled centre and radius from ASTEC labels, so labels differ from ground truth and are unstable. The proposal for a new labelling form is cut off in the extract.
- Week 5: two training directions — drop centre-only labels and retrain on segmentation ground truth only; try another model reusing phase 1 data. Training unfinished; AI02 labelling done and awaiting customer confirm.

#### April–June 2026 — AI04 RC (MR-RC)
- Project "improve AI04 accuracy", goal +5–10% overall accuracy, start 06/04/2026, plan April–June, end of Phase 3. Steps: data preparation (metadata, statistics done; Label Studio labelling MicroPN & TL4 not done); statistics and business reconciliation (customer rounds 1–4: Normal samples, RC1 / RC2, remaining Normal, FJS ground truth — rounds 1–2 awaiting reply, round 3 ready to send, round 4 not done); logic adjustment (item 2.1 done, others not done); pipeline check (Smooth module, classifier old vs new) (MR-RC - sheet "Lịch trình dự án").
- Data sets (MR-RC - sheet "Data"):

| Set | Total | Normal | RC1 | RC2 | Note |
|---|---|---|---|---|---|
| Phase 1–2, after processing | 303 | 72 | 109 | 122 | – |
| Phase 1–2, test (logic = full pipeline) | 151 | 60 | 47 | 44 | doctor-verified |
| Phase 2 supplement 2025/11/19 → 2026/01/23, test | 78 | 40 | 12 | 26 | from FJS review of the AI03 test set and the AI05 untrained set |
| Phase 3 Part 3 batch 2 (2026/02/18), before / after processing | 547 / 135 | 339 / 92 | 107 / 16 | 101 / 27 | numpy images, no ground truth |
| Phase 3 (report 2025/11/18 → 2026/03/12), test | 229 | 100 | 59 | 70 | – |
| Phase 4 (2026/04 → 2026/06), test | 214 | 100 | 59 | 55 | Phase 3 set; RC2 -15 samples pending ASTEC confirm |

- Logic RC accuracy: v1.0 88,58% → v2.0 91,32% (2025-11-18) → v3.0 93,36% (2026-02-13) → v4.0 94,54% (2026-05-26); "re-tested on the Phase 4 test set" (MR-RC - sheet "Độ chính xác"). The v1.0 date is "…" in the source.
- Same sheet, "Mô hình AI05" rows, per RC logic v1.0 → v4.0: AI05 v2.0 DinoV2 + Mask2Former (25/05/2025), cell counting 82,25%: 56.50% / 81.48% / 82.96% / 86.44%; AI05 v5.0 (12/01/2026), cell counting 86.93%: 75.2% / 0.76 / 76.6% (three values; alignment unclear) (MR-RC - sheet "Độ chính xác").

## DNP vs FJS processing time (MP)

No unit and no date are given in the file.

| Level | Function | DNP | FJS | Ref |
|---|---|---|---|---|
| Frame | EmbryoDetection | 41,5 | 4,7 | MP - Frame |
| Frame | PNAnalysis | 14,2 | 4,6 | MP - Frame |
| Frame | MicroPNAnalysis | N/A | 2,3 | MP - Frame |
| Frame | EarlyAnalysis | 6,7 | 2,5 | MP - Frame |
| Timelapse | FullAnalysis | 27,8 | 1,47 | MP - Timelapse |

- DNP = the existing DNP / Life Whisperer implementation (owned by ASTEC per the PL-BrSE); it has no MicroPN function (N/A).

## Conflicts

- ⚠️ Cells to count: up to 8 (QA - No 1, 2024-06-27) vs target 80% overall over 1–12 cells ([targets-vs-present](targets-vs-present.md)) and a table up to 9+ (MR-CC). Time order suggests the 2024 answer was superseded (see Open points).
- ⚠️ AI01 approach: Q9 answer is method B (whole timelapse), while later reports use the "Max / Mode" selected-time logic (15 h → 19 h, 19 h → 21 h, 7 h → 19 h) (QA - No 9; [ai01-pn](models/ai01-pn.md)).
- ⚠️ "Best checkpoint" per-cell values (3 cells 91,93; 5 cells 81,56; 9+ 82,23) equal v6.0 in [timeline](timeline/README.md) (P3-R slides 65–66: overall 87,60%), but MR-CC gives that checkpoint overall 88,86 and "Video-mask2former" overall 87,6 (MR-CC - sheet "Task-2"). [ai05-cell-count](models/ai05-cell-count.md): 82,25% (phase 1~2) / 85,72% (phase 3). Not resolved.
- ⚠️ Phase 4 test set: MR-RC 214 embryos (100 / 59 / 55) (MR-RC - "Data") vs [ai04-reverse-cleavage](models/ai04-reverse-cleavage.md) line 69 "Phase 4 total (same 229 embryos)" 229 (100 / 70 / 59). The old page text "151" is the Phase 1–2 test set, not Phase 4. Metric 94,54% (v4.0) vs 95,36% (v3.1, 229 set) of the same page: different sets.
- ⚠️ MR-DC overall 93,26% vs (63 + 40 + 23) / 135 = 93,33% recomputed from the stated recalls; both as written (MR-DC).
- ⚠️ AI01 training embryos 3693 ([ai01-pn](models/ai01-pn.md) line 86) vs 3726 after +33 MultiPN (MR-PN - "Huấn huyện mô hình"). Train-v1 overall 88,3 vs v4.0 88,32% (P4) / 87,79% (P3) in [ai01-pn](models/ai01-pn.md); the report's "+0,6%" is not reproducible from 87,79 and 88,3 (+0,51).
- ⚠️ version date v4.0 "2026-05-26" in MR-RC is later than the report folder date 08/05/2026 (MR-RC - "Độ chính xác").
- ⚠️ AI01 Phase 3 Part 4 batch 1: Excel total 2650 vs available raw data 2299 (2PN 1883 vs 1597) (MR-D); [timeline](timeline/README.md) quotes 2148 embryos with 2PN 1597 for batch 1.

## Open points
- Q&A rows 10–14 (TL4 description Excel, DC rule confirmation, DC3, well diameter 280 µm, 100 extra microPN timelapses) have no answer in this file; answers may exist in other documents (QA).
- Whether the 2024 "up to 8 cells" answer (QA - No 1) was formally replaced by the 12-cell target. Inference (medium): replaced, because later reports train up to 12 cells.
- Unit of the DNP / FJS processing times in "Model Performance.xlsx" (seconds? per frame / per timelapse?) and the test machine; not in the file (MP).
- Model and test set behind the 88,86 cell-count checkpoint in MR-CC (04/2026).
- MR-PN "Kết quả trên dữ liệu mới khách": column labels of the 140-embryo row and the confusion rows are inconsistent; true class counts unclear.
- AI04 v4.0 date 2026-05-26 in MR-RC is after the report folder date 08/05/2026: planned date or typo?
- Meaning of "分割" / "Sự phân chia" in DE and whether it is outside the 4 PN classes (DE - "①PN").
- DE row "Tỉ lệ … 2021" shows values (1707, 21763, …) that look like counts, not percentages (DE - "①PN"); not used.
- MR-MP week 4 proposal for a new MicroPN label form is cut off; read the original if needed.
- Sheet name of the RTX 50 / mamba-ssm bullet (line 80) is "Work Progress Log" on the page but "Work Process Log" in the MR-PN overview; check the original.
- MR-D and MR-RCt remain header-only extracts; embryo lists (MR-PN, MR-RCt) are not for the KB.

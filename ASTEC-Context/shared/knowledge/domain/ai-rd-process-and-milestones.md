---
type: explanation
owner: AIIC
updated: 2026-12-10
sources: [doc:20251118_Quytrinhlamviec#slides-3-10, doc:VN-Astec-Milestone-2026-07#p2-14, doc:meeting-prep-notes-20260717, doc:VN_ASTEC-AI-RD_SlidePlan_20260313, doc:Present&Target-ASTEC-Overview_20250212]
---
# AI R&D process and milestones

How FJS builds the AI models for ASTEC, the milestones from 2024-06 to 2026-07, and the notes prepared for the meeting of 2026-07-17. All sources are AIIC documents ([external documents](../../registers/external-documents.md)):

| Short | Document |
|---|---|
| WF-S | `20251118_Quytrinhlamviec.pptx`: FJS working process for building AI models (11 slides) |
| MS-P | `VN-Astec-Milestone-2026-07.pdf`: main schedule and overview (15 pages; facility names masked as `[CƠ SỞ]`) |
| MT-D | Preparation notes for the meeting planned on 2026-07-17 |
| SP-X | `VN_ASTEC-AI-RD_SlidePlan_20260313.xlsx`: slide and data plan (headers only readable) |
| PT | `Present&Target-ASTEC-Overview_20250212.xlsx`, sheet "Tổng kết & Công việc" (status of 2025-03-21 to 2025-03-25) |

## Summary

- FJS builds the AI models through a pipeline: data management → labelling → processing workflow → model building → deployment (WF-S, slides 3–4).
- The five AI models (AI01 PN, AI02 MicroPN, AI03 DC, AI04 RC, AI05 cell count) were developed in four phases from 2024-06 to 2026-07 (MS-P, p. 4).
- The meeting of 2026-07-17 reported Phase 4, then discussed a pregnancy-outcome score, animal-embryo data, app scope and AutoFocus (MT-D). Its outcome is M2 in the [meetings register](../../registers/meetings/2026-astec-fjs-asdlc.md). The notes below are the view before the meeting.

## 1. Working process (FJS side)

| Main job | Explanation | Ref |
|---|---|---|
| Data management | Copy, manage and structure the ASTEC data folders by version | WF-S, slide 4 |
| Labelling | Labelling and storage of ASTEC and FJS labels | WF-S, slide 4 |
| Model-building workflow | The whole process of data processing, analysis and model building | WF-S, slide 4 |
| Data-processing workflow | The flow of data processing and analysis | WF-S, slide 4 |
| Model building | Build and validate the proposed models | WF-S, slide 4 |
| Deployment pipeline | Package, test and deploy the model | WF-S, slide 4 |

**Model building** (WF-S, slide 7): study candidate architectures for the ASTEC problem and implement them; evaluate the candidates and choose the one with the best metrics on ASTEC's test set. Input: train and test data. Output: the best candidate and its metrics for reporting.

**Deployment** (WF-S, slide 10):

| Task | Explanation |
|---|---|
| Packaging | Package the chosen model in a portable form such as ONNX |
| Testing | Test the packaged model. Accuracy must not drift during packaging |
| Deployment | Deploy the model to the application |
| Monitoring | Display and store the deployed version |

## 2. Milestones 2024-06 → 2026-07

### 2.1 Overview (MS-P)

- Contents: system architecture (TL3/TL4, NAS, AI Engine, Viewer); AI model R&D (baseline → better accuracy → operation tuning → real feedback); application development (Image Intelligence Engine, Life Whisperer); future direction (p. 2).
- Architecture blocks: TL3 (CCM iBIS) and TL4 (CCM Chronos), NAS, ASTEC Image Intelligence (Viewer, Engine, Transfer), Life Whisperer (API, EMR), FJS AI models, Oocyte Image Intelligence, licence server, demo app with feedback, labelling tool. The parts AIIC is responsible for are marked red in the original diagram (p. 3).
- AI pipeline: time-lapse image (TL3/TL4) → pre-processing → AI models (PN, MicroPN, DC, RC, cell count) → logic (rules, temporal logic, smoothing module) → results in Image Intelligence → clinic feedback → training (p. 5).

### 2.2 Phases (MS-P, p. 4)

| Phase | Period | Content |
|---|---|---|
| Phase 1 | 2024-06 – 2025-03 | AI models PN, MicroPN, DC, RC, cell count; benchmark and demo app |
| Phase 2 | 2025-03 – 2025-11 | More data, better accuracy |
| Phase 3 | 2025-11 – 2026-03 | Lower VRAM, larger train / test sets, more stable DC / RC pipeline; new model in Image Intelligence |
| Phase 4 | 2026-03 – 2026-07 | Adjustment to real feedback, hard cases added |

### 2.3 Headline results per model (MS-P)

| Model | Phase 1 | Phase 2 | Phase 3 | Phase 4 | Ref |
|---|---|---|---|---|---|
| AI01 PN | baseline; 183 TL "Mode 0→24h" 86.68 %, 250 TL 83.88 % | v1.0 83.88 % → v2.0 91.54 % → v3.0 91.78 % | test 461 TL; overall 85.11 % → 87.79 %; VRAM ~10 GB → ~5.6 GB per 96 frames | 1PN / MultiPN added, v5.0; 461 TL; Max 0→24h 88.32 % → 89.13 %; Mode 19→24h 89.99 % → 91.54 % | p. 6 |
| AI02 MicroPN | classification 86.43 % | instance segmentation 89.26 % | instance segmentation + DINO 91.08 % | multi-state: 80.36 % → 87.65 % on new test data | p. 7 |
| AI03 DC | baseline (cell count + logic) | + smoothing module, F-DC v2.0: 87.35 % | refined rules, 553 embryos: 90.27 % → 91.05 % | F-DC v5.0, 128 new embryos: 96.87 % → 98.43 % | p. 9 |
| AI04 RC | baseline | + smoothing module: 80 % | refined rules, 229 embryos: 80.5 % → 82.02 % | F-RC v5.0 (229 embryos): 80.53 % → 85.29 % | p. 10 |
| AI05 cell count | baseline 1 → 9+: 78.2 % | 82.25 % → 84.71 % → 85.72 % | 85.72 % → 87.60 % | v5.0: 87.60 % → 88.20 % (3,599 training frames, 429 test embryos) | p. 8 |

- AI01 Phase 4: 1PN / MultiPN data helps especially at 15–19 h. MultiPN and hard PN cases still need data confirmed by ASTEC / the clinic (p. 6).
- AI02: ASTEC added MicroPN data on 2026-03-02, used as the new test set. FJS-labelled data (320 embryos) still needs ASTEC / clinic confirmation (p. 7).
- AI05: FJS asks the clinic for more data of the 7-cell and 9+-cell classes (about 120 cells). AI05 is the base of the DC / RC pipeline (p. 8).
- AI03 / AI04 depend strongly on cell counting (AI05). A doctor's help is needed to check label versus judgement differences. RC1 recognition improved, RC2 not yet (p. 9–10).

### 2.4 Applications in the same period (MS-P, p. 11–13)

| Application | Work listed |
|---|---|
| Image Intelligence Engine | New AI pipeline; TL4 Pod with 15 wells; handling when the slice count is not 11; stabilisation |
| Image Intelligence Viewer | AI results and annotations (manual annotation wins over the AI result); detailed error log, re-analysis, temporary file clean-up; unstable or full NAS |
| Image Transfer | Upload images and feedback to AWS when treatment is complete; feedback data to improve the AI |
| TL4 application | XYZ motor / stage control module; OpenCV image processing (AutoFocus, AutoSearch) |
| Labelling tool | Support for clinic labelling; polygon and ellipse labels |
| Demo app | Upload and review AI results; feedback; faster image loading |
| Astec Oocyte Intelligence | Separate oocyte analysis app: licence, login, patient management, analysis, view and export, API to Image Intelligence (not classified as a project item yet) |
| Life Whisperer web app | Logo, UI text, multiple languages; clinic prepaid purchase; tax calculation; distributor; test, staging and production environments (not classified as a project item yet) |

### 2.5 Future direction (MS-P, p. 14)

- Continue: TL4 AI AutoSearch (more stable well and embryo detection, less dependence on OpenCV rules, strongly shifted wells); TL4 AI AutoFocus (AI judges the center slice as doctors do, better Z suggestion, fewer and shorter AutoFocus runs); higher accuracy and lighter models; Image Intelligence maintenance, UI, installer.
- Proposed: AI research for other fields (beyond human embryos); TL4 motor module; a trial of a new AutoFocus pattern.

## 3. Slide plan 2026-03 (SP-X)

A weekly Gantt grid for AI01–AI05 from 2026-01-01 to 2026-03-31, and a data plan per project from March to November. Only headers are readable in the text extract: see the original.

## 4. Preparation notes for the meeting of 2026-07-17 (MT-D)

| Topic | Content |
|---|---|
| ASTEC direction | ASTEC re-assesses TL3/TL4 competitiveness against competitors and wants faster upgrades while clinics renew equipment: more TL3/TL4 features, EMR link, cloud, faster software updates |
| AI report | Phase 4 results of the five models; more gain possible with more good data and full doctor feedback; release and integration plan into TL3/TL4 so doctors keep testing |
| Next AI direction | ASTEC wants FJS to study a score for pregnancy / no pregnancy: not from a single image (as Life Whisperer genetics / viability) but from time-lapse data, combining the five AI outputs |
| FJS to prepare | Technical method, input data, use of the five AI results, evaluation method, plan, scope and conditions. ASTEC asks for a plan clear enough to limit later changes |
| Animal-embryo data | Bovine and mouse data to test in the TL4 pipeline, record AI results, export to Excel or label files. Long term: a separate app for animal and university research |
| Applications | Scope not yet defined by ASTEC |
| AutoFocus | Mentioned, not an official requirement, low priority. FJS may prepare an evaluation, options, plan and rough quotation |

## 5. Work status of March 2025 (PT)

Status at 2025-03-21. Owners are masked in the source.

| Domain | Work | Status |
|---|---|---|
| AI02 | Process the new MicroPN data from the customer; prepare the cropped data set | done (2025-03-27) |
| AI04 | Re-run the RC logic with the new model of 2025-03-20 (82.25 %, about +3 % on RC2) | done |
| AI05 | Confusion matrix of the new model; deliver the model to the demo app | done |
| AI05 | Hidden Markov model to smooth the jumpy cell-count chart | not started |
| Labelling tool | Narrow the label projects (too many projects hinder the customer) | not started |
| AI01 (future) | Process the 300 PN labelled by the customer; fine-tune and evaluate | not started |
| AI02 (future) | MicroPN from classification to object detection; retrain on old + new data | in progress |
| AI05 (future) | Improve cells 3, 5–9+ while keeping DC / RC accuracy; customer labels the unconfirmed TL | partly done |
| ICM (future) | ICM definition, ICM in DNP, ICM in the Life Whisperer model, DNP–LW comparison | mostly done |
| Hand-over | NAS data structure, data preparation code, embryo detection model handed to the receiving team | done (2025-03-27 to 2025-04-07) |

## Conflicts

- AI03 Phase 4: "F-DC v5.0" (MS-P) against F-DC v4.1 for the same 128-embryo result in the Phase 4 report. Same values, different version label.
- AI04 Phase 4: "F-RC v5.0" 80.53 % → 85.29 % (MS-P) against F-RC v4.0 80.53 % → 86.42 % (Phase 4 report). Version label and final value differ.
- AI05 Phase 4: "v5.0" 87.60 % → 88.20 % (MS-P) against v6.0 → v7.0 (Phase 4 report). Same values, different labels.
- AI01 metric: "Mode 0→24h" for 86.68 % / 83.88 % (MS-P) against "Max 0h→24h" (full report 2025-03). Same numbers, different name.
- Inference (medium): the "v5.0" labels in MS-P may be an overall Phase 4 release number rather than per-model versions.

## Open points

- The phase boundaries in MS-P (2025-03, 2025-11, 2026-03) differ from the report windows of the phase reports (for example Phase 2: 2025-03-12 → 2025-11-17). Same boundaries or not?
- SP-X holds only headers: the weekly plan per model is not readable.
- MS-P asks the clinic for about 120 cells of the 7-cell / 9+-cell classes. Who supplies them is not stated.
- The status of the PT future items after 2025-04 is not recorded.

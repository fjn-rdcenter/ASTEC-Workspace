---
owner: quan-nm2
updated: 2026-12-15
---
# External documents

Catalogue of the source documents behind this context. The files stay in the project document store. This context keeps only their summaries. Source code trees, task outputs and OpenProject exports are not listed.

**Authority**:
- `customer-old-design`: Pulstec or ASTEC designs of the earlier software. Background and terminology only. The delivered software wins.
- `customer-current`: current ASTEC answers and lists.
- `vendor`: hardware and tool makers.
- `AIIC`, `Khối 3`, `FJS`: written by FJS.
- `not stated`: the old KB does not say who wrote it.

"Date" is the date in the document, or in its file or folder name when the document has none.

## Project-wide

| Document | Date | Authority | Used for |
|---|---|---|---|
| ASTEC answer to the FJS sheet 「AI 活用方針」 (mail, Japanese) | received 2026-11-03 | customer-current | [ai-policy.md](../rules/ai-policy.md). The original text is the authority |
| Proposal `20261020_FUJINET_AI駆動開発提案_v1` (p.21 data classes, p.32 checklist) | 2026-10-20 | FJS | Referenced by the AI policy. Not in the old KB |
| `ASTEC_TL4_Translation_Knowledge.md` (translation knowledge file, made with another AI) | 2026-11-26 (received) | FJS | Secondary source for [communication.md](../rules/communication.md) and the glossary |
| `JP_20250721_Report_AI.pptx`, `JP_ASTEC_AI_RD_Summary_20250717.pptx` (interpreter's JP editions) | 2025-07 | FJS (interpreter) | Translation style and terms |
| `JP_Application_20261127_v2_phiendich.pptx` (interpreter-revised, 16 slides) | 2026-12-01 (received) | FJS (interpreter) | Translation style and terms |
| `Technical-reports_20261203.pptx` (interpreter's JP edition, 53 slides) | 2026-12-02 (received) | FJS (interpreter) | Translation style and terms |
| AI R&D work process slides `20251118_Quytrinhlamviec.pptx` | 2025-11-18 | AIIC | AI R&D process and milestones |
| Milestone report `VN-Astec-Milestone-2026-07.pdf` | 2026-07 | AIIC | AI R&D process and milestones |
| Preparation notes for the meeting of 2026-07-17 (docx) | before 2026-07-17 | AIIC | Meeting preparation |
| `Cấu hình máy lập trình.pdf` (development PC configuration of 5 products, Japanese labels) | not stated (received 2026-11-18) | not stated | [dev-pc-config.md](../knowledge/external-docs/dev-pc-config.md) |
| Slide plan `VN_ASTEC-AI-RD_SlidePlan_20260313.xlsx` (headers only) | 2026-03-13 | AIIC | AI R&D process |
| `Present&Target-ASTEC-Overview_20250212.xlsx` (summary and model sheets) | 2025-03 to 2026-03 | AIIC | Targets versus present results |
| Development PC configuration (PDF, versions only) | not stated | not stated | Development environment |
| `VN_ASTEC-FJS-*_meeting-summaries_2026.txt` (FJS note-taker summaries M1–M8) | 2026 | FJS | [meetings](meetings/README.md) |
| Customer mails and documents of 2026-06-01 to 2026-11-23 | 2026 | customer-current | [customer-requests](customer-requests/README.md). Listed per batch there |

## TL4

| Document | Date | Authority | Note |
|---|---|---|---|
| MD09-DS61001M-3 アーキテクチャ仕様書 | 2025-10-22 | customer-old-design | Architecture (DS610) |
| MD09-DS65101M-4 設計仕様書（ソフトウェア 撮影部-画面） | 2025-10-22 | customer-old-design | Screens (DS651). Passcodes masked |
| MD09-DS65101M-5 設計仕様書（ソフトウェア 撮影部-画面） | 2026-02-10 | customer-old-design | Revision of DS651 |
| MD09-DS65201M-3 設計仕様書（ソフトウェア 撮影部-制御） | 2025-10-22 | customer-old-design | Control (DS652) |
| MD09-DS65201M-4 設計仕様書（ソフトウェア 撮影部-制御） | 2026-02-09 | customer-old-design | Revision of DS652 |
| MD09-DS65301M-3 設計仕様書（ソフトウェア 培養部-A） | 2025-10-07 | customer-old-design | Culture part firmware (DS653). 📌 P9 |
| MD09-DE63001M-2 / DE63002M-1 / DE63003M-1 設計仕様書（ハードウェア 培養コントローラー A / B / C 基板） | 2025-10-07 / 2023-12-25 / 2024-04-04 | customer-old-design | Culture boards. 📌 P9. A VN translation of DE63001M-2 exists |
| MD09-DSD0011M-0 培養A基板 ファーム補足資料 | 2025-12-10 | customer-old-design | Board A firmware parameters. 📌 P9 |
| TL4-GCRS_6 | 2026-04-08 | customer-old-design | Screen requirements. Passcodes masked |
| 《TL-4》システム要求仕様書 (TD210209R03) | 2025-04-14 | customer-old-design | System requirements |
| TL-4 システム要求仕様更新内容 | 2025-04-15 | customer-old-design | Requirement updates (HW Ver1) |
| 《TL-4》通信要求仕様書 (TD210214R01) | 2022-06-30 | customer-old-design | Communication requirements |
| 20251127_TL-4 設定ファイル | 2025-11-27 | customer-old-design | Settings file description |
| 別紙03 CCM-CHRONOS 定義及びデータベース一覧 | 2026-08-26 | customer-current | Parameters and database list. NAS IP masked |
| CCM-CHRONOS 初期パラメーター設定資料_260220 | 2026-02-20 | customer-current | Shipping parameter values. Passwords, IPs masked |
| ASTEC Q&A on motor operation and units (docx) | 2026-05-20 | customer-current | Stage units and travel |
| AP15-04-R04 ソフトウェア開発管理手順書 全面改訂3 | 2025-07-18 (PDF) | customer-old-design | ASTEC software development procedure |
| 暫定版 MD09-xxxxxxx-9A03-G-0 TL-4 PCユニット 調整手順書 | 2024-12-13 | customer-old-design | PC unit adjustment. Accounts, passwords, hosts masked |
| TL-4本体 初期設定手順書, TL-4ステージ 初期設定手順書, セットアップ手順書 | 2025-08-06 | customer-old-design | Legacy setup. Passwords masked |
| ソフトウェアドキュメント トレース (2 PDF) | not stated | customer-old-design | Traceability |
| CHRONOS取説 | 2026-07-29 | customer-old-design | Operator manual |
| CHRONOS輸送関連 (2 xlsx) | 2026-08-18 | customer-old-design | Transport and gas cylinders |
| Slice spacing documents ("Docs - TL4 - Khoảng cách slice", 2 xlsx) | 2026-05-19 / 2026-05-28 (file dates) | not stated | Slice imaging |
| Embryo Pod / Grid dish dimensions (manual, Confidential) | manual 2025.11, drawing rev 2025-07-01 | not stated | Dish dimensions |
| アステック様代替 Z1 Tower G9 4060 構成 | not stated | not stated | Replacement PC configurations |
| VN_TL-4_TimeLapse の環境構築手順 | 2026-02-25 | not stated | Old environment setup. ⚠️ Installs GitHub Copilot, which is not used |
| VN-TL4_ThietKeMotorXYZ_20260505 | 2026-05-05 | AIIC | Old Excel design of the XYZ motor |
| VN-TL4_XuLyHinhAnh_20260505 | 2026-05-05 | AIIC | Old Excel design of image processing |
| TL4 coding standard ACS-CPP v1.0 | 2026-10-30 | FJS | Coding rules (MISRA cited by number) |
| HM-60262E (Oriental Motor AZ driver manual, English, 484 p.) | edition 2014 (copy of 2026-11-02) | vendor | Main manual for the stage |
| HM-60423J (edition HM-60423-6), HM-60423J-3 (edition HM-60423-3, 64 p.), HM-60252J (edition HM-60252-13, Japanese 機能編, 508 p.), V-209 (edition V-209-4, catalogue) | editions: HM-60423-6 2025-03, HM-60423-3 2022-04, HM-60252-13 2022-06, V-209-4 2022-09 (files received 2026-02 to 2026-05) | vendor | Motor drivers |
| AZ series: origin preset method, VCS08 USB–RS-485 module (leaflet) | VCS08 leaflet 2023-02 (files received 2026-05-12) | vendor | Motor setup |
| MEXE02 manuals HM-60130J (edition HM-60130-7, Ver.3), HM-60378J (Ver.4) | received 2026-05-12 | vendor | Motor support software |
| STC-BxS500xx spec manuals (21S012 EN, 20S103 JP), outline drawing | 2022 / 2023 | vendor | Sentech GigE camera |
| COGNEX VisionPro driver installation ver1.0 | 2026-11-16 (received) | vendor | Camera driver |
| 21S001-03 USB Camera Start-up Guide | edition 2022-09-20 (received 2026-11-16) | vendor | Camera. Unlock password masked |
| aaeonEAPI v1.10 | not stated | vendor | Board PC API |
| GT-1Pass 解説 | 2023-10-31 | vendor | Third-party tool guide |

Excluded on purpose: the SD830 documents (MD14-DS61002M-1, MD14-DS65301M-0) describe another incubator, not TL4 (PL-BrSE, 2026-11-03 and 2026-11-14).

## Image Intelligence

| Document | Date | Authority | Note |
|---|---|---|---|
| AstecImageIntelligence の改修仕様 | 2026-01-14 | customer-old-design | Revision proposal. 5 embedded images not opened |
| Application development report `VI-ASTEC-ApplicationDevelopementReport.pptx` | 2026-03-12 | AIIC | Application development |
| `20251027_Report.pptx` (61-slide edition, slides 44–61) | 2025-10-27 | AIIC | Application development |
| Viewer installation guide (`Install_guide.txt`) | not stated (received 2026-11-18) | not stated | Old Viewer build-PC setup: [viewer-install-guide-old.md](../../image-intelligence/knowledge/external-docs/viewer-install-guide-old.md). Server address masked |
| Viewer handover document (`Handover Document.docx`) | not stated | not stated | Sample values in screenshots not copied |
| ASTEC License Server: basic design, database design, user guide, user-management manual | 2024-04 to 2025-12 | not stated | Old licence server. E-mails, names, URL not copied |
| Feedback demo set (3 mp4, 3 png, 1 xlsx) | 2025-06 / 2025-07 | not stated | Feedback polygons. Fake demo data. Videos not viewed |

## LifeWhisperer

| Document | Date | Authority | Note |
|---|---|---|---|
| `TechTransfer.zip`: QMS procedures, design, equipment design, AI data, regulatory and user documents | not stated | vendor (Life Whisperer) | Credentials, hosts, AWS names, clinic names, people not copied |

## Astec AI

| Document | Date | Authority | Note |
|---|---|---|---|
| ASTEC_AI_TimeAxis_JP | 2026-03-19 (folder) | FJS | Time axis of the AI models. Old design |
| Technical reports AI01, AI02, AI03, AI04, AI05 (docx) | 2026-06-30 / 2026-07-01 | AIIC | Per-model reports |
| AI01, AI03, AI04 presentations | 2026-07-07 | AIIC | Per-model slides |
| AI04 (RC) technical report | 2026-03-12 | AIIC | RC report |
| Technical reports: cropped embryo module, ICM, image generation, imbalanced data | 2025 | AIIC | Shared modules and research |
| Full report `VI_ASTEC-AI-RD_Full-Report_20250312.pptx` | 2025-03-14 | AIIC | Project timeline |
| `VN_20250721_Report_AI.pptx`, `VN_ASTEC_AI_RD_Summary_20250717.pptx` | 2025-07 | AIIC | Project timeline. JP editions by the interpreter |
| Phase reports `20251027_Report`, `20251113_Pipeline`, `20251230_Report`, `VN_20260312_Report`, `20260630_Report` | 2025-10 to 2026-06 | AIIC | Phases 2 to 4 |
| `AI-model-explain-VN_20260707.pptx` | 2026-07-07 | AIIC | Model explanation |
| `QA_ASTEC-AI-RD_20241002.xlsx` | 2024-10-02 | FJS | Customer Q&A and data |
| Dataset evaluation AI03 | 2024-10-08 | AIIC | Customer Q&A and data |
| Monthly reports (7 xlsx) | 2026-05-08 | AIIC | Model results |
| Model Performance (xlsx) | not stated | AIIC | Model results |
| Early surveys AI-02, AI-03, AI02 U-Net training log | 2024 | AIIC | Early surveys |
| Report AI01–AI05 `VN_Report_AI01-AI05_20261203` (36 slides) and its JP edition | 2026-12-01 | AIIC | Phase 5 |
| Technical reports deck `VN_TongHopAI_Technical-reports_20261203.pptx` (53 slides) | 2026-12-01 | AIIC | Roadmap AI06–AI12 |
| AI12 deck (slides 39–52 of the same) and its JP edition | 2026-12-01 | AIIC | AI12 |
| `VN_QA_ASTEC_20261203.xlsx` (questions only) | 2026-12-03 | FJS | Q&A sheet for the visit |
| `VN_Bovine_Technical-reports_20261127.pptx` and its JP edition | 2026-11-27 | AIIC | Bovine evaluation. Images approved (POLICY-2) but not copied |

### Astec AI: older report editions (history)

Earlier editions inside the AI report archive ("Báo cáo AI.zip"), listed but not read in full. The current content is on the astec-ai pages. One of them (AI04 (RC) report of 2026-03-12) is still used where it is the only source of a conflict. Some files contain dish / well codes, which are never copied.

| Document | Date | Content | Superseded by |
|---|---|---|---|
| Technical reports AI01, AI02, AI03, AI04 (docx, folder BaoCaoKyThuat) | 2025-05 → 2025-10 | Earlier text of the per-model reports | The reports of 2026-06-30 |
| Technical report cell counting (AI03-04-05) | 2025-09-23 | Mask2Former + DINOv2, then ViT-Adapter and Gaussian mask; overall 85.72 % | AI05 report of 2026-06-30 |
| AI model explanation (48 slides, VI + JA notes) | 2026-03-12 | Training, architecture, DC / RC logic, AI05 noise and smoothing | 56-slide deck of 2026-07-07 |
| AI04 (RC) report slides | 2026-03-12 | Pipeline, RC2 problem, test data, logic changes | AI04 report of 2026-06-30 (still used for some figures) |
| AI03 (DC) report slides | no date | DC pipeline, AI05 noise, CRF smoothing | AI03 report of 2026-06-30 |
| Technical report AI02 (folder 2026-03-13) | 2026-03 | Full AI02 IS-SEG report, 89.26 % | AI02 report of 2026-06-30 |
| Technical reports AI01–AI04 in Excel | 2024 – 2025 | Early structure-type reports (AI01 test 348 frames; AI02 classification; AI03 approaches; AI04 cell count 88.87 %) | The Word reports |
| Early Word reports AI01, AI03 (folder DOCS) | 2024 – 2025-01 | First pipelines (RT-DETR detection, frame segmentation, DC logic on 96 ASTEC wells) | Later reports |
| Model result reports AI01, AI02, AI03 (folder FINAL) | 2025-01 → 2025-03 | Frame and pipeline results on 183 / 250 TL; AI02 classifier; DC logic and FJS / DNP comparison | Period reports |
| AI02 fine-tuning result slides (VN and JP) | 2025-06-17 / 2025-06-23 | [CLS] 86.43 % versus [IS-SEG] 89.26 %, target 91 % not reached | Phase 3 / 4 results |
| PN–MicroPN–DC report (and final edition) | 2025-01-14 / 2025-01-15 | PN 85 %, MicroPN 86.4 %, DC pipeline 91 %; project hardware (NAS, GPU PC, 10 Gbps network) | Period reports |
| AI03 report (FINAL) | 2025-02 | DC results of 2025-02-10 (87.7 / 80 / 87.5 %), FJS / DNP comparison | Later AI03 reports |
| AI04 result slides | 2025-01 → 2025-02 | RC1 / RC2 definition, ASTEC logic 82.64 % versus FJS trial 90.86 % | Later AI04 reports |
| AI05 result slides | 2025-03 | Data flow, cell count 1–9+ overall 78.2 % | AI05 report of 2026-06-30 |
| AI01, AI02, AI03 (DC), AI04 (RC) slides (inner archive) | 2025-05 → 2025-10 | Phase 2 pipelines and tables (AI01 83.88 → 91.78 %; AI02 89.26 %; DC 413 TL; RC ~80 %) | Presentations of 2026-07-07 |
| Cropped embryo module slides, ICM slides (inner archive) | 2025 | Slide copies of the CROP and ICM reports | The Word reports |
| First AI01 result report | 2024-09-18 | First AI01: data batches, target 90 % not reached | Technical report AI01 |
| First AI02 result report | 2024-10-24 | AI02 classifier on 156 TL, 86.43 % | AI02 IS-SEG |
| First AI03 result report | 2024-12 | DC1 / DC2 definition, 347 wells, pipeline 91 % (target 95 %) | Later AI03 reports |
| Old full data report | 2025-03-12 | Nine data batches received 2024-06-28 → 2025-03-01 | Newer data logs |

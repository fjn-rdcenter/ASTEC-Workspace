---
type: explanation
owner: quan-nm2
updated: 2026-12-15
sources: [doc:astec-kb-image-intelligence-notes, doc:astec-kb-data-flow-tl4-image-intelligence, doc:VI-ASTEC-ApplicationDevelopementReport, user:quan-nm2@2026-11-06, user:quan-nm2@2026-11-12, user:quan-nm2@2026-11-19, doc:astec-kb-image-intelligence-index#components]
---
# image-intelligence: overview

ASTEC Image Intelligence (AII) is the software that reads the time-lapse images of the incubators (TL3 / CCM iBIS and TL4 / CCM Chronos), runs the AI embryo analysis and shows the images and results to the embryologists. Read from the delivered software by FJS (Engine and Viewer 1.0.82, December 2026).

## Main functions

| Component | Product name | What it does |
|---|---|---|
| **Viewer** | "Astec Image Intelligence" (program `Astec image analyzer.exe`) | Crawls the incubator image folders; shows dishes, wells, frames and slices; shows the Engine results and the manual annotations; exports reports, Excel, video and snapshots; alarm mail; feedback on AI results; LifeWhisperer scores; licence; settings. Qt5 desktop program with its own SQLite database **It has no AI model and runs no analysis** |
| **Engine** | "Astec Image Intelligence - Engine" | Qt5 tray program. Polls the incubator image folders, registers dishes, runs the AI analysis per well and writes result files. Analysis version 1.0 runs inside the Engine on its own CNTK 2.3 models (11 distinct models: 13 files in `model/`, two of them byte-identical copies; an unused second copy of 11 files is also in the repository); versions 2.0 to 4.2 (default 4.2) run on the Python AI pipelines of the Astec AI scope |
| **LifeWhisperer engine** | — | Runs the LifeWhisperer blastocyst scores (viability, genetics, total) on Viewer requests. The oocyte score runs inside the Engine |
| **Transfer** | "Astec Image Transfer" | Qt5 tray program with its own SQLite database. Uploads finished dishes (images and feedback) to AWS S3 as `.7z`, restores them, and deletes NAS folders after a set number of days. Sends status mails and calls a clinic API |
| **EMR API** | "AstecEmrApi" | Python FastAPI web service with admin pages. Gives AI results and reports (JSON, PDF in Japanese or English) to an electronic medical record, and links EMR records to Viewer dishes. Its API keys are synchronized with the licence server |
| **Installer** | — | WiX v4 Burn bundle with per-machine MSI packages in en-us and ja-jp, custom actions, and external ZIP files for the Engine. Installs the components, the AI packages and the Python runtimes |

- The Viewer and the Engine are separate programs with separate databases. They meet only through files, request queues on the same PC, and the Viewer starting the Engine ([internal-channels.md](internal-channels.md)).
- Analysis needs **11 slices per frame**. Otherwise the Engine skips the dish and the Viewer hides the AI results.
- AI result files per well: `NN-ai01.json` (PN), `NN-ai02.json` (MicroPN), `NN-ai03.json` (cell count, DC / RC), `NN-annotation.json` (event times), `NN-result.json` (polygons), older `NN-v3.txt` / `NN-v2.txt`. Manual annotations (`NN.csv`) always win over AI results of the same name.
- The Viewer feedback tab: users mark AI results Correct / Incorrect per frame and draw polygons (PN green, MicroPN blue, Cell red). Transfer uploads the feedback to the cloud for re-training.
- LifeWhisperer: the blastocyst part runs on Python 3.7 (results then match the LifeWhisperer web version), the oocyte part on the Engine's Python 3.10. Scores go to `NN-lw.txt`, not to the Engine database.
- Licence: online activation with e-mail and licence code, periodic check, offline activation by request file. Three features: standard, viability, oocyte, each with its own expiry. An expired standard licence closes the Viewer. An expired viability or oocyte licence disables those analyses.
- DNP and Life Whisperer code is treated as ASTEC-side code since 2026-11-19 ([ai-policy.md](../../shared/rules/ai-policy.md), P7).
- 📌 FJS reviewers found security points in the Viewer: reversible password storage, a built-in administrator password, a fixed settings password, licence calls that ignore SSL errors, an unsigned offline licence, patient IDs in log lines, plain-text patient fields in drawer files. The locations are kept with the code. Any change there needs ASTEC approval (P9).

## Dependencies on other scopes

| Scope | Contract |
|---|---|
| `tl4` | [tl4-to-image-intelligence.md](../../shared/knowledge/interfaces/tl4-to-image-intelligence.md): NAS folders, `DishInfo.ini`, image names. No API |
| `astec-ai` | [image-intelligence-to-astec-ai.md](../../shared/knowledge/interfaces/image-intelligence-to-astec-ai.md): the Engine calls the AI pipelines of analysis versions 2.0–4.2 |
| `lifewhisperer` | The LifeWhisperer module (third party, Python) is called by the Engine and the LifeWhisperer engine. The contract is not described yet ([Q-LW-001](../../lifewhisperer/knowledge/open-questions.md)) |

## Version in delivery

| Component | Version |
|---|---|
| Engine | 1.0.82 (develop, 2026-12-07). Previous: 1.0.80 (2026-11-12), 1.0.79 (2026-10) |
| Viewer | 1.0.82 (develop, 2026-12-07). Previous: 1.0.80 (2026-11-12) |
| Transfer | develop, 2026-12-07 |
| EMR API | delivery of 2026-11-19 (no newer one) |
| AI adapter | develop, 2026-12-07 |
| Installer | develop, 2026-12-07 |

Whether 1.0.80 or 1.0.82 is released to customers is not stated ([open-questions.md](open-questions.md)). Releases 1.0.39 to 1.0.50 as reported to ASTEC: [release-history.md](release-history.md).

Names: "AII" = ASTEC Image Intelligence (PL-BrSE, 2026-11-06). Older documents call the Viewer "DNP Viewer", "LinKID image analyzer" or "Astec Oocyte Intelligence" (the last is now a separate oocyte application).

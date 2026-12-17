---
type: reference
owner: quan-nm2
updated: 2026-12-15
sources: [doc:astec-kb-engine-analysis-params, doc:astec-kb-engine-ai-models, user:quan-nm2@2026-11-12]
---
# Engine settings and analysis versions

The settings of the Image Intelligence Engine as read from the delivered software (1.0.82, December 2026). Values are those of the installed settings file. Code-level detail stays with the Engine code.

## Settings file

- Only `AnalysisParam_ver700.ini` in `%APPDATA%/Astec/image analyzer engine/` is used. Older files (ver140 to ver600) are never read. The installer puts ver700 there.
- Engine database file (`db_file_name`): **`database400.sqlite3`** in the same folder, unchanged from ver400 to ver700. Older settings files named `database140.sqlite3` (ver140), `database200.sqlite3` (ver200) and `database300.sqlite3` (ver300). The Viewer has its own `database.sqlite3` and never opens the Engine database ([internal-channels.md](internal-channels.md)).
- Up to Engine 1.0.80, a missing settings file made the Engine show 「設定ファイルが見つかりませんでした…アプリケーションを終了します」 (settings file not found, the application ends) and quit.
- Since December 2026 the Engine restores a missing or broken settings file from its backup or from a built-in copy before reading it. A file is valid when it parses, has no NUL byte and holds the 7 required keys.
- The settings dialog changes only: GPU temperature limit, long and short sleep times, language, analysis version. It writes them back to the same settings file; a change of analysis version then restarts the Engine. Release 1.0.46 (2026-01-29) fixed the Engine not restarting after a pipeline version change ([release-history.md](release-history.md)).
- The installer writes `Language=Japanese` at every installation, which overwrites the earlier language choice.

## Analysis versions

| Version | Runs on |
|---|---|
| 1.0 | Inside the Engine, with 11 older models (CNTK) shipped with the Engine |
| 2.0, 3.0, 4.0, 4.1, **4.2 (default)** | The Python AI pipeline of the same version ([image-intelligence-to-astec-ai.md](../../shared/knowledge/interfaces/image-intelligence-to-astec-ai.md)) |

Any other value falls back to 4.2. With 4.2 the Engine's own model files are not used.

Version 1.0 models (names only), CNTK 2.3: EmbryoArea, PNContour_v1.2.0, PNLikelihood_v1.2.0, CellContour, Early, Irregular, State, Stage, ICM, TEContour, TEGrade. The `model/` folder holds 13 files but only these 11 distinct models: `model1_v1.2.0` is byte-identical to `PNContour_v1.2.0` and `model2_v1.2.0` to `PNLikelihood_v1.2.0` (the built-in default names). Only analysis version 1.0 loads them. A second copy ("暫定最終版", provisional final) has different ICM and State files. No code or setting points to it. Model weights and numbers are never described (PL-BrSE, 2026-11-12).

## Main values

| Setting | Value | Meaning |
|---|---|---|
| Folder scan cycle | 300 s | How often the Engine scans the incubator folders |
| File open retries | 10 × 1 s | Retries when an image is not yet readable |
| GPU temperature limit | 75 °C | Above it, the Engine sleeps longer between frames |
| Long / short sleep | 10 s / 0.1 s | Pause between analysis steps |
| Restart limit | 10 | Maximum automatic restarts of the analysis |
| Source image | 964 × 1288, 11 slices | Expected image size and Z count |
| Well rotation (25-well grid, 5 rows of 5) | Rows 1–3: 90° for wells 1–2, 0° for wells 3–5. Rows 4–5: 180° for wells 1–2, 270° for wells 3–5 | Rotation applied per well before analysis |
| Stabilisation | on in the Viewer | Image stabilisation parameters |
| LifeWhisperer request queue | 64 MB | Size of each request queue |

## Analysis windows (hours after insemination)

| Analysis | Version 1.0 | Versions 2.0–4.2 |
|---|---|---|
| PN (AI01) | 0–20 h | 0–20 h (the built-in default would be 24 h) |
| MicroPN (AI02) | 0–20 h | 0–20 h |
| Cell count, DC / RC (AI03–AI05) | 0–68 h | 0–88 h (the built-in default would be 20–88 h) |
| Blastocyst | 90–168 h | 90–168 h |
| Watch window of a dish | until 168 h + 1 h | same |

Other blastocyst thresholds: irregular trust 0.5, blastocyst trust 0.8, ICM A / B 0.6 / 0.3, TE A / B 0.66 / 0.33, 4 trust frames. PN sequences are processed in chunks of 32 frames.

## Built-in defaults that differ from the file

They matter only if a key is missing: stabilisation success threshold 30 (file 50); viewer stabilisation epsilon 1e-10 (file 0.01); PN window maximum 24 h (file 20 h); cell window minimum 20 h (file 0 h); PN chunk size 16 (file 32); PN model names `model1/2_v1.2.0` (file `PNContour/PNLikelihood_v1.2.0`, byte-identical files).

## Known mismatches (no effect today)

- Some keys in the file are not read by the Engine: the restart program name and the stage model key are read under other names (same default values); the AI module name and the PN function name are derived from the analysis version instead; the LifeWhisperer observation window (120–168 h) is read by nobody.
- The restart delay is read but not used: the launcher waits a fixed 10 s.
- The section name `MircoPNAnalysis` is misspelled in both the file and the code. Never fix one side only.
- An Engine setting "forced run, only for now" marks every new TL4 dish for watching.

---
type: reference
owner: quan-nm2
updated: 2026-12-15
sources: [doc:astec-kb-data-flow-tl4-image-intelligence#4-6, doc:astec-kb-engine-viewer-interface, doc:astec-kb-viewer-engine-interface, doc:astec-kb-engine-analysis-params#AppParam, doc:astec-kb-image-intelligence-notes]
---
# Channels between the Image Intelligence components

How the Viewer, the Engine, the LifeWhisperer engine, Transfer and the EMR API exchange data. Read from the delivered software (December 2026). There is **no API between them**: files, local databases, request queues on the same PC, and program starts. The TL4 side: [tl4-to-image-intelligence.md](../../shared/knowledge/interfaces/tl4-to-image-intelligence.md).

📌 The chain is **not** Transfer → EMR. Transfer and the EMR API are two separate readers of the Viewer's data.

## Summary

| From → to | Channel |
|---|---|
| Engine → Viewer, EMR API, Transfer | Result folder per dish: JSON and text result files, overlay images |
| Viewer → Engine | Re-analysis requests through a request queue (shared memory) |
| Viewer → Engine / LifeWhisperer engine | LifeWhisperer requests through two request queues |
| Viewer → Engine, Transfer | Program start through their `start.bat` |
| Viewer ↔ Transfer | Each reads the other's local database. Cloud settings file |
| Viewer ↔ EMR API | The EMR API reads the Viewer database and the result folder. EMR link records come back to the Viewer through the EMR database |
| Transfer → S3 | `.7z` upload and restore |

## Engine ↔ Viewer

- **Result folder**: `<analysis root>/<patient folder>/<dish-in time>/` for TL4 (`/DISH<n>/` is added for iBIS). `NN` = well index + 1, two digits.

| File | Written by | Content |
|---|---|---|
| `NN-ai01.json`, `NN-ai02.json`, `NN-ai03.json` | Engine | PN result; MicroPN flag; cell count per frame and DC / RC pattern |
| `NN-annotation.json` | Engine | Event times t2–t12, DC time, RC time, MicroPN (seconds) |
| `NN-result.json` | Engine | Labels for the overlay: key points and polygons |
| `NN-v3.txt`, `NN-v2.txt`, `NN.txt` | Engine | Older formats, used when no JSON result exists |
| `06_00.jpg` (TL4) | Engine | PN overlay image |
| `NN-lw.txt` | Engine (oocyte) or LifeWhisperer engine (blastocyst) | One CSV line per request. The file path is chosen by the Viewer |
| `NN.csv` | Viewer | Manual annotations (`Annotation v1.0`) |
| `NN-fb.json` | Viewer | User feedback on AI results |
| `Notes.ini`, `Ignores.ini` (in the analysis root) | Viewer | Dish notes and hidden dishes, shared between PCs, re-read every 10 min |

- **Read priority in the Viewer**: JSON → `v3` → `v2` → `v1`.
- **Re-analysis**: one request per dish (image folder, analysis folder, device type). The Engine stops the analysis, deletes the old result files and re-initialises its database for that dish.
- **LifeWhisperer**: oocyte requests go to the Engine, blastocyst requests (viability, genetics, total) to the LifeWhisperer engine. The Viewer saves a snapshot first, then sends the request. The result line is appended to `NN-lw.txt`, and the Viewer refreshes when the file changes.
- **Request queues**: the receiver creates each queue (64 MB). If the Viewer cannot reach one, it asks "start the engine?" and runs `<Viewer folder>/../image analyzer engine/start.bat`, which starts the Engine and the LifeWhisperer engine. So requests work only while those programs run, and only on the same PC.
- **Databases**: the Viewer and the Engine each keep their own local SQLite database and their own incubator list (image folder and analysis folder per device). They do **not** share a database. Nothing synchronizes the two incubator lists.

  | Database file | Folder | Owner | Who else reads it |
  |---|---|---|---|
  | `database.sqlite3` | `<AppData>/Astec/image analyzer/` (Viewer user folder) | Viewer | Transfer and the EMR API (queries only) |
  | `database400.sqlite3` | `%APPDATA%/Astec/image analyzer engine/` | Engine | Nobody. The Viewer **never opens** the Engine database |
  | `database_transfer.sqlite3` | `%APPDATA%/Astec/image transfer/` | Transfer | Viewer (read only) |

  The Engine file name comes from the Engine settings file (`db_file_name`, see [engine-settings.md](engine-settings.md)).

## Viewer ↔ Transfer

- The Viewer marks a dish for transfer in its database. Transfer checks every 15 s and copies the marked dishes.
- Transfer writes its own database (dish status, transfer history). The Viewer only reads it.
- The Viewer writes the cloud settings file (section `[S3]`). Transfer reads it at start and on every check. `CloudEnabled=false` closes Transfer.
- The Viewer checks whether Transfer runs and can start it with `<Viewer folder>/../image transfer/start.bat`.
- Files moved: the image folder → `<ClinicName>/<dish-in time>.7z`; the result JSON files → `_feedback.7z`. The NAS folder is deleted `DaysToDeleteDataNas` days after the upload.
- The Engine has no link with Transfer.

## Viewer ↔ EMR API

- The EMR API reads the Viewer database (queries only) and, per well, `NN-lw.txt`, `NN-v3.txt` (else `NN-v2.txt`), `NN.csv`, `NN-annotation.json`, `NN-result.json`. It does **not** read `NN-ai01/02/03.json`.
- TL4 dishes with `1Cell-Slice` ≠ 11 get no AI results in the EMR API.
- EMR link records: the EMR API writes them into its PostgreSQL database as "not synced". The Viewer crawler takes 50 rows per turn, writes them into its own database and deletes them. The database address comes from the EMR API's `.env` file next to the Viewer (never copy its value).
- In the EMR API, manual annotations win over automatic ones of the same name; V3 wins over V2. It draws the `NN-result.json` polygons with the Viewer colours (PN green, MicroPN blue, Cell dark red) and outputs JSON or a PDF report.

Inference (not checked on real data): when the Engine writes only JSON for a well, the Viewer and the EMR report may differ.

## Open points

See [open-questions.md](open-questions.md): deployment on one PC, the two incubator lists, the GPU settings file, the collection of `NN-fb.json`.

---
type: how-to
owner: quan-nm2
updated: 2026-12-15
sources: [doc:astec-kb-bug-investigation-tl4-image-intelligence, doc:astec-kb-data-flow-tl4-image-intelligence]
---
# Investigate an issue across TL4 and Image Intelligence

Use this when a dish, an image or an AI result goes missing or looks wrong somewhere between TL4, the Engine, the Viewer, Transfer and the EMR API. The contracts between the parts are in [interfaces](../interfaces/README.md).

🚫 Logs, `DishInfo.ini`, `DrawerNN.ini`, the databases and the transfer list may hold patient IDs and names (class A when real). Read them on the customer or test PC. Never copy them into the workspace. Quote only keys, codes and line numbers. Write credentials as `[MASKED]` ([ai-policy.md](../../rules/ai-policy.md)).

## 1. Start

1. Name the dish: the device, the patient folder, the 14-digit dish-in folder (`yyyyMMddHHmmss`), the well. On TL4 the dish folder is `<NAS root>/<patient ID>/<dish-in time>/`.
2. Follow the chain in order and stop at the first step that is wrong:
   1. TL4 wrote the images and `DishInfo.ini`.
   2. The Engine registered the dish and wrote the result files.
   3. The Viewer shows the dish.
   4. Transfer or the EMR API.
   Each part has its own log (section 2).
3. Note the versions: the TL4 build, the Engine version and the Viewer version (shown in the applications).

## 2. Where each part keeps its logs and settings

| Part | Logs | Settings |
|---|---|---|
| TL4 | `D:/Astec/TL-4/Log/` (event log, communication log, debug and UI logs), with a NAS copy in `<NAS>/UnitInfo/<serial>/Log/`. Debug log by day in `D:/Astec/TL-4/LogDebugApp/<yyyyMMdd>/`, with timing lines when timing logging is on | `TL-4.ini`, `ImageProcessing.ini`, one `DishInfo.ini` per dish |
| Engine | `%APPDATA%/Astec/image analyzer engine/logs/<yyyy-MM>/<dd>.log` | `AnalysisParam_ver700.ini` in the same folder. Its own database `database400.sqlite3` there too |
| Viewer | `<AppData>/Astec/image analyzer/log/Astec_image_intelligence_yyyyMMdd.log` (`C` info, `E` error, Shift-JIS) | `image analyzer_<name>.ini` files (device, cloud, mail, global …). Its own database `database.sqlite3` in the same `image analyzer` folder. It never opens the Engine database |
| Transfer | `%APPDATA%/Astec/image transfer/LOG/log_yyyyMMdd.log` | `TransferParam.ini` and the Viewer's cloud settings file, section `[S3]`. Its own database `database_transfer.sqlite3` |
| EMR API | `access.log`, `error.log`, `startup_error.log` | `.env` (credentials: never copy) |

No component deletes its daily logs: old files stay.

## 3. Symptoms

| # | Symptom | Part | Check first |
|---|---|---|---|
| 1 | A TL4 dish never gets AI results, or is missing in the Engine | Engine: dish registration | Engine log line "Timelapse … has N slices, expected 11 slices". In `DishInfo.ini`: `[DISH] DishType`, `DrawerNo`, `InsemiTime` present, and `[TIME_LAPSE] 1Cell-Slice` = 11 |
| 2 | The dish is registered but not watched | Engine: watch window | The dish is older than insemination + 168 h + 1 h (default) |
| 3 | Some wells have no result | Engine: wells | `WellStatus(<row>-<col>)` must be 2 (with embryo) in `DishInfo.ini` |
| 4 | Results missing when TL4 focus stacking is off | TL4 → Engine images | The shot folder has only `NN_01.jpg`, no `NN_00.jpg`; `[FOCUS] Enable` = 0. Engine version 1.0 cannot read these |
| 5 | Analysis slow or stops, the Engine restarts | Engine: resources | Engine log status lines; GPU state (`nvidia-smi`); the Engine restores its settings file when it is invalid |
| 6 | A second Engine start does nothing | Engine: single instance | Only one Engine runs. The "engine is running." message is written under the drive root, not in `logs/` |
| 7 | The Engine has results but the Viewer shows none | Viewer ↔ Engine folders | The Viewer's analysis folder for the device equals the Engine's result folder. Files `NN-ai0x.json`, `NN-v3.txt`, `NN-v2.txt` exist in `<result root>/<patient>/<dish-in time>/` |
| 8 | The dish is not listed in the Viewer | Viewer: crawler | Viewer log: device unreachable (logged once). A folder without `DishInfo.ini` after 1 h is skipped (re-checked every 60 s during shooting). TL4 layout has two levels: `<root>/<patient>/<dish-in time>` |
| 9 | Patient name or ID blank or wrong in the Viewer | Viewer: decryption | Viewer log line about decryption (🚫 it prints the value: do not copy) |
| 10 | "Start the engine?" on re-analysis or a LifeWhisperer request | Viewer → Engine | The Engine or the LifeWhisperer engine is not running, or runs on another PC. `start.bat` must be in `<Viewer folder>/../image analyzer engine/` |
| 11 | Re-analysis requested but old results stay | Engine: re-analysis | Engine log. The image and analysis folders sent by the Viewer must match the Engine's incubator folders |
| 12 | LifeWhisperer score "-" or missing | Viewer licence | Licence flags for viability and oocyte, licence expiry; lines in `NN-lw.txt` (the last line of each class wins) |
| 13 | Transfer does not start or closes by itself | Transfer: start | Transfer exits when the cloud settings file is missing, `[S3] CloudEnabled` is false, the token, bucket or clinic is empty, or the S3 bucket check fails. It closes without a dialog when `CloudEnabled` becomes false |
| 14 | A dish stays "waiting" in Transfer | Transfer: job | Transfer log; free memory below the minimum; `7za.exe` next to the Transfer program. An S3 error puts the job back to pending, retried every 15 s |
| 15 | Transfer status 6 | Transfer: S3 | The object `<ClinicName>/<dish-in time>.7z` is not found. Not retried. One mail is sent |
| 16 | A restore never ends | Transfer: restore | The download waits for a valid `.7z` without a time limit |
| 17 | The NAS image folder disappeared | Transfer: delete | Transfer deletes the NAS folder `DaysToDeleteDataNas` days after the upload |
| 18 | The EMR report has no AI results for a TL4 dish | EMR API | `1Cell-Slice` ≠ 11; the result folder must have `NN-v3.txt` or `NN-v2.txt` (the API does not read `NN-ai0x.json`) |
| 19 | EMR link edits do not reach the Viewer | Viewer ↔ EMR database | The EMR `.env` is at `<Viewer folder>/../AstecEmrApi/.env`. The Viewer takes 50 rows per crawler turn |
| 20 | Images missing on the NAS | TL4: image pipeline | TL4 event and debug logs; the local fallback `D:/NAS-Error`. Empty `Error/<well>` folders are created for every well and are not an error by themselves |
| 21 | Transfer upload slow or failing on a poor line | Transfer: S3 | 3 retries, connect timeout 25 s, request timeout 300 s. Then the job goes back to pending and is retried at the next 15 s tick |
| 22 | The Viewer hangs about a minute at start or on a licence action | Viewer: online licence | Licence calls time out after 60 s. The first start-up check has no time-out: its wait screen asks every 60 s "keep waiting / exit" |
| 23 | The installer stops at the Visual C++ Redistributable | Installer | Exit code of the redistributable: 1618 = another installer is running, 3010 = reboot scheduled, 1638 and 0 = success |

## 4. Known traps

- The Viewer and the Engine each keep their own incubator list. A folder changed in one is not changed in the other.
- The Viewer and the EMR API read different result files (symptom 18). Compare both before calling a result "missing".
- `1Cell-Slice` is checked by the Engine and the EMR API, not only by TL4. TL4 writes it in `[TIME_LAPSE]` and `[FOCUS]`.
- There is no version check between TL4 and the Engine. A TL4 change to folder names, image names or `DishInfo.ini` keys breaks the Engine silently. After a new TL4 build, re-check [tl4-to-image-intelligence.md](../interfaces/tl4-to-image-intelligence.md).

## Open points

- Real log samples (message texts per symptom) are not available. The table names where to look, not the exact message.
- The effect of the TL4 `Error/<well>` folders on the Engine and Viewer crawlers is not tested.

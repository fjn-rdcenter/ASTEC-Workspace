---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-kb-data-flow-tl4-image-intelligence#1-3, doc:astec-kb-engine-tl4-interface, doc:astec-kb-viewer-engine-interface, user:quan-nm2@2026-11-04]
---
# Interface: TL4 → ASTEC Image Intelligence

Read from the delivered software of TL4 (December 2026) and Image Intelligence (Engine and Viewer 1.0.82, December 2026) by FJS. Not a contract that ASTEC has written down.

## Sides and roles

| Side | Role |
|---|---|
| TL4 (CCM Chronos PC software) | Writes the time-lapse images, one dish information file per dish, and device logs to the NAS |
| Engine (Image Intelligence) | Polls the NAS image folders, analyses the wells, writes results to its own result folder |
| Viewer (Image Intelligence) | Crawls the same folders, shows images, results and device logs. Also writes some dish files back on the NAS |

- There is **no API** between TL4 and Image Intelligence. The folder layout, the dish information file and the image file names are the whole contract.
- The Engine and the Viewer each keep their own list of incubators (image folder and result folder per device). Nothing synchronizes the two lists: the operator must set the same folders in both (inference, to confirm with AIIC).

## Data exchanged

### Folder layout on the NAS

| Level | TL4 writes | Image Intelligence reads |
|---|---|---|
| Image root | The image save folder set for the dish | Set per incubator in the Engine and in the Viewer |
| Patient | `<root>/<patient ID>/` | Any sub folder of the root |
| Dish | `<dish-in time>`, 14 digits `yyyyMMddHHmmss` | Parsed as the start of shooting |
| Shot | `<schedule>`, 14 digits `yyyyMMddHHmmss`. TL4 also creates `<schedule>/Error/<well>` for every well | Every entry of the dish folder |
| Well | 15-well dish `01`…`15`, 25-well dish `A1`…`E5` | Same names. Other names are not well folders |
| Image | Focus stacking on: slices `NN_MM.jpg` (NN = Z slice, MM = brightness index) and the composite `NN_00.jpg`. Focus stacking off: one image per slice, `NN_01.jpg` | Engine version 1.0 reads only `NN_00.jpg`, NN = 01…11, with 10 retries 1 s apart. The AI pipelines (2.0 to 4.2) read `NN_00.jpg` and fall back to `NN_01.jpg` ([image-intelligence-to-astec-ai.md](image-intelligence-to-astec-ai.md)) |
| Device | `<root>/UnitInfo/<serial>/Log/`: event, gas and temperature logs (binary). `UnitInfo/<serial>/DrawerNN.ini` | The Viewer shows them |

📌 The patient folder name is the **patient ID in plain text**. Real folder names are class A data ([ai-policy.md](../../rules/ai-policy.md)): never copy them into a task, a ticket or this context.

TL4 moves the images to the NAS through a local pipeline (`_S` → `_C` → `_T`). When the NAS fails, the images wait in a local `NAS-Error` folder and are restored later ([system-overview.md](../system-overview.md)).

### Dish information file `DishInfo.ini`

One file per dish in `<root>/<patient ID>/<dish-in time>/`, with a local backup on the TL4 PC. Encoding UTF-16LE. The Engine converts it to UTF-8 before reading.

| Section and key | Value written by TL4 | Use in Image Intelligence |
|---|---|---|
| `[DISH] DishType` | 0 = 25-well dish, 1 = 15-well dish | Number of wells. Missing → the dish is not added |
| `[DISH] WellStatus(<row>-<col>)` | 0 none, 1 without embryo, 2 with embryo, 3 excluded from time-lapse. Updated later when the operator changes a well | Only wells with value 2 are analysed. Keys `A-1`…`E-5` (25 wells) or `A-1`…`E-3` (15 wells) |
| `[DISH] DrawerNo` | Drawer number | Chamber. Missing → the dish is not added |
| `[DISH] PatientID` | **Encrypted** | The Engine stores the encrypted value as read and cannot decrypt it. Only the Viewer can decrypt it |
| `[DISH] IncubatorName` | Incubator name | Device name |
| `[DISH] InsemiTime` | Insemination time, `yyyy/MM/dd_HH:mm:ss` | Start of the watch window. Missing → the dish is not added |
| `[TIME_LAPSE] 1Cell-Slice` | Number of Z slices per shot. TL4 default 11, a maintenance setting. Also written as `[FOCUS] 1Cell-Slice`, next to `[FOCUS] Enable` | Must be **11**. Otherwise the Engine logs "has N slices, expected 11 slices" and skips the dish, and the EMR API returns no AI results for it |

For a 15-well dish, TL4 keeps the wells at the positions of the 25-well grid, so the keys written at creation are the same keys the Engine expects (`A-1`…`E-3`). Confirmed by reading the software, not yet on a real 15-well file.

### What the Viewer writes back on the NAS

The Viewer is not read-only on the TL4 folders. When a user edits patient or dish data, it rewrites:

- `DishInfo.ini`: `[DISH] PatientID`, `PatientName`, `Memo` (encrypted) and `InsemiTime`.
- `UnitInfo/<serial>/DrawerNN.ini` (plain text).
- `DishDetails.ini`.

📌 These fields identify patients. Real files are class A: never copy them into the workspace.

## Timing and order

- TL4 creates the well folders (and the `Error/<well>` folders) of a shot before it captures.
- The Engine scans the folders every 300 s by default.
- The Engine watches a dish until insemination + 168 h + 1 h (default). Older dishes are registered but not watched.
- The Engine analyses a frame when its composite image is present. A missing file is retried 10 times, 1 s apart.

## Errors and edge cases

| Case | Effect |
|---|---|
| `DishType`, `DrawerNo` or `InsemiTime` missing | The Engine does not add the dish |
| `1Cell-Slice` ≠ 11 | The Engine skips the dish. The EMR API gives no AI results |
| Focus stacking off | TL4 writes only `NN_01.jpg`. Engine version 1.0 finds no image. The AI pipelines use `NN_01.jpg` |
| NAS failure on the TL4 side | Images wait in `NAS-Error` and arrive later |
| `Error/<well>` folders | Probably ignored by the Engine and the Viewer, because their names are not well names (inference, not tested on real data) |

## Contract changes

- Any change in TL4 to the folder layout, the well names, the image names, the slice count or the `DishInfo.ini` keys breaks the Engine and the Viewer. Tell both sides and update this page.
- Changes to TL4 focus stacking (per-stage sharpness, the order composite → sharpness → tone curve, the tone curve C template) change the AI input image ([image-intelligence-to-astec-ai.md](image-intelligence-to-astec-ai.md)).

## Open questions

1. Focus stacking off: is it a supported setting for dishes that the Engine analyses? Engine version 1.0 cannot read them.
2. Which TL4 focus-stacking settings were the AI models validated with? Not stated anywhere.
3. The Engine's default image size (964 × 1288) and per-well rotation are not yet compared with the TL4 camera image.
4. Effect of the `Error/<well>` folders on the Engine and Viewer crawlers: not confirmed on real data.
5. Must the operator keep the Engine and Viewer incubator lists identical? Ask AIIC.

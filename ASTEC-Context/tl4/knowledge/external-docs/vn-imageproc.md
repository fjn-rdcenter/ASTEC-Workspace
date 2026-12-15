---
type: reference
owner: AIIC
updated: 2026-12-15
sources: [doc:VN-ImageProc]
authority: AIIC
---
# VN-ImageProc — 基本設計仕様書 – Xử lý hình ảnh (AIIC old design)

Old AIIC Excel design, information only: the delivered TL4 software wins ([design-vs-software](../design-vs-software.md)).
## Scope
Old AIIC design of AutoSearch and AutoFocus, written mainly from Pulstec docs (DS610 / DS651 / DS652, TL4-GCRS, DG420): purpose, triggers, search / focus method, step flows B1–B12 (AS) and B1–B8 (AF), just-focus calculation, I/O, settings, and an 8-function interface table. No focus stacking detail, no tone curve, no takt (continuous-Z) capture, no Center Slice / 膜エッジ法 (Ctx §3.3).

## Section map
| Sheet | Content | Ref |
|---|---|---|
| 表紙 | 基本設計仕様書 / Xử lý hình ảnh; プロジェクト名 ASTEC - TL4; 版数 1.0 | 表紙 A13, R26, U27 |
| 改正履歴 | 1 2026-04-27 新規作成 (name in 承認者 column) | 改正履歴 B6-AI6 |
| Mục lục | Only heading 目次 — empty | Mục lục B8 |
| Mô tả Autosearch | §1 Giới thiệu · §2 Dish-in / Resume / màn hình AS · §3 Search method (không dùng Mark E) · §4 Steps B1–B12 | A6-D182 |
| Mô tả Autofocus | §1 Giới thiệu · §2 Khi nào chạy · §3 Focus method · §4 Steps B1–B8 · §5 Just focus · §6 Specified well AF · §7 Embryo AF · §8 I/O · §9 Setting | A6-D328 |
| Flowchart || Flowchart A9, A56 |
| Interface Image Process | : 8 functions | rows 17-24 |

## Key facts
- Auto Search: after dish-in or re-shoot after pause — temporary capture, detect well, detect embryo presence, XY correction, optional Z / autofocus, decide wells for timelapse, manual search fallback (VN-ImageProc - Mô tả Autosearch §1).
- Dish-in sequence: patient information / capture condition input → Auto Search → embryo detection → timelapse; Drawer○○.ini and DishInfo.ini saved when moving to timelapse (Mô tả Autosearch §2.1).
- Resume after pause: dish may have been re-set; Auto Search re-runs like dish-in without specimen/patient input; DishInfo.ini updated (Mô tả Autosearch §2.2).
- AS screen: finished well images shown sequentially; timelapse can start before AS completes; returning to dish-in screen cancels AS; HOME can cancel AS; other drawers can be dished in meanwhile (Mô tả Autosearch §2.3; DS651 - 4.19, DG420 - 3.1.1.3).
- Search method "không dùng Mark E": dish existence = "well exists" (was Mark E exists); focus = well edge just focus −120 µm (was Mark E just focus −35 µm); −120 µm default, changeable in TL-4.ini; specified well Dish A = E5, Dish B = 01 (Mô tả Autosearch §3.1; DS652 - 5.1).
- Mark E still appears in older parts (position-correction example, notification image, MarkE-Gain / MarkE-Exposure) — spec priority given to specified well (Mô tả Autosearch §3.2).
- AS steps: B1 start (load TL-4.ini / maintenance, dish type, target wells) · B2 specified-well check · B3 specified-well AF, Z base = edge just focus −120 µm · B4 move XY/Z · B5 capture · B6 well detection (skippable by `Enable_WellDetect-AS`) · B7 XY correction if `Enable_WellAdjust-XY` · B8 individual AF if `Enable_WellAdjust-Z` · B9 embryo detection if  · B10 update/display · B11 error dialog, fail 2 times → manual search · B12 start timelapse (Mô tả Autosearch §4.1).
- AF used in dish-in, re-shoot after pause, Auto Search, timelapse with depth combine, initial Z per well (Mô tả Autofocus §1).
- Timelapse depth combine uses Z-slice pixels in focus but does not recompute just focus (DS610 - 7.6) (Mô tả Autofocus §2.3, §7.3).
- AF steps: B1 start · B2 move to specified well (E5 / 01) · B3 capture Z slices · B4 focus index → well edge just focus · B5 initial well focus Z = edge just focus −120 µm · B6 embryo detection · B7 embryo AF from −120 µm, no NAS save, no depth combine · B8 update focus OK/NG (Mô tả Autofocus §4.1).
- Just focus: focus index per Z = sum of local brightness differences above threshold n (default n = 5); just focus from 3 data points near the maximum (Mô tả Autofocus §5.1-5.2; DS610 - 7.3).
- Embryo AF runs only if specified-well AF succeeded, embryo detection done and an embryo exists (Mô tả Autofocus §7.1).
- Interface note: functions originally in `timelapseworker` were moved by RD into `imageprocessor` to avoid conflicts — call them from imageprocessor (Interface Image Process C10-C11).

## Parameters (TL-4.ini and others, as listed in the file)
| Name | Meaning (old design) | Ref |
|---|---|---|
| AfCalibSlice | AF base position correction value [um] | Mô tả Autofocus §9.1 |
| AF-BottomToWell | distance well bottom → well edge [um] | §9.1 |
| AF-WellToEmbryo | distance well edge → embryo [um] | §9.1 |
| DishCheck-Slice / DishCheck-Thickness | slice count / slice width [um] for dish detection | §9.1 |
| Enable_WellAdjust-Z | individual AF: 0 no correction, 1 correction | §9.1 |
| Enable_WellDetect-AS / -TL, Enable_EmbryoDetect, Enable_WellAdjust-XY | AS-related switches affecting AF | §9.1 |
| Offset −120 µm | specified well edge just focus offset (default) | Mô tả Autosearch §3.1 |
| n = 5, 3 points | focus threshold / fitting points | Mô tả Autofocus §5.1 |
| ImageProcessing.ini items | focus threshold, fitting data size, window size, combine algorithm — "cần kiểm tra" | Mô tả Autofocus §9.3 |

## Interface table (Interface Image Process rows 17-24)
| # | Function | Input → Output | Note |
|---|---|---|---|
| 1 | detectWellSyncV2 | src, ellipse, contour → bool | ellipse/contour reused by detectEmbryoSync |
| 2 | detectEmbryoSync | src, ellipse, contour → DetectResult | refactor of detectWellOrEmbryoSync |
| 3 | analysisCentroidWellV2 | src, ellipse, contour, thresholdPercent → CentroidAnalysisResult | redundant detectWell removed |
| 4 | findJustFocus || |
| 5 | autoFocusToZPos | WellPosSetting basicPos → int | move, shoot slices, find sharpest |
| 6 | findWellAndCorrectCenterPosV2 | wellPos, retImg, ellipse, contour → bool | ellipse/contour updated if centre found |
| 7 | shotAndDetect | wellPos, retImg, wellStatus, isEnableWellAdjustXY/Z → bool | move-shoot-detect orchestration |
| 8 | autoSearchSingleWell | drawerIdx, wellIdx, wellImages, wellStatuses → bool | retry + on-screen notice added |

## Known errors in this file (do not carry over; Ctx §3.4, verified here)
- Mô tả Autofocus B7-C9 (intro) describe Auto search — text copied from AS sheet ✅.
- 改正履歴: 作成者 empty, quan-nm2 under 承認者 (columns swapped) ✅.
- Flowchart sheet has headings only, no figures ✅. Mục lục empty ✅.
- Title 基本設計仕様書 but interface table is DD-level ✅. Old company address on headers (Ctx §3.4) ⚠️ not re-verified.

## Open points
- ⚠️ Reference `DG420 - 3.1.1.3` (状態遷移機能, PSS-1.1.3.18) is cited but DG420 is not in `docs/`.

## Conflicts listed in design-vs-software

Differences recorded in [design-vs-software.md](../design-vs-software.md) that involve this document and are not discussed above:

- C-04: Start Z of the embryo AF
- C-07: `AfCalibSlice` unit and sign
- C-13: AutoSearch → Manual search after how many failures
- C-14: AutoSearch flow vs old design
- C-15: Back on the AutoSearch screen

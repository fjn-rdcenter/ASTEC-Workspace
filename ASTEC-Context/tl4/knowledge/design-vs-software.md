---
type: reference
owner: quan-nm2
updated: 2026-12-15
sources: [doc:astec-kb-conflicts#C-01-C-93, doc:astec-kb-conflicts#C-103-C-171, doc:DEV-PC#4, doc:BD-DD-20261126]
---
# TL4: old design versus delivered software

Differences between the customer design documents (Pulstec / ASTEC, old design), the old AIIC Excel designs, ASTEC lists, and the delivered TL4 software, as found by FJS when reading the software (November–December 2026). **Status "software wins"**: the difference is recorded and the software is current; it is not a software bug. **Open**: needs an answer. IDs C-nn are kept from the old KB and are never reused.

Document summaries: [external documents](external-docs/README.md). Code-level evidence stays in the code repository.

## AutoFocus (AF) and embryo AF

| ID | Topic | Document says | Delivered software | Status | Who answers |
|---|---|---|---|---|---|
| C-01 | Embryo AF value-0 owner labels | the PL-BrSE 2026-11-09: `EmbryoFocusMethod` 0 = Center Slice 法 = AIIC (main), 1 = 膜エッジ法 = ASTEC membrane (not run); BD / DD-AF use these names | since a later source value 0 runs a membrane-edge flow with an all-slice circle search; `CenterSliceFinderImageHelper::locateEmbryoByStructure(…, well)`, , `:2033-2047:2830CenterSliceFinder` still has no caller, identical) | **answered** (the PL-BrSE 2026-11-16,: value 0 = membrane mới (AIIC, modified from ASTEC), 1 = membrane cũ (ASTEC), Envelope = `CenterSliceFinder` (AIIC); stale code comments → C-171 | — |
| C-02 | FJS Phase 2 report "AF uses the FJS method as main" | report 2026-11-11 (pasted by the PL-BrSE): Envelope (FJS) to develop; Inference (high): Envelope = `CenterSliceFinder` | value 0 no longer calls `CenterSliceFinder`; its 47ff changes are unused by the app | owners answered (the PL-BrSE 2026-11-16: Envelope = AIIC, membrane cũ = ASTEC, membrane mới = AIIC modified from ASTEC; delivery d160 runs membrane mới); open question: is dropping Envelope from the app final? | AIIC |
| C-03 | `AutoFocus3Peaks-Thickness` default | BD §4.4 / DD-AF: embryo-AF pitch 10 µm (dish A 13, dish B 17 images) | read default 10 → **2 µm** since a later source → 61 / 85 images; machines with 10 in TL-4.ini keep 10 | open question: intended? change machines? | AIIC ; no owner in |
| C-04 | Start Z of the embryo AF | DS610 7.4, DS652 5.1, VN-ImageProc Autofocus §4.1: Z = well-edge just focus −120 µm | scan window from `AF-BottomToWell` + `AF-Padding` (decision Q1, CTX-v02 §1.4) | software wins | — |
| C-05 | Focus index | DS610 7.4: pixels with 局所差分平均値 ≥ n, 3-point fit · DS652 2.3.5: sum of adjacent-pixel differences, `FittingDataSize` 3～10 (doc vs doc) | AF uses Laplacian / Center Slice; adjacent diff only for the takt detect image; parabola on 2n+1 points; removed in a later source | software wins | — |
| C-06 | Just focus in time-lapse stacking | DS610 7.6: none · DS652 3.1.3 step 15: embryo presence judged on the just-focus image (doc vs doc) | Z unchanged, takt computes just focus to pick the detect image | software wins | — |
| C-07 | `AfCalibSlice` unit and sign | DS651 7.13, VN-ImageProc §9.1: µm | added in **steps** (0.25 µm) after interpolation, sign = scan direction; always true (X17) | open question | AIIC |
| C-08 | AF offset keys | DS651 / DS651-5 7.13: `AF-BottomToWell`, `AF-WellToEmbryo` (no defaults) | per dish type (80 / 130 / 0; 120 / 120 / 0) ; `AF-WellToEmbryo-*` and `-C` read but unused | software wins (names); open: remove or use the unused keys | to decide |
| C-09 | No embryo → well-bottom Z (FixSpec F104-5) | AST-104 FixSpec F104-5 | AF Z kept for a well without embryo ( before detection) | open (not implemented) | to decide |
| C-10 | AF failure / range items (X18, F104-3, F104-2) | AST-104 FixSpec | failure leaves the stage at the scan-window centre; no wide range; WellSearchPage still | open (❌ / ◐) | to decide |
| C-11 | Center Slice end-of-stack bias, sparse / dark reference slices | — (software finding, AF-A-054 FAIL) | ±1 moving average at stack ends; 3; dark reference slice | open; not checked whether the 47ff value-0 moving average has the same bias | to decide |
| C-12 | Acceptance threshold membrane mới vs membrane cũ (code names "Center Slice 法" / 膜エッジ法) | DD-AF open #7: not defined | — | open question | to decide |

## AutoSearch, well and embryo detection

| ID | Topic | Document says | Delivered software | Status | Who answers |
|---|---|---|---|---|---|
| C-13 | AutoSearch → Manual search after how many failures | DS651 4.19, VN-ImageProc B11, BD §7.1, software comment 「失敗 2 回目」: 2nd · DS652 5.2.2.1: matches software | Manual at the **3rd** failure ( compared before increment, ) | software wins in the KB; intent open | Khối 3 |
| C-14 | AutoSearch flow vs old design | VN-ImageProc: AS after dish-in **and on resume**; order detect → XY → AF; B6 skippable by `Enable_WellDetect-AS` | pause: reference-well shot + detect → resume proposal only; order capture → detect → XY → AF → embryo detect (since a later source); per-well detect does not depend on the flag; ignores it for anchors ( vs `:7747-7752`; there is only the debug flag) | software wins; open: anchors ignoring the flag intended? (DD-ASR Open Items 2) | to decide |
| C-15 | Back on the AutoSearch screen | VN-ImageProc: Back cancels | Back stops the countdown; HOME cancels | software wins | — |
| C-16 | Mark E text left in documents | DS610 10.4 / 10.6, DS652 3.1.3 / 3.2.3–3.2.5, GCRS 3.36 / 3.52, struck text in DS651: Mark E; same documents (第4版 / ch.5) say 指定ウェル (doc-internal) | no Mark E in the search; `[MarkEDetection]` read, not used; no `MarkE-*` camera keys | software wins | — |
| C-17 | Dish B (Pod) partial-well detection | DS652-4 §6.1 (第5版 2026/2/9): edge contour removed before 楕円フィッティング, 凸包 for embryo parts | no ; fits the whole contour | software wins; whether done elsewhere (e.g. ) not traced | to decide |
| C-18 | Multi-well view → "no well" in time-lapse | — (earlier software: "well found") | fails when a second well is visible enough; one detection per well | open (Inference (medium): error rate not measured) | AIIC (measurement) |
| C-19 | OP-4: iterative well-centre search | the PL-BrSE 2026-11-09: and the iterative search removed with the Lattice Hint; then "software wins" | removed ; `EnableIterativeWellSearch` (default 0), still in code | open (not closed): does "removed" mean "not used / not tested"? | the PL-BrSE |
| C-20 | Machine INI keys renamed / removed | machine `ImageProcessing.ini` files with old keys | `EnableWellSearch` → `EnableIterativeWellSearch`; `CoverageLo` → `ArcSpanLo[WellDetectionEx]` keys no longer read; 4 new keys written only when the INI is missing | open: tuned values silently fall back to defaults | the PL-BrSE / AIIC ( 2026-11-06); the PL-BrSE / AIIC / ASTEC (section label, 2026-11-13) |
| C-21 | AST-102 FixSpec vs code | FixSpec F102-6: flags `Enable_AS-LeveledDetect`, `-SequentialDishFit`, `-ParallelXYMove`, `-RetryFailedWell`, default 0 = old flow; F102-2 4-level detect; F102-3 refit after each well | 5 other flags, all read default 1 ; no leveled detect; refit only for the retry | software wins; F102-2 ❌, F102-3 ◐ | to decide |
| C-22 | `DetectMethod` default and ComLog (repo doc) | §6.3 / §6.6: missing key = 1; not written to ComLog | read default and fallback 2 = AI ; logged (`:789:952`) | software wins | — |
| C-23 | Phase 2 report detection order; owner of the tangential detector | report: lightweight AI → FJS new OpenCV → old OpenCV | `DetectMethod` 2 AI (default) → fallback 1 tangential → 0 legacy (Suy luận (cao / vừa) mapping) | open: owner of `TangentialEmbryoDetector` not in the KB | AIIC |
| C-24 | judges the AF slice at its nominal Z | — | AF result Z includes interpolation + `AfCalibSlicetlw` comment) | open (Inference (medium)) | AIIC |

## continuous-Z (takt) capture

| ID | Topic | Document says | Delivered software | Status | Who answers |
|---|---|---|---|---|---|
| C-25 | Takt constants in the repo doc | : U 0.6, V2 "bản giao `false`" | U = 1, approach margin 0, V2 alternating scan ON | closed: software wins (the PL-BrSE 2026-11-09 | — |
| C-26 | No-focus utilisation U = 0.8 | BD §4.3 / DD-STG Q2: 880 Hz, 0.45 s | U 0.8 since a later source → 704 Hz, ≈ 0.57 s; reason not in code | open | the PL-BrSE / AIIC / ASTEC (section label) |
| C-27 | Backlash with margin 0 and alternating scans | header comment: reach the bottom from the scan direction to take up backlash | margin 0 + reverse scans in V2 | open (Inference (medium)) | AIIC (measurement) |
| C-28 | Frame rate and unused takt clamp | DS652 3.1.9: max 21.95 fps with shutter ≤ 40 ms; DD-STG plan 22 | plan 22, camera ≤ 21.95; clamp in needs , never passed | open: intended? | to decide |
| C-29 | Real Z vs nominal Z of takt shots | DD-STG Open Items 6–7 (N3) | shot time computed from planned Z; recorded Z = planned Z | open | to decide |

## XYZ stage and motor

| ID | Topic | Document says | Delivered software | Status | Who answers |
|---|---|---|---|---|---|
| C-30 | Motor RS-485 parameters | VN-MotorXYZ flowchart note: 9600 / "23 400"; DS610 / DS652: not stated (9600 bps belongs to 培養A Modbus) | 230400 bps, 8E1 | software wins | — |
| C-31 | Z stage / Z motor model, Z max speed | VN-MotorXYZ §8 text vs Pulstec image: ZA05A-W2C01-1Q vs ZA07A-W2C02; AZM24AK vs PK544PMB; 2.5 vs 1.25 mm/s (doc vs doc) | code limit 10000 Hz = 2.5 mm/s | **answered** by ASTEC Q&A (file 2026-05-20): Z stage ZA05A-W2C01-1Q, motor AZM24AK, 2.5 mm/s "(?)" = code limit; ZA07A / PK544PMB / 1.25 mm/s = older Pulstec image values (KB 2026.11.16-13); only the "(?)" on 2.5 mm/s remains | ASTEC (the "(?)" only) |
| C-32 | 028Eh accel / decel unit; comm parameters 1386h / 1388h / 138Ah | VN-MotorXYZ §9: "currently second" | code reads 028Eh once per driver and converts for its unit (kHz/s / s / ms/kHz; fallback kHz/s on read error) ; real values on the machine unknown | open question (verify on the real drivers) | to decide |
| C-33 | VN-MotorXYZ design items #2–#18 | EvacuateZHome = Z home; speed profile per mode with 台形 / 矩形; speeds in maintenance / factory files; 押し当て origin; X ±220 / Y ±15 mm; jog = position control; READY at 0179h; 38 / 30 / 7 function tables; "Motor move flow" | Z evacuation > 22 mm XY moves; 台形 / 矩形 not sent; factory only; ZHOME; X 0–444 / Y 0–31.6 / Z 0–2.5 mm; push-motion jog; DCMD-RDY 017Dh; changed signatures; added steps | software wins | — |
| C-34 | HM-60262E page numbers cited by VN-MotorXYZ | VN-MotorXYZ §9: p.313, 312, 298, 411, 133, 212 | PDF in : DD p.272-281 / 342, ZHOME p.71 / 262, 028Eh p.388 (doc vs doc) | closed: use pages | — |
| C-35 | Z direction vs optics | — (the PL-BrSE 2026-11-05: light above the dish, camera / objective below) | whether Z + moves the optical unit up and whether the light moves with it: Suy luận only | open question | ASTEC |
| C-36 | Z evacuation / interlock values | no design document or manual source in the KB (software comment once said "old app TL-4.exe") | 22 mm / Z 200 step / interlock 3 mm; 12000 > 10000 | open | AIIC (interlock vs max step); source: to decide |
| C-37 | Unknown alarm code | HM-60262E alarm reset rules | a later source: the alarm of an unknown code is reset on **all 3 axes** and the caller still reports the failed move (; `:804`); until a later source X / Y did not reset, only Z did | open | AIIC |
| C-38 | Motor power check / worker retry | DD-STG Open Items 4–5; comment says the power state is checked | declared, not defined; retry for every `false`, no alarm reset / ABSPEN check after power cycle (◐ since a later source) | open | to decide |
| C-39 | ID share on the AZ mini drivers | VN-MotorXYZ: shared ID "15", set by the assembler (assumption in the file); HM-60423J p.26-28 example 15 | ID share not used by code; installed switch settings not documented | open | to decide |
| C-40 | Motor speed-range text | DS651 4.36, GCRS 3.37 / 3.53: 「Y 軸：10000、Z 軸：2500」 without lower bound, reused for accel / decel (unit unclear) | defaults and ranges in (match PARAM-DB) | software wins | — |

## focus stacking (深度合成) and tone curve

| ID | Topic | Document says | Delivered software | Status | Who answers |
|---|---|---|---|---|---|
| C-41 | `[FocusComposite][Sharpness_*]` INI values (AST-73 F73-4) | `ImageProcessing.ini` keys exist; DS651 7.15 / DS652 2.3.5 | composite worker creates its own `ImageProcessor`, which never loads the INI (; only ) → struct defaults (per mode since a later source) | ◐ open (decision Q6: describe as code) | to decide |
| C-42 | Stacking method | DS652 2.3.5: per pixel the image with max 焦点合成指数; shift to image-1 well centre | ECC affine alignment + weighted average of all images | software wins | — |
| C-43 | `ImageProcessing.ini` names and meanings | DS651 7.15 vs DS652 2.3.x: FocusComposite / CompositeAlgorithm vs FocusCombine / CombineAlgorithm; `WindowSize` 0 = 8 近傍 vs 3×3; CenterInterporate options; MaskTarget values; OpenProcCount; typo "FilterKerne" (doc vs doc) | `WindowSizeMaskTarget` 1 and 2 behave the same | software wins | — |
| C-44 | `BrightnessDifference` meaning | DS651: 焦点合成指数計算用の輝度閾値 · DS652 2.3.5: フォーカス輝度差 (n) (doc vs doc) | `[JustFocus] BrightnessDifference` (values: C-50) | to decide (wording) | to decide |
| C-45 | Delete slice images | old Excel: maintenance setting | `TL-4.ini DeleteSliceImage` | software wins | — |
| C-46 | Sharpness default OFF | AST-73 FixSpec open points 1–2; DD-FST Open Item 6, BD Open Item 12 | default OFF; old DishInfo / meta without the key → OFF, so images are no longer sharpened as before | open: decision | ASTEC ("decision Astec") |
| C-47 | AST-73 F73-8, F73-11, F73-10 | AST-73 FixSpec | global `QThreadPool` + nested `QtConcurrent`; JPEG write result not checked, slices still deleted; written from parallel lambdas | open (❌) | to decide |
| C-48 | Tone curve template C changed | `ToneCurve_C.ini` template (resource) | template values changed (e.g. Input-016 11 → 8); copied only when the runtime file is missing → installed PCs keep the old C curve | open | to decide |
| C-49 | Focus stacking OFF vs Engine input | II Engine V1 reads only `NN_00.jpg` | TL4 saves `NN_01.jpgtlw` `:1991`) | open (Inference: V1 finds no image) | AIIC / Khối 3 / Astec (section label) |

## settings, INI files, install and versions

| ID | Topic | Document says | Delivered software | Status | Who answers |
|---|---|---|---|---|---|
| C-50 | `[JustFocus]BrightnessDifference`, `FittingDataSize`) | PCU-ADJ 2.38 and installer `Config.json iniFileChecks`: 5 / 3 | loader default 0 / 1 when the key is absent ; struct 5 / 3; INI value wins when present | open: which INI files the installer payload ships | Khối 3 |
| C-51 | Installer / procedure INI values vs code defaults | `Config.json`, PCU-ADJ, SETUP-LEGACY: `[CAMERA] Exposure` 5000, `COM-Number` 3 | code defaults Exposure 4500 , COM-Number 1 (clamp 1–256). KB-internal: lists exposure 5000 as "equal to code" citing the PCU-ADJ INI value | open; KB page wording to fix | Khối 3 (installer payload); KB fix: to decide |
| C-52 | TL-4.ini rewrite at exit | installer check expects `MarkE-*` keys | TL-4.ini truncated and rewritten with known keys only at exit (, `:305-308`), no truncation then | open (Inference: re-check would report keys missing) | to decide |
| C-53 | Installer check list incomplete | `Config.json iniFileChecks` | no entry for or the 4 new `[WellDetectionEx]` keys | open (Inference (medium)) | to decide |
| C-54 | OpenCV version | DS610 3.8: 4.5.4 · DS652 2.3.1: 「4.5.0 以降」 · PCU-ADJ 2.33 / `Config.json` version list: `opencv_world470.dll` | : OpenCV 4.12 EXACT, deploys `opencv_world4120.dll` | software wins; `Config.json` list looks stale | to decide |
| C-55 | Qt version | Three versions in the sources: ENV-SETUP setup sheet and the TL4 installer staging default: Qt 6.10.2 · DEV-PC development PC list (2026-11-18): Qt 6.9.3 with Qt Creator 17.0.2 Enterprise ([dev-pc-config.md](../../shared/knowledge/external-docs/dev-pc-config.md)) · TL4 MSI build guide: the build machine uses Qt 6.9.1 for all 3 apps | Local Qt Creator kit and the translation tool settings: 6.9.1 | open (release version) | BD §9 "to confirm" (no owner) |
| C-56 | Install folder | DS651 1.11, PCU-ADJ 2.27: `C:\Astec\TL-4` | MSI `{installDir}` chosen in the wizard; task XML template `C:\TL-4\…`; data folder `C:\ProgramData\Astec\TL-4` same in both | software wins | — |
| C-57 | INI folder | DS652 2.2.1 / 2.3.2: `D:¥TL-4Para` · DS651: `C:¥ProgramData\Astec\TL-4` (doc vs doc) | — | closed: code (the PL-BrSE 2026-11-06 "C: đúng") | — |
| C-58 | NAS folder name | DS651 1.11: `CCM-iBIS` · DS651 4.7, 4.38.1: `CCM-CHRONOS` (doc-internal) | not checked in the KB | open | to decide |
| C-59 | — | software comment and : disabled by default | committed `true` a later source … a later source → every delivered build wrote TLTIMING rows | ✅ resolved a later source: constant removed, switch = `TL-4.ini [PARAM] EnableTLTimingLog:181`; ); repo doc not re-checked | the PL-BrSE / AIIC / ASTEC (section label) |
| C-60 | — | release value `Param` | `Param-dev` | open (release check) | BD §9 "to confirm" (no owner) |
| C-61 | meaning | DS651-5 7.13: until オートフォーカス is complete | key name says AutoSearch; what the code waits for not traced | open | to decide |
| C-62 | Other `ImageProcessing.ini` defaults | SETUP-LEGACY / DS652: `[MarkEDetection][BrightnessJudgment]` 未定 | struct 2, 2000000 / 1450000 (unused); `JudgmentThreshold[WellDetection] JudgmentAreaHi`, `[EmbryoDetection]` values) | software wins (doc); loader vs struct: to decide | to decide |

## errors, messages, logs

| ID | Topic | Document says | Delivered software | Status | Who answers |
|---|---|---|---|---|---|
| C-63 | `CvsFcFail` (MSG041204) | registered as a dialog; DD-FST once said "dialog" (corrected) | raised log-only | open: intended? | Khối 3 |
| C-64 | Error-code table coverage | DS651-5 9.1 ends at 3-0F-89 / 3-10-29 / 4-08-75 / 4-10-13 | code also has `030F90`–`030F99`, `031030`–`031039`, `040876`–`040879041010` is in the table (4-10-10, p.209; corrected KB 2026.11.16-10); full count C-158 | software wins | — |
| C-65 | Manual code notation and typos | MANUAL-CHRONOS: softwares with / without dashes, dropped zero; 遮断回路異常 `408320`; memory anomaly `40827` | 6-digit hex strings; `040820`; `040821040872040827` = Drawer-5 over-temp) | software wins (Inference: manual typos) | — |
| C-66 | Code format | DS610 13.1: `AA-BB-CC` (AA 1–6 categories) | `AABBCC` hex strings in | software wins (notation only) | — |
| C-67 | MSG040106 reused | text "Camera different" | also raised for low GigE link speed ; MSG04120B–D no JA translation | open | to decide |
| C-68 | DishInfo section name | BD §4.3, CTX-v02: `[TIMELAPSE]` | `[TIME_LAPSE]` | software wins | — |

## culture part (incubator), boards, parameters

| ID | Topic | Document says | Delivered software | Status | Who answers |
|---|---|---|---|---|---|
| C-69 | Culture-part default values | DSD0011 パラメータ (MD09-DSD0011M-0, 2025.12.10), firmware defaults: PID 3.0 / 40.0 / 0.60 / 0.80; CO2 15.0 / −0.8 / 0.04 / 0.07 / 10 / 1; O2 1.0 / 0.04 / 0.07; drawer over / under 0.3 °C; CO2 / O2 concentration ±0.5 %, delay 5 min; ADC-reset flow delay 240 s; HW Ver1 pressure changeover delay 5 min | PC-app defaults of the delivered software: PID 1.0 / 30.0 / 0.1 / 0.1 (chamber 2: P 20.0 / I 0.3; surround target 30.0, anti-reset 2.0); CO2 16.0 / −0.6 / −0.02 / −0.04 / 3 / 3; O2 0.2 / 0.00 / 0.02; ±0.2 °C; concentration ±0.2 %, delay 1 min; flow delay 60 s; pressure changeover delay 2 (unit seconds per the software comment, written raw to the board). Same in both: overflow 760 ml/min / 60 s, underflow 60 / 60 s, calibration 60 s, valve resume 180 s, O2 calibration 20.8 %, targets CO2 6.0 / O2 5.0 %, pressure threshold 0.035 MPa (= 35 kPa). PARAM-DB matches the software. Which value ends up on the board depends on what the app writes (not verified) | software wins | to decide |
| C-70 | HW Ver1 alarm defaults | DSD0011 / DS653 3.1.23.9: Ver1 alarms default OFF until the app supports them | Every alarm defaults to ON in the software defaults; the HW Ver1-only alarms are written to the board only when the culture board reports HW Ver1 | software wins | — |
| C-71 | DSD0011 / DS653 internal differences | DSD0011 パラメータ vs メモリマップ comments (CO2 cycle 15.0 vs 10.00 s, P-threshold −0.8 vs −0.30 %, output 10 / 1 vs 30 / 10 %, overflow 760 vs 100 ml, pressure delay 5 vs 1 min); DS653 3.1.19 128 KB vs DSD0011 256 KB (doc vs doc) | — | open (doc vs doc) | to decide |
| C-72 | Pressure sensing device | SYS (2025-04-15): pressure switch ISE10-M5-A-MG, NPN, changeover via the auto-loading board · DE63001 3版 / DS653 3.1.23.4: analog sensor PSE540A-R06 via the A-board ADC, firmware changeover (doc vs doc) | pressure value, threshold, delay, main / spare in `IncubatorMemoryMap`; port names main / spare (SYSREQ: ports 3 / 2 / 1) | software wins (sensor version; switch text superseded) | — |
| C-73 | UART channel numbers | DS653: SCI0 / SCI2 · DE63001: TXD0 / TXD7 (doc vs doc) | firmware, not in PC code | open (doc vs doc) | to decide |
| C-74 | USB-IO CDBUS0 / DDBUS0 handshake | MD09-DS61001M-3 p.25 vs connector table vs FW §3.1.17.1 disagree (doc vs doc) | hybrid handling | open: confirm with HW / firmware spec | to decide |
| C-75 | PARAM-DB (ASTEC, 2026-08-26) vs code | stage 目標温度 30 with range 35–39; 深度合成 2 cell… スライス枚数 1 / 厚さ 1; gas cylinder "O2"; changeover delay min 0.01 s; coordinate defaults 0; manual Stage Z upper 999999; camera / monitor / motor type `A`; no `ALARM-SHOT_LED_LIMIT` / | `{30.0, 20.0, 40.0}`; slice `{3,2,5}`, thickness `{2,1,10}-Sharpness{0,0,2}`; code-only sections | software wins | — |
| C-76 | PARAM-DB open items | parent document of 別紙03 and the promised database list; フローセンサー異常 上限 `OFF` (typo?); sensor-error thresholds blank; language list 検討中 | — | open question | ASTEC (parent doc: "ask ASTEC"); others to decide |
| C-77 | PARAM-DB ASTEC requests and red cells | column K: per-drawer X limits instead of 999999, user search reference, 清掃モード, ガスボンベ設定, app exit shuts down PC, gas-guard switch, version display removed; red cells: new limits | upper limit 999999 still in code ; has no handler ; other requests not checked | open (pending) | FJS (Khối 3) to propose the red-cell limits; 清掃モード "spec details to follow" (K141–K142, no owner named) |
| C-78 | 150-well limit for 高画質撮影 (KB-internal) | MANUAL-CHRONOS page: "not verified in software (grep found no matching constant)" · DS651-5 page: limit = default 150 | used in and others | closed in code; wording to update | to decide (KB fix) |
| C-79 | Exposure range | MANUAL-CHRONOS p.67: minimum 0 | maintenance spin box 1–40000 (; 40000) | software wins | — |
| C-80 | Gas purity | TRANSPORT notes: N2 ≥ 99.99 % · MANUAL 11.1: N2 ≥ 99.997 %, O2 ≤ 20 ppm (doc vs doc) | not in code | open (doc vs doc; manual is later and more specific) | to decide |

## screens and document set

| ID | Topic | Document says | Delivered software | Status | Who answers |
|---|---|---|---|---|---|
| C-81 | Screen baseline GCRS vs DS651 | GCRS Rev.02 (no date): AutoFocus / manual-focus buttons, focus-stacking button visibility, no サーチ基準位置設定5, no Sharpness, dish-in on the **left** screen · DS651 第5版: dish-in on the **right** screen (doc vs doc) | which one the latest code follows: not checked | open question | to decide |
| C-82 | System requirement revision cited | DS652 1.7: TD210209R02 · DS652 3.1.3: TD210209R01 20220630 (doc-internal) | — | open (doc) | to decide |
| C-83 | Legacy statements in DS652 | 「カメラ番号とドロワー番号は共通」 vs one optical unit over all wells (DS610 2.1.1); 第3版 date "2024.2.5" (likely 2025.2.5) | one stage / camera for all drawers | software wins (Inference: legacy text) | — |
| C-84 | Installer / uninstaller files | `Config.json` references `UsbSelectiveSuspend.task.xml`; stops process `OverlayMonitor` | file not in nor in the payload; installed exe is `WndMessenger.exe` | open (Inference: WndMessenger not stopped) | to decide |
| C-85 | MSI version scheme in installer READMEs | : | build scripts use `a.b.c` (4th segment 0) | software wins (doc stale) | — |
| C-86 | PWatchDog started twice | MSI Startup shortcut + scheduled task `AppStartup` | lock file prevents a second instance | open: by design or accident? | to decide |
| C-87 | Provisional values in code | — | IncubatorA boot wait 30 s ; 3 marked provisional | open | to decide (cable-pull test, 📌 P9) |
| C-88 | Trace document meaning | SW-TRACE: 「IDの紐付クラスCのみ」, A / P suffixes, grey cells; TL4 safety class not stated | no code-level trace | open question | to decide |
| C-89 | ASTEC procedure vs workspace flow | AP15-04-R04: QF269–QF284 records, QF275 detailed design | workspace card / ticket flow (`AGENTS.md`) | open: map to QF forms only when a deliverable for ASTEC asks for it | to decide |
| C-90 | SD830 document in the TL-4 folder | SWDD-MD14 (MD14-DS65301M-0, 2026-03-10) describes SD830 firmware | none of its classes in the TL4 tree | **closed 2026-11-14**: the PL-BrSE in 1.2_UpdateDocs "Bỏ khỏi KB" → not in the KB (same as the 2026-11-03 SD830 precedent) | the PL-BrSE |
| C-91 | Replacement PC | PC-SPEC: 2 configurations, no choice stated; date 2026-10-01 (folder) vs 2025-11-27 (metadata) | — | open question | to decide |

## AIIC design documents (BD / DD) vs code

| ID | Topic | Document says | Delivered software | Status | Who answers |
|---|---|---|---|---|---|
| C-92 | BD / DD baseline | History: BD rev 0.02, DD rev 0.03 (2026-11-04) were held on the software of early November 2026 by the PL-BrSE 2026-11-04 ("tạm thời chờ, đợi update nhiều mới update"). Current: BD + DD-STG / ASR / AF / FST **rev 0.04**, first built 2026-11-18 on 8e7f3a0545, rebuilt 2026-11-26 on the TL4 source of that day (TASK-20261126-04), `*_20261126.xlsx`, 10 files (internal `_NoiBo` + customer edition). Internal only, not sent to ASTEC (user 2026-11-19). Rev 0.03 of 2026-11-16 was an intermediate BD, superseded | Software newer than the source of 2026-11-26 (accumulated impact per version: AF value 0 / pitch 2 µm / `[CenterSlice]` 87 keys; ASR well-detection rebuild, AI 0.6, `ArcSpanLo`; STG Z evacuation, Modbus checks, U 0.8; FST Sharpness defaults) | open: when to update rev 0.04 to newer software, and when to send to ASTEC | the PL-BrSE |
| C-93 | DD-FST source sheets (KB-internal) | Old KB index: DD-FST was built in rev 0.03 (2026-11-04, sheet D-FST-05) and is part of rev 0.04 (2026-11-18 and 2026-11-26) | BD rev 0.02 text: "DD TL4-FST has no sheet set yet" | answered by the document history: the rev 0.02 sentence is outdated ([aiic-basic-design.md](aiic-basic-design.md)) | — |

## Design documents read in depth (2026-11-16)

| ID | Topic | Document says | Delivered software | Status | Who answers |
|---|---|---|---|---|---|
| C-103 | Culture board memory-error channels | DS653 §3.1.21.1: 2 channels (board A, board B) | Ch1 + Ch2 for board A, Ch3 for board B | software wins; meaning of Ch3 open | to decide |
| C-104 | Firmware update memory sizes | DS653 §3.1.19: IPL / MFW "128KB" and "256KB", 384 KB receive buffer | DSD0011: 256 KB each, RAM 0x0–0x3FFFF, FPGA save 0xFFD00000 + save area 0xFFE00000; PC code carries no sizes | document vs document | to decide |
| C-105 | Concentration check start (inside DS653) | §3.1.18: over / under-concentration checks start 10 min after start | §3.1.21.3 table marks CO2-over and O2-under checks before 10 min (after the 5 / 7-min wait, note ※5) | inside the document | to decide |
| C-106 | Board-PC temperature threshold | DS652-4: `DeviceControl.ini [Board-PC] CpuTempThreshold` 70 | not read; code uses `TL-4.ini [PARAM] PcUnitOverTemp` 70.0 | software wins | to decide |
| C-107 | Automatic slice-interval adjustment | DS652-4 §3.1.6 | no INI key or code found | not in code (open) | to decide |
| C-108 | Firmware update order | DS610 §5.7.2: B FPGA → B IPL → B MFW → A IPL → A MFW → PC software | `FPGA` ; PC software separate (MSI via AutoUpdate) | software wins; reason for the order open | to decide |
| C-109 | Pause / resume operation | DS610 §6.3 ※3, §6.8: tap paused drawer → resume dialog; pause opens the drawer | tap → ImageCheck; PAUSE / RESUME toggle button; drawer open is a separate button | software wins | to decide |
| C-110 | Drawer ini location | DS610 §6.6: `root\CCM-iBIS\Drawer\<serial>\Drawer○○.ini` | `<save folder>UnitInfo\<serial>\Drawer<NN>.ini` + local | software wins | to decide |
| C-111 | Empty wells in time-lapse | DS610 §6.7 / §7.7: all wells shot; detection on non-saved wells, new embryo → event | wells that are not WithEmbryos are skipped ( 1713-1718: returns for a well that is not WithEmbryos) | software wins; open: intended? | to decide |
| C-112 | Focus-stacking slice range | DS610 §6.14 / §7.3: 1～21 slices, 1 µm units | slice 2–5 (default 3), pitch 1–10 µm (default 2) | software wins | to decide |
| C-113 | Auto-start default | DS610 §6.6: OFF | ON, 60 s (10–180 s) | software wins | to decide |
| C-114 | Sampling mode / Network setting screens | DS610 §6.3, §6.11, §6.13: exist | no PC start path / no Network page | software wins | to decide |
| C-115 | Overlay monitor flow | DS610 §2.1, §5.3: SW3 monitors usage and tells SW1 to reboot | UWF event tasks → `WndMessenger.exe /APP | /WIN`; night-time restart rule 23:00–06:00 | code wins |
| C-116 | SOUP list | DS610 §3.8: PnPUtil, netsh, wevtutil | PowerShell `Get-WinEvent`; no netsh / PnPUtil call in source | software wins | to decide |
| C-117 | SW1 start and alive monitoring | DS610 §5.1.5, §12.3: Task Scheduler starts SW1; restart when the process disappears | the scheduled task starts the watchdog program (Pwatchdog.exe), which launches TL-4 and also kills and restarts it when the heartbeat is missing | software wins | to decide |
| C-118 | Encryption | DS610 §5.1.2: ChaCha20 | PEncrypt library; algorithm not visible in source | open | to decide |
| C-119 | PC software update | DS610 §5.7.8: UWF off → reboot → update → UWF on → reboot, batch for SW2 / SW3 | `AutoUpdate.exe` + MSI + `StateUpdate.ini` | software wins | to decide |
| C-120 | Level of notices | DS610 §10.1, §10.12, §10.14: camera communication, NAS save, PC temperature / fan = 異常通知 (notice) | `CamComFail` MSG040107, `NASErr` MSG030102, `NASWriteErr` MSG030103, `PCTempErr` MSG041131 registered as `Caution` (alarm) | software wins | to decide |
| C-121 | Notices 10.3–10.6 display | DS610 §10.3–10.6: dialog with thumbnail + サーチ button; images to 隔離フォルダ | `ShowNotification` + `AutoClear`, no dialog; 隔離フォルダ not found by name | software wins; isolation folder open | to decide |
| C-122 | Temperature PID defaults and cycle | DS610 §8.3.3 / §8.3.1: Kp 40 / Ki 0.6 / Kd 0.8 / r 0.33; cycle 0.5–10.0 s (CO2 / O2 cycle 1–20 s) | Kp 30.0 / Ki 0.1 / Kd 0.1 (chamber 2: 20.0 / 0.3), cycle default 1.0, 0.5–20.0 s | software wins | to decide |
| C-123 | Event code format and log | DS610 §13.1: `AA-BB-CC` (e.g. 5-18-02 drawer-2 over-temp, class 5 = 培養FW); CSV log | `MSG0nnnnnEventLog.lgev`, CSV only on export | software wins | to decide |
| C-124 | Alarm lamp | DS610 §9: lamp blinks 2 Hz | PC sends ; whether the board blinks it is open | open | to decide |
| C-125 | Drawer left open alarm | not in DS610 | MSG04088F–MSG040898, delay 15 s (code only) | software wins (code-only item) | to decide |
| C-126 | Drawer○○.ini location (inside DS651) | DS651-5 1.11: `NAS¥CCM-iBIS¥Drawer¥△△`; 4.4: `root\CCM-CHRONOS\UnitInfo\△△\Drawer○○.ini` | `<image root>\UnitInfo\<serial>\DrawerXX.ini` = 4.4 | software wins; 1.11 outdated | to decide |
| C-127 | Network setting / sampling mode screens | DS651-5 3.2, 4.5, 4.8, 4.4 (13) | no page in the tree (see C-114) | not in code; open: intended removal? | to decide |
| C-128 | Drawer tile colours | DS651-5 4.4: fixed カラー1 (drawers 1–5) / カラー2 (6–10) | user "Drawer Color settings" page (default `#F8D3E7`) | not traced | to decide |
| C-129 | Hold-repeat of ± buttons | DS651-5 4.10, 4.18: 2 s hold → 0.1 s repeat | hold delay 1000 ms | software wins | to decide |
| C-130 | Log screen constants | DS651-5 4.12–4.14: 470 records / screen, 15 event rows | not found | not verified | to decide |
| C-131 | Playback fps | DS651-5 4.17: target 30, required 20 fps | 20 fps if fewer than 30 frames, else 30 | software wins | to decide |
| C-132 | Forbidden characters in 患者ID | DS651-5 4.18: `: * ? " < > | ` | also `\` and | code wins |
| C-133 | Camera-correction Sharpness | DS651-5 4.21 rows; TL-4.ini Sharpness 未使用 (7.13) | spin box default from `camera_Params.sharpness` | effect not traced | to decide |
| C-134 | Maintenance / factory menus | DS651-5 4.25, 4.36, 4.40: maintenance motor-speed page; factory software update + close app | no maintenance motor page; no update / close in factory menu; code adds Gas supply, Test mode, Barcode | software wins | to decide |
| C-135 | Span / offset / parameter ranges | DS651-5 4.27, 4.28, 4.43: 0–10 (O2), 0–99 (O2 0–90), 0–999 | O2 span 0–25; parameter default 1.0 (0.0–2.0); flow offset −999–999 | software wins | to decide |
| C-136 | Time-lapse / stacking stage table | DS651-5 4.29, 4.30: one field group, init 1, range 0–100000 | six stages; 1Cell time 999 (0–999), slice 11, thickness 10 (see C-112) | software wins | to decide |
| C-137 | スライス厚さの自動調整 | DS651-5 4.29 (8): UI item, init ON | no maintenance UI; default 0 | software wins | to decide |
| C-138 | Search reference position flow | DS651-5 4.31–4.34, 4.44–4.47: 設定1 (A-1) → 2 (E-5) → 3 → 4 (→ 5) | first / last / optional third corner → grid → per-well, bilinear interpolation, ALL-drawers mode | software wins | to decide |
| C-139 | Coordinate defaults | DS651-5 4.35, 4.48: init 0 | `DefaultCoordinateTable` values | software wins | to decide |
| C-140 | Other settings defaults | DS651-5 4.38.1: touch 50, backlight 50, NAS folder `…\CCM-CHRONOS\` | touch 26, backlight 150, `…\Public\CCM-CHRONOS\` (see C-113 for auto start) | software wins | to decide |
| C-141 | Stage-box temperature | DS651-5 4.41: one set-temperature range 35.0–39.0 | stage box target 30.0 (20.0–40.0) | software wins | to decide |
| C-142 | Gas control defaults | DS651-5 4.42: cycle 10.0, P high / low 30 / 10, hysteresis 0.04 / 0.07, threshold CO2 −0.8 / O2 1.0, factory span 0–99, [V] | CO2 16.0 / 3 / 3 / −0.02 / −0.04 / −0.6; O2 10.0 / 30 / 10 / 0.00 / 0.02 / 0.2; factory span 0.0–2.0; [mV] | software wins | to decide |
| C-143 | Motor speed settings | DS651-5 4.49: init 0; separate accel / decel for all modes | non-zero defaults; Jog / Origin one combined time and mode | software wins | to decide |
| C-144 | Alarm setting targets | DS651-5 4.50: 16 target groups, threshold / delay | + stage box, CO2 / N2 pressure, drawer left open, shot LED limit; extra columns count time / method / auto start | software wins | to decide |
| C-145 | Shooting delay / factory other | DS651-5 4.52: Move / LED 100 / 100 | 0 / 0; code-only Focus Stacking Button | software wins | to decide |
| C-146 | Alarm display mute | DS651-5 6.1: press the alarm display | 2 s press-and-hold | software wins | to decide |
| C-147 | Data-log CSV | DS651-5 7.3: one CSV, 14 columns | separate Temp and Gas CSVs (Gas: control + monitor CO2 / O2) | software wins | to decide |
| C-148 | Event-log CSV | DS651-5 7.4: software-first column order | `Date,Time,Status,Event,Code`, code as `AA-BB-CC`, UTF-16LE | software wins | to decide |
| C-149 | Gas log file version | DS651-5 7.11.2: v100, CO2 / O2 | v101, + monitor CO2 / O2 | software wins | to decide |
| C-150 | Event-log status list (inside DS651) | DS651-5 7.12: 1 / 2 vs 0–3 | 0–3 + ONLY_LOG 4 | inside the document | to decide |
| C-151 | Param file folder | DS651-5 7.8–7.10: `…¥TL-4¥Param` | `…¥TL-4¥Param-devParam` at release) + copy on D: | software wins | to decide |
| C-152 | Motor speed storage | DS651-5 7.9: in the maintenance file | factory level only | software wins | to decide |
| C-153 | TL-4.ini keys not read | DS651-5 7.13: ShotLedLimit / ShotOneWellTime / MarkE-* in TL-4.ini | not read; ShotLedLimit is a factory alarm | software wins | to decide |
| C-154 | DeviceControl.ini keys | DS651-5 7.14: ForceInterval1Minute forces 1 min; Camera keys 未使用 | ForceInterval1Minute no effect; Camera keys used | software wins | to decide |
| C-155 | ImageProcessing.ini keys | DS651-5 7.15: keys / ranges / defaults | differences listed in the sub-page 7.15 | software wins | to decide |
| C-156 | Language package | DS651-5 7.7: language INI with strings | `.qm` + font INI under | software wins | to decide |
| C-157 | Drawer ini content | DS651-5 7.2: MarkEWell-*, Well(*-*), DrawerStatus 0–6 | no MarkEWell, + CompletedTime, + Sharpness, status 7 / 8 | software wins | to decide |
| C-158 | Error-code table rows | DS651-5 9.1: 700 rows | 698 in common; 2 doc-only (`2-01-111201000A`, `030130–35`, `030F90–99`, `031030–39`, `04010B–0D`, `040876–04089D`, `041132–3B`, `041206–0D`) | software wins | to decide |
| C-159 | Alarm list (inside DS651) | DS651-5 ch.6: 22 alarms | 7.10 / 9.1 / code have more (stage box, ADC reset, pressure …) | inside the document | to decide |
| C-160 | Stage step comments (inside code) | — | comments say "4 steps per mm" / "1 step per mm" while the values fit 4.0 / 1.0 µm/step ; 12000 (`:89:79`) | code comments only (no behaviour claim) | to decide |
| C-161 | Step ↔ µm per axis | earlier FJS reading: one lead for all axes, 0.25 µm full-step, 1.25 mm/s | ASTEC: "changed" — X 0.004 / Y 0.001 / Z 0.00025 mm per pulse = code 4.0 / 1.0 / 0.25 µm/step | closed (customer answer = code) | — |
| C-162 | Stage travel range | ASTEC Q&A: X ±220, Y ±15 mm (no Z) | code 0–444 / 0–31.6 / 0–2.5 mm | software wins (same span, different zero) | — |
| C-163 | Origin handling | old Excel: 押し当て / origin return; ASTEC Q&A: preset once, no homing at each start | no start-up homing; ZHOME on request after ABSPEN check (; failure result `PositionNotSet`) | closed (customer answer = code) | — |
| C-164 | ImageProcessing.ini values | ASTEC list 2026/2/20: well AreaLo 1400000, PerimeterLo 3500, JudgmentThreshold 0, CloseProcCount 20, CenterOffset 1000; MarkE 800000 / 500 | code defaults = install baseline: 1500000 / 4000 / 30 / 0 / 0; MarkE 1450000 / 4500 | software wins as default; shipping value open | ASTEC |
| C-165 | TL-4.ini shipping values | ASTEC list: 17 keys differ (e.g. PcUnitOverTemp 110, NasRemainError 102400, FirstShotTime 1, UseDummyNas 1) | code defaults 70 / 300000 / 15 / 0 | software wins as default; UseDummyNas 1 to confirm | ASTEC |
| C-166 | INI keys listed but not read | ASTEC list: ShotLedLimit, NasRemainWarning, ShotOneWellTime, CpuTempThreshold, MarkE-*, JudgmentCircleLvLo | not read by the code (see C-106, C-153) | software wins; future use? | ASTEC |
| C-167 | Alarm thresholds / delays | ASTEC list: drawer ±0.3, CO2 / O2 ±0.5 / 8 s, stage box delay 30 s, flow ADC delay 360 s | defaults ±0.2, ±0.2 / 1 s, 1 s, 60 s | software wins as default; shipping values typed at the factory | — |
| C-168 | Gas value units | ASTEC list: CO2 0.06 / O2 0.05, O2 span 0.208 (fraction) | code 6.0 / 5.0 / 20.8 (percent) | unit difference only (to confirm) | ASTEC |
| C-169 | Detection flags at shipping | ASTEC list (note 2025/11/26): ForceExecTimelapse 1, Enable_EmbryoDetect 0, Enable_WellDetect-TL 0 | code defaults 0 / 1 / 1 | shipping line to confirm | ASTEC |
| C-170 | COM number / camera exposure | ASTEC list: COM "●" (site) / Exposure 4500 | install baseline COM 3 / Exposure 5000; code 1 / 4500 (C-51) | software wins; baseline exposure differs from both | to decide |
| C-171 | Embryo-AF names in code comments (inside code) | — | enum / struct comments call value 0 "Center Slice 法（CenterSliceFinder）" ; more "Center Slice 法／膜エッジ法" comments , , , while value 0 runs membrane mới and `CenterSliceFinder` has no caller | code comments only (no behaviour claim) | AIIC |

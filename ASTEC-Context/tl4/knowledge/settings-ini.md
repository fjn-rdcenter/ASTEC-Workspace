---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-kb-tl4-settings-ini]
---
# INI settings for the imaging and shooting flow

Behaviour of the delivered TL4 software as read by FJS (source of December 2026), with the design documents where they agree. Differences with the old design: [design-vs-software](design-vs-software.md). Code-level detail stays in the code repository.

Scope: `TL-4.ini`, `DeviceControl.ini`, `ImageProcessing.ini`, tone curve files and the per-dish settings that drive stage, AutoSearch, AF, capture and stacking. Owner column: AIIC or Khối 3. Related: [autosearch](autosearch.md), [autofocus](autofocus.md), [continuous-z-capture](continuous-z-capture.md), [focus-stacking-tone-curve](focus-stacking-tone-curve.md), [xyz-stage-motor](xyz-stage-motor.md).

The customer INI description of 2025-11-27 (67 keys) was compared key by key with this page: [settings-file-20251127](external-docs/settings-file-20251127.md). Where they differ (for example `Exposure` 5000 there vs 4500 in the software; `[JustFocus]` 5 / 3 vs 0 / 1), the software wins. The old Pulstec INI list is in [ds651](external-docs/ds651.md) (reference only).

## Files and life cycle

All files are in `C:/ProgramData/Astec/TL-4/` (confirmed by the PL-BrSE, 2026-11-06). DS652's `D:\TL-4Para` is old.

| File | Loaded | Written |
|---|---|---|
| `TL-4.ini` | Once at start | Created with all defaults if missing. An existing file gets only its missing keys at load. **Fully rewritten at app exit.** |
| `DeviceControl.ini` | Once at start | New file: all keys. Existing file: only missing keys at each load. Camera identity (2 keys) is updated after connect. |
| `ImageProcessing.ini` | Once at start, by the main image processor only | Created if missing (UTF-16LE). Existing file: only missing keys at load, existing values kept. |
| `ToneCurve/ToneCurve_A/B/C.ini` | Each time an image processor is created | A missing file is copied from the built-in template; that run uses an identity curve. |
| `Setting_Default.ini`, parameter files (`.fcpm` / `.mtpm` / `.uspm`) in `Param-dev` (release: `Param`) | Start, on save | Setting levels Default → Factory → Maintenance → User → Running |

- Order at start: TL-4.ini → DeviceControl.ini → ImageProcessing.ini → setting levels. No reload while running: edit, then restart.
- The shooting worker keeps its own copy of `TL-4.ini [PARAM]` and of `DeviceControl.ini [Debug]` from start-up. Other users read the current values each time.
- **Fill missing keys at load**: a missing key is written with the default used for the read. Own values, out-of-range values, comments and keys the software no longer knows stay in the file. A key with an empty value counts as present. Key names are not case-sensitive. Each added key writes an info line `[section] key=value` to the debug log; a failed add (read-only file, rights) writes a warning, and the app runs with the default.
- Not written by either mode: the `DeviceControl.ini [Camera]` GenICam keys (PixelFormat … LineSource).
- **TL-4.ini exit rewrite**: at exit the file is emptied and only known keys are written. Unknown keys, comments and edits made while the app runs are lost. DeviceControl.ini avoids this on purpose. See C-52.
- No template of TL-4.ini, DeviceControl.ini or ImageProcessing.ini ships with the source (only tone curve templates). The installer checks a list of keys and expected values; the deployed `ProgramData\Astec` payload is not in the source. Installer values that differ from the software defaults are marked "inst." below (see C-51, C-170).

## TL-4.ini `[PARAM]`

"On/off" keys: 1 = on. See the open point about "any non-zero value".

| Key | Default | Range / check | Meaning | Owner |
|---|---|---|---|---|
| ShortenTaktTime | 1 | — | 1 = continuous-Z (takt) capture; top motor speed capped at 10000 Hz; label in AutoSearch ComLog. inst. 1. | AIIC |
| AF-ContinuousZSpeedUmS | 40 µm/s | ≤ 0 → MSG041206 at run time | Z speed during the AF scan. Above 2500 µm/s the stage refuses. | AIIC |
| AF-BottomToWell-A / -B | 80 / 130 µm | — | Embryo-AF window height (A = 25-well dish, else B) | AIIC |
| AF-Padding-A / -B | 20 / 20 µm | — | Margin below / above the window | AIIC |
| AF-BottomToWell-C, AF-Padding-C, AF-WellToEmbryo-A/B/C | 0, 0, 120 / 120 / 0 | — | Read and saved, never used (see C-08) | AIIC |
| AutoFocus-Slice / -Thickness | 20 (made odd → 21) / 5 µm | ≤ 0 → MSG041206 | Manual [AF] button scan | AIIC |
| AutoFocus3Peaks-Thickness | 2 µm | ≤ 0 → MSG041206 | Embryo-AF pitch. Slices = (BottomToWell + 2 × Padding) ÷ pitch → A 61, B 85; period 50 ms. Inference (high): an existing TL-4.ini that already has the key keeps its value (earlier default 10 µm). | AIIC |
| DishCheck-Slice / -Thickness | 11 / 5 µm | ≤ 0 → MSG041206 | AF at anchor wells | AIIC |
| AfCalibSlice | 0 (unit: step; documents say µm) | — | Added to the interpolated best-focus Z; sign = scan direction. See [autofocus](autofocus.md). | AIIC |
| Enable_WellDetect-AS | 1 | on/off | AutoSearch: anchor-only detection, per-well event log, Manual-search switch on the screen | AIIC |
| Enable_AnchorAdjust-AS | 1 | on/off | Anchor failure → Anchor Adjust screen; 0 = stop. With 1, an AF failure at anchor 1 also continues (NG, no detection) when anchor 1 is not the dish-detect well. | AIIC |
| Enable_AnchorThirdAdjust-AS | 1 | on/off | 0 = no 3rd anchor on the anchor-adjust screen (checkbox disabled); re-search grid from 2 anchors. AST-102 rollback flag. | AIIC |
| Enable_AS-UseAfImage | 1 | on/off | Anchors and per-well embryo detection use the AF best-focus slice image instead of a Z move + capture (AST-102 F102-1) | AIIC |
| Enable_AS-GridRotation | 1 | on/off | All-wells grid from 2 anchors by rotation + scale; 0 = old axis-parallel grid (AST-102) | AIIC |
| Enable_AS-RetryFailedWells | 1 | on/off | Retry failed wells once at refitted positions (AST-102 F102-5) | AIIC |
| Enable_SimultaneousXY | 1 | on/off | Centre-correction X / Y moves at the same time (AST-102 F102-4). The 5 AutoSearch flags are logged at AutoSearch start and in the TL-4.ini ComLog. | AIIC |
| Enable_WellAdjust-XY / -Z | 1 / 1 | on/off | Per-well XY centre correction / embryo AF. Both 0 → MSG04120A. XY = 0 also selects the alternating continuous-Z scan. | AIIC |
| Enable_EmbryoDetect | 1 | on/off | Embryo detection; automatic well selection on the screen | AIIC |
| Enable_WellDetect-TL | 1 | on/off | Well detection during time-lapse | AIIC |
| Enable_WellConfirmView / Disable_TLStartBtn_UntilAS | 1 / 0 | on/off | Screen only: NEXT vs START; lock START until the search is done | Khối 3 |
| DeleteSliceImage | 0 | on/off | Delete slice JPEGs after stacking | AIIC |
| CombineON_WellLimit | 150 | — | Stacking turned off automatically above this total well count | Khối 3 |
| CalcPosLimit_XY / _Z | 500 / 500 µm | ≤ 0 → 500 with a warning (a value ≤ 0 would discard every hand-adjusted coordinate; 500 is then written at exit) | Limit for calculated (interpolated) positions | AIIC |
| DrawerPosLimit_X | 1000 µm | negative → 0 | Drawer X travel margin; fallback → MSG031030+ | AIIC |
| Enable_ImportExportCoord | 0 | on/off | Shows [Import] / [Export] on the Factory and Maintenance coordinate list pages. Not in the installer check list. | Khối 3 |
| CloseThresholdMin / CloseThresholdMax | 5.0 / 20.0 s (decimal) | Not a number, negative, or Min > Max → both back to 5.0 / 20.0 + warning | Drawer cycle test: close time < Min → open error; > Max → close error. An old integer value still reads. | Khối 3 |
| DrawerOpenHoldTime | 5.0 s | Not a number or negative → 5.0 + warning | Drawer cycle test: time the drawer stays open before closing | Khối 3 |
| DrawerCycleInterval | 1.0 s | Not a number or negative → 1.0 + warning | Drawer cycle test: pause after a close before the next drawer opens | Khối 3 |
| FirstShotTime | 15 min | — | First shot after dish-in | Khối 3 |
| EnableTLTimingLog | 0 | ≠ 0 = on | TLTIMING timing log on / off (earlier always on) | Khối 3 |

Other `[PARAM]` keys are Khối 3: PcUnitOverTemp (clamped 0–255), NasRemainError, NetworkInfoNo, Day*, EnableUiLog, Barcode, StopAllTestOnError, Disable_LedBoardAlarm, NasDrawerIni_Check, StartTimeType, DispTabletPcSetting, EnableBarcodeSettings.

- The 5 AutoSearch flags (AST-102) default to 1 = new flow. The FixSpec proposed default 0 = old flow (see C-21). A TL-4.ini without the keys runs the new flow; the keys are added at load.

## TL-4.ini `[CAMERA]`, `[DEBUG]`, `[LOG]`, `[WINDOW]`

| Key | Default | Meaning | Note |
|---|---|---|---|
| `[CAMERA]` FrameRate | 22 | Takt timing: minimum capture interval = 1000 ÷ FrameRate ms. The camera gets min(FrameRate, 21.95). | Planning uses 22, the camera runs ≤ 21.95 fps (see C-28). inst. 22. |
| `[CAMERA]` Gain / Exposure / Sharpness | 0 / 4500 µs / 0 | Camera defaults on connect; dish defaults | inst. Exposure 5000 (see C-51) |
| `[CAMERA]` MarkE-Gain / -Exposure / -Sharpness | — | Not read. Checked by the installer only; erased by the exit rewrite. | See C-52, C-153 |
| `[DEBUG]` UseDummyNas | 0 | NAS stub | Khối 3 |
| `[LOG]` Debug / Info / Warning / Critical | false / true / true / true | Log levels | Khối 3 |
| `[WINDOW]` Top / Left / Bottom / Right | 0 / 0 / 800 / 2560 | Window geometry, saved at exit | Khối 3 |

- A takt exposure clamp (40000 µs, frame rate forced to 21.95) exists but is never active (see C-28).
- ComLog of TL-4.ini (module `Application`): the `[CAMERA]` values are read before the ComLog lines, so ComLog shows the INI values. Lines include Sharpness, AF Padding (A) / (B), Auto Focus Slice, Auto Focus Thickness, Auto Focus 3Peaks Thickness, AF Calib Slice, the 5 AutoSearch flags, Combine ON Well Limit, Calc Pos Limit XY / Z (um), Drawer Pos Limit X (um), Delete Slice Image. `CPU Temp Threshold` (module `SBC`).

## DeviceControl.ini

| Section · Key | Default | Range | Meaning | Owner |
|---|---|---|---|---|
| `[Motor]` SlaveAddress-X / -Y / -Z | 1 / 2 / 3 | 1–31 | AZ driver slave IDs | AIIC |
| `[Motor]` COM-Number | 1 | 1–256 | Motor port `COM<n>`. inst. expects 3 (see C-51). | AIIC |
| `[Motor]` COM-DevInsPath | "" | — | ComLog only (inst. "") | AIIC |
| `[Debug]` Stub-Motor | 0 | on/off | Stage simulator | AIIC |
| `[Debug]` Stub-Camera / -IncubatorA / -USB-IO / -TouchPanel / -BoardPC | 0 | on/off | Device stubs | Khối 3 |
| `[Debug]` ForceExistWell | 0 | on/off | AutoSearch skips dish detection and centring | debug |
| `[Debug]` ForceExecTimelapse | 0 | on/off | AutoSearch treats every well as having an embryo; time-lapse detection also skips the registered-vs-detected embryo check | debug |
| `[Debug]` OutputRawImageToD | 0 | on/off | Save raw AutoSearch images | debug |
| `[Debug]` ForceInterval1Minute | 0 | — | Read, logged, written; no effect (see C-154) | — |
| `[Debug]` EvacuateZHome | 0 | ≠ 0 = on | Inside each Z evacuation before an XY move > 22 mm: Z 200 step → ZHOME at Origin speed → Z 200 step. See [xyz-stage-motor](xyz-stage-motor.md). | AIIC |
| `[Camera]` DeviceID / DevInsPath / EthernetAdapterName / InterfaceID | "" | — | Camera discovery hints. InterfaceID and adapter name are written back after connect. DeviceID is never written (installer expects empty). | Khối 3 |
| `[Camera]` PixelFormat Mono8, PixelSize Bpp8, ExposureAuto Off, ExposureMode Timed, GainAuto Off, GainSelector AnalogAll, TriggerSelector FrameStart, TriggerMode Off, LineSelector Line1, LineMode Output, LineSource UserOutput1 | as listed | — | GenICam settings on connect. Line1 / UserOutput1 = illumination. Not written to a new file, not added to an old one. | Khối 3 |
| `[Incubator-A]` DevInsPath, `[USB-IO]` SerialNumber | "", `TL4_IO` | — | Incubator A / FTDI open | Khối 3 |

## ImageProcessing.ini

- Missing key → default. Out of range → a fixed fallback, usually = default (exceptions noted).
- Only the main image processor (used by the shooting worker) loads the file. The stacking worker uses built-in defaults, so `[FocusComposite]` has no effect on stacking; tone curves are still loaded (see C-41).
- ComLog of the loaded values: only the parameters of the method in use. Module `WellEx` when robust detection is on (plus 6 iterative-search keys when that search is on); `Detect Method` always; legacy embryo keys only when `DetectMethod = 0` or `[FocusComposite] CenterOffset = 2`; module `AiEmbryo` (6 keys) when `DetectMethod = 2`; module `TangentialEmbryo` (21 keys) when `DetectMethod` = 1 or 2. `[Brightness]`, `[WellDetection]`, `[FocusComposite]`, `[JustFocus]` lines are always written.

| Section | Keys (default; range) | Meaning / note |
|---|---|---|
| `[BrightnessJudgment]` | JudgmentThreshold 30 (0–255) | Brightness check. inst. 30. |
| `[WellDetection]` (legacy) | FilterKernel 0 (0–40), OpenProcCount 3, CloseProcCount 0 (0–20), FittingType 0 (0–2), JudgmentAreaHi 2600000 / Lo 1500000 (0–3000000), JudgmentPerimeterHi 6000 / Lo 4000 (0–10000), MaskTarget 0 (0–2) | Legacy well detection; MaskTarget also used by robust detection. Built-in AreaHi differs (1800000). `JudgmentCircleLvLo` no longer read or written (see C-166). |
| `[WellDetectionEx]` (34 keys) | EnableRobustDetect 1; WellRadiusPxDishA / B 800 / 841 px (0 → from area limits); WellRadiusTol 0.15; InlierTolPx 20; InlierRatioLo 0.50; CircleLvLo 0.70; ScoreLo 0.50; ArcSpanLo 0.25 (0–1); EnableClahe 1; VoteConfidenceLo 0.30; VoteCoverageLo 0.20; VoteMaxOutsideRatio 0.50; BestEffort*Lo / MaxOutsideRatio; MinVisibleArcRatio 0.67 (0–1); EdgeSupportLo 0.15 (0–1); TLOtherWellVisibleLo 0.25 (0–1); MinFocusScoreDishA / B 0.066 / 0.074; EnableIterativeWellSearch 0; MaxSearchCapturesAnchor / Grid 4 / 2; GridWellMode 3; MaxStepRatio 1.0; CenterDeadbandPx 8; AcceptNotCentered 1; FullWellMarginPx 0; OtherWellArcSpanLo 0.15; OtherWellVoteSpanLo 0.20; OtherWellVisibleLo 0.15; DominantWellRatio 0.50 (all 0–1) | Robust well detection, "well in view" check, iterative search. EdgeSupportLo = minimum share of the visible circumference with a radial edge, applied to every accepted circle. "Another well in view" = centre ≥ 2.5 × radius away, visible circumference ≥ TLOtherWellVisibleLo (time-lapse) or OtherWellVisibleLo (AutoSearch), and arc span ≥ OtherWellArcSpanLo or vote span ≥ OtherWellVoteSpanLo. DominantWellRatio = AutoSearch target switch / ambiguity threshold. WellRadiusTol is widened by (0.25 ÷ arc span)², at most × 2, for partly visible wells. |
| `[WellDetectionEx]` keys no longer read | BorderRatioHi, ClaheClipLimit, ClaheTileSize, EnableAutoPolarity, EnableBestEffort, EnableCircleLvJudge, EnableContourScore, EnableExactMetrics, EnableGradientVote, EnableRetryOnFail, EnableVoteFloor, MaxFitPoints, OtsuClampHi / Lo, RansacIterations, RetryCloseProcCount, ScoreWeightCoverage / Inlier / Radius, StripBorderMargin, TrimIterations, UseFixedRadiusFit, VoteDownscale, VoteEdgePercentile, VoteMaxCandidates, VoteRadiusBandPx, WellRadiusPx; also EnableLatticeConstraint, MaxLatticeCorrectionRatio | Now fixed values or always on. Renamed keys: `EnableWellSearch` → `EnableIterativeWellSearch`, `CoverageLo` → `ArcSpanLo`. A machine value under the old name is ignored and the default is used (see C-20). |
| `[EmbryoDetection]` | FilterKernel 0, OpenProcCount 3, CloseProcCount 0, FittingType 0, JudgmentAreaHi 1800000 / Lo 10000, JudgmentPerimeterHi 5000 / Lo 400, JudgmentHistogram 10000, DetectMethod 2 (0 threshold / 1 tangential gradient / 2 AI model; other → 2) | Well detection always runs first, then embryo detection. Built-in values differ (FilterKernel 40, AreaHi 1200000, PerimeterHi 4000, PerimeterLo 500). JudgmentHistogram read / written, not used, not logged. |
| `[AiEmbryoDetection]` | ModelPath `:/Models/embryo_detection.onnx` (built-in resource; other = file path, relative → exe folder; trimmed); InputSize 640 (multiple of 32, 32–4096); ScoreThreshold 0.6 ((0, 1]); NmsThreshold 0.7 ((0, 1]); MaxDetections 1 (1–100); IntraOpThreads 2 (0–64; 0 = ONNX Runtime default) | AI embryo detection when `DetectMethod = 2`. Model loaded at INI load; failures → MSG04120B–D and the tangential method. An existing file with `ScoreThreshold=0.25` keeps 0.25. |
| `[TangentialEmbryoDetection]` | 21 keys (Downscale … BoxDiameterUm), defaults built in (for example log10Threshold −4.7, minDiameterUm 50) | Tangential-gradient embryo detection |
| `[CenterSlice]` | 87 keys, defaults built in; out-of-range values reset to default. Defaults include ZonaOuterRadiusMax 760, ZonaOuterOutwardBias 0.40, EnvelopeOutwardBias 0.50, SharpSamples 112, SharpHalfLength 28, SharpSearch 6, SmoothHalfWindow 3, OffsetUm 0.17, SharpLayers 1, SharpAggregateMedian 0 (0 = mean of point strengths, 1 = upper median) | No longer affects AF (the Center Slice finder is not used). Machines that already have these keys keep their values. `[EnvelopeEmbryoDetection]` is no longer read. |
| `[JustFocus]` | BrightnessDifference 0 (0–255, out of range → 5); FittingDataSize 1 (0–255, → 3); EmbryoFocusMethod 0 | Adjacent-difference threshold; parabola half-width; embryo-AF method: 0 = new membrane method (code name "Center Slice 法", all-slice membrane edge, AIIC), 1 = old membrane edge method 膜エッジ法 (single slice, ASTEC) (PL-BrSE, 2026-11-16). Built-in values 5 / 3; inst. expects 5 / 3 but a new file is written with 0 / 1 (see C-50). |
| `[FocusComposite]` | CenterOffset 0, CenterTarget 0, CenterInterporate 0 (0–2), CompositeAlgorithm 0 (≠ 0 → 0), WindowSize 1 (0–1) | Focus stacking; no effect (stacking worker does not load the file). |
| `[MarkEDetection]` | FilterKernel 0, CloseProcCount 20, FittingType 2, AreaHi 2000000 / Lo 1450000, PerimeterHi 6000 / Lo 4500 (no range check) | Read and written, unused. Checked by the installer. |
| `[Debug]` | InputFloderCh1-10, OutputFolder, OutputWell / Embryo / Center / Composite / Focus / MarkE 0 | Read and written, unused |

- `[WellDetection]` / `[WellDetectionEx]` keys and defaults did not change in the November 2026 update (PL-BrSE, 2026-11-20).
- Since missing keys are added at load, existing machine INIs get new keys (for example `EdgeSupportLo`, `TLOtherWellVisibleLo`) at the first start, keep existing values (for example `MinVisibleArcRatio=0.70`), and keep removed keys as unused lines.

## Per-dish and per-stage settings (not app INI keys)

- Motor speeds (4 modes × 3 axes) live only in the Factory level. Defaults in `Setting_Default.ini` `[MOTOR-DRIVE]`, `[MOTOR-CAPTURE]`, `[MOTOR-JOG]`, `[MOTOR-ORIGN]` (spelling as in the file). Values: [xyz-stage-motor](xyz-stage-motor.md#speed-profile).
- `Setting_Default.ini [OTHER] ShootingDelayMove`: 0 ms (0–999999).
- Per embryo stage (1Cell, 2Cell, 4Cell, 8Cell, Morula, Blast), Maintenance level: Timelapse {slice, thickness, tone curve} and FocuStacking {slice, thickness, sharpness}.
- At dish-in these are copied to `DishInfo.ini` on the NAS (`<PatientID>/<DishinTime>/`):
  - `[POS]` well X / Y / Z
  - `[CAMERA]` Gain / Exposure / Sharpness per well
  - `[TIME_LAPSE]` `<Stage>-Time / -Slice / -Thickness / -ToneCurve`, `SliceAutoTuning`
  - `[FOCUS]` `Enable`, `<Stage>-Slice / -Thickness / -Sharpness`
  - `[OTHER]` ImageCompression
- Sharpness 0–3, else 0. See [focus-stacking-tone-curve](focus-stacking-tone-curve.md).
- The basic design writes the section as `[TIMELAPSE]`; the software uses `[TIME_LAPSE]` (see C-68).
- `[FOCUS] Enable` and the well count are per drawer. The local backup is replaced through a temporary file. Local copy folder: `D:/Astec/TL-4/DishInfo`.
- `ExposureTime.ini` / ShotLedLimit Day mode: the culture day used for the per-day LED time and for the Day mode is clamped to 1 … culture period + 1.

## Open points

- The latest source reads several on/off keys (`[PARAM]` flags, `Stub-*`, `EvacuateZHome`) as on for any non-zero value, where this page may still say "= 1". The ComLog file is UTF-16LE. Check per key against the latest source.
- Which INI files the installer payload actually ships (`Program\ProgramData\Astec`) is not in the source. Confirm with Khối 3 (Exposure 5000, COM-Number 3, JustFocus 5 / 3 vs software defaults; see C-50, C-51).
- The TL-4.ini exit rewrite drops the MarkE-* keys that the installer check expects. Inference (medium): an installer re-check after the first app exit would report them missing (see C-52).
- The installer check list has no entry for `Enable_ImportExportCoord` or the 4 "other well" `[WellDetectionEx]` keys. Inference (medium): they are not checked at install, and [Import] / [Export] stay hidden until the key is set to 1 by hand.
- Renamed and removed `[WellDetectionEx]` keys: a machine with `EnableWellSearch=1` silently gets the default 0 (iterative search off). Inference (medium). For the PL-BrSE / AIIC (see C-20).
- AutoSearch flags default 1 (new flow) vs FixSpec F102-6 default 0 (see C-21).
- Intent of the culture-day clamp for ShotLedLimit Day mode: open.
- Parameter folder name `Param-dev` (release build: `Param`): confirm which one the machine uses.

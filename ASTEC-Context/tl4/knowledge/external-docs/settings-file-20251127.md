---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:SETTINGS-FILE-20251127]
authority: customer-old-design
---
# SETTINGS-20251127 — TL-4 設定ファイル (TL-4 settings files: TL-4.ini / DeviceControl.ini / ImageProcessing.ini)

Old design (Pulstec / ASTEC customer document), information only: the delivered TL4 software wins. Differences with the software are listed in [design-vs-software](../design-vs-software.md).
## 0. Summary
- A short operator procedure (4 steps) for editing three files in `C:\ProgramData\Astec\TL-4`: `TL-4.ini` (mode settings + camera initial values), `DeviceControl.ini` (device communication parameters), `ImageProcessing.ini` (image analysis parameters) (iniファイル B2-B4, B7).
- Per key: one-line meaning, default and, for enums, the value list (units um, us). The sheet also holds pictures (folder / file screenshots), not described here.
- Second sheet `ウェル検出`: measured example values of one well image and an INI example for the well-judgement limits (rows 13-25).
- Count: **67 keys in 11 sections** — TL-4.ini `[PARAM]` 15, `[CAMERA]` 7; DeviceControl.ini `[Camera]` 3, `[Motor]` 5, `[Debug]` 3; ImageProcessing.ini `[BrightnessJudgment]` 1, `[WellDetection]` 10, `[EmbryoDetection]` 9, `[FocusComposite]` 5, `[JustFocus]` 2, `[MarkEDetection]` 7.

## 1. Sheet `iniファイル` — structure and keys (values as written)
| Step | File · section | Instruction |
|---|---|---|
| 1 | folder `C:\ProgramData\Astec\TL-4` | open the folder (B7; rows 8-23 pictures) |
| 2 | `TL-4.ini` `[PARAM]`, `[CAMERA]` | set the items; do not change other items (B27, B48, B59) |
| 3 | `DeviceControl.ini` `[Camera]`, `[Motor]`, `[Debug]` | `[Debug]` "basically no need to change" (B80); others not to be changed (B87) |
| 4 | `ImageProcessing.ini` 7 sections | all "basically no need to change" (B92 … B139); others not to be changed (B150) |

### 1.1 TL-4.ini `[PARAM]` (H29-H45) and `[CAMERA]` (H50-H56)
| Key | xlsx says | Default (xlsx) |
|---|---|---|
| ShortenTaktTime | high-speed (takt shortening) mode, 0 off / 1 on | 1 |
| AF-BottomToWell-A / -B / -C | distance well bottom → well rim, dish A / B / C [um] | 80 / 130 / 0 |
| AF-WellToEmbryo-A / -B / -C | distance well rim → embryo, dish A / B / C [um] | 120 / 120 / 0 |
| DishCheck-Slice / -Thickness | slices / interval [um] when detecting the well rim | 11 / 5 |
| Enable_WellConfirmView | show the shooting-well confirmation screen (0 / 1) | not stated |
| Enable_WellDetect-AS / -TL | well (dish) detection at AutoSearch / time-lapse (0 / 1) | not stated |
| Enable_EmbryoDetect | embryo detection (0 / 1) | not stated |
| Enable_WellAdjust-XY / -Z | per-well position correction / per-well autofocus (0 / 1) | not stated |
| Gain / Exposure | gain / exposure at shooting | 0 / 5000 us |
| Sharpness | 未使用 (unused) | — |
| MarkE-Gain / MarkE-Exposure | gain / exposure at Mark E shooting | 0 / 5000 us |
| MarkE-Sharpness | 未使用 | — |
| FrameRate | frame rate | 22 |

### 1.2 DeviceControl.ini (H66-H84)
| Section · Key | xlsx says | Default |
|---|---|---|
| [Camera] DeviceID / DevInsPath / EthernetAdapterName | all 未使用 | — |
| [Motor] SlaveAddress-X / -Y / -Z | slave address of the X / Y / Z motor driver | 1 / 2 / 3 |
| [Motor] COM-Number | COM port number (check with Device Manager) | not stated |
| [Motor] COM-DevInsPath | 未使用 | — |
| [Debug] ForceExistWell | skip the well-presence and Mark E-presence judgement (0 / 1) | 0 |
| [Debug] ForceExecTimelapse | skip the embryo-presence judgement (0 / 1) | 0 |
| [Debug] EvacuateZHome | Z axis returns to origin when moving between dishes (0 / 1) | 0 |

### 1.3 ImageProcessing.ini (H94-H146)
| Section · Key | xlsx says | Default · range (xlsx) |
|---|---|---|
| [BrightnessJudgment] JudgmentThreshold | brightness-judgement threshold | default **未定 (undecided)**, range 0-255 |
| [WellDetection] FilterKernel | box-filter kernel for shadow removal | 0 |
| OpenProcCount / CloseProcCount | opening count (noise) / closing count (black dots) | 3 / 0 |
| FittingType | labelling fit: 0 ellipse / 1 contour / 2 bounding rectangle | 0 |
| JudgmentAreaHi / Lo | well-judgement area upper / lower | 2600000 / 1500000 |
| JudgmentPerimeterHi / Lo | well-judgement contour length upper / lower | 6000 / 4000 |
| JudgmentCircleLvLo | well-judgement circularity lower limit (missing key = 0) | 0.90 |
| MaskTarget | contour used for the embryo-extraction mask: 0 largest / 1 second largest | 0 |
| [EmbryoDetection] FilterKernel, OpenProcCount, CloseProcCount, FittingType | same meaning as `[WellDetection]` | 0, 3, 0, 0 |
| JudgmentAreaHi / Lo | embryo-judgement area | 1800000 / 10000 |
| JudgmentPerimeterHi / Lo | embryo-judgement contour length | 5000 / 400 |
| JudgmentHistogram | histogram threshold for embryo judgement (dish B) | 10000 |
| [FocusComposite] CenterOffset | centre correction: 0 none / 1 by well / 2 by embryo | 0 |
| CenterTarget | centre coordinate for stacking: 0 one contour / 1 largest / 2 second largest | 0 |
| CenterInterporate (spelling as in xlsx) | interpolation: 0 nearest / 1 bilinear / 2 bicubic | 0 |
| CompositeAlgorithm | 0 = local difference average | 0 |
| WindowSize | 0 = 8-neighbour / 1 = 4-neighbour | 0 |
| [JustFocus] BrightnessDifference | brightness threshold for focus-composite index | 5 |
| FittingDataSize | number of data points for the fitted curve (centre ± n) | 3 |
| [MarkEDetection] FilterKernel / CloseProcCount / FittingType | as above | 0 / 20 / 2 |
| JudgmentAreaHi / Lo | Mark E area | 2000000 / 1450000 |
| JudgmentPerimeterHi / Lo | Mark E contour length | 6000 / 4500 |

## 2. Sheet `ウェル検出` (rows 13-25)
| Item | Value (as written) |
|---|---|
| Guide values for the left image: area / contour length / circularity | 1475348 / 4460 / 0.931624 (H14-H16) |
| INI example JudgmentAreaHi / Lo | 2600000 / **1400000** (H21-H22) |
| JudgmentPerimeterHi / Lo | 6000 / 4000 (H23-H24) |
| JudgmentCircleLvLo | 0.9 (H25) |
| Note (J22) | the lower area limit only has to be smaller than the measured area above |

## Open points
- **OPEN-224** · Trạng thái: mở · `JudgmentAreaLo` 1500000 (H104) vs 1400000 (INI example, ウェル検出 H22) · Nguồn: H104, ウェル検出 H22.
- **OPEN-226** · Trạng thái: mở · Defaults of the `Enable_*` keys are not given in the xlsx (only 0 / 1 meanings) · Nguồn: H40-H45.

## Policy findings
- None in the cell text of both sheets (no person names, phone / fax, e-mail, IP addresses, credentials, patient / embryo data). Pictures on `iniファイル` (rows 8-23 and near the values) were not opened.

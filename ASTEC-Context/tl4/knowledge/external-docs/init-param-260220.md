---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:INIT-PARAM-260220]
authority: customer-current
---
# INIT-PARAM-260220 — CCM-CHRONOS initial parameter list (ASTEC, cover 2026/2/20): screen settings and INI files

Current ASTEC document or answer. Where it differs from the delivered software, the difference is listed in [design-vs-software](../design-vs-software.md).
## Scope
- 🚫 Masking: the file contains an access procedure for the factory / maintenance screens (long-press gesture, a password-entry screen and a 4-digit code) and network values. Not copied: FACTORY F22–F23 and MAINT F22–F23 (access gesture + password screen + code), MENU F38–F39 (IP address, subnet mask: `[MASKED]`), MENU F26 and MAINT F198 (UNC path of the image folder: `[MASKED]`), MAINT E198–F198 (same path note), FACTORY C42 (app-version cell that matched the IP filter, not copied). Rows 40–42 of MENU (gateway, DNS: labels only) have no value. No person names are recorded (the cover carries the author's name — not copied).

## Content

### MENU — メニュー画面設定項目 (客先操作可能部; customer-editable)
| Item | Initial value | Row |
|---|---|---|
| インキュベーター設定 target temp | 37.0 ℃ | 9 |
| CO2 設定 / O2 設定 | 0.06 / 0.05 | 10–11 |
| 撮影インターバル / 撮影期間 | 15 min / Day 7 | 23–24 |
| 画像保存フォルダ | network path `[MASKED]` | 25–26 |
| ネットワーク: IP / subnet | `[MASKED]` | 38–39 |
| 言語 | English; Japanese "こちらを選択" ; overseas sales = English | 59–61 |
| 時刻 | correct if ≥ 2 min off the current time; at shipping no gap with the NAS | 70–71 |
| インキュベーター名 / ID | `Incubator` / ※1 (same facility with several units → change ID) | 84–86 |
| ログ インターバル | 1 min | 98 |
- 要確認: rows 13, 28, 44 "デフォルト設定値の為、変更不要 (数値は要確認)" — the whole sheet is default values whose numbers are to be confirmed.

### FACTORY — 工場設定画面設定項目 (客先操作不可部; maintenance-menu list)
Menu (rows 28–37): 温度 / ガス濃度 / 流量 / サーチ位置基準 / 座標位置 / モータースピード / アラーム / アウトプット / その他 / アプリ・FW バージョン. Versions as of 2026.2.20 (rows 43–47): FW-A 9930, IPL-A 9904, FW-B 9926, IPL-B 9905, FPGA 0013.

**1. 温度設定** (rows 70–84; D1–D10 = drawers, CH1–CH3 = chamber heaters left / top / right (rows 86–88), SB = stage box (bottom heater, row 89))
| Group | target | control cycle | P | D | anti-reset |
|---|---|---|---|---|---|
| D1–D10, CH1, CH3 | 37 | 1 | 30 | 0.1 | 1 |
| CH2 | 37 | 1 | 20 | 0.1 | 1 |
| SB | 36 | 1 | 30 | 0.1 | 2 |

**2. ガス濃度** (rows 93–117; control cycle, P high / low, hysteresis close / open, P threshold, spans) — CO2: 16 / 3 / 3 / −0.02 / −0.04 / −0.6 / span params 1 / 1; O2: 10 / 30 / 10 / 0 / 0.02 / 0.2 / span param 1 — ✅ all same as  `gas.CO2 / gas.O2` (factory span parameters 1.0). Note (rows 103, 120): after setting, run gas adjustment (ガス調). **3. 流量** (rows 126–133, two blocks): offset 0, span parameter 1 — ✅ same (`flow.circ / leak`).

**4. サーチ基準位置** (rows 136–143): procedure only — select drawer, align A1 (Grid) / 1 (Pod) and E5 / 15, wells are computed and shot, check focus, align the E-mark. **5. 座標位置** (rows 164): check that wells A1 / 1 and E5 / 15 equal the search-reference values; no numeric list. Well coordinate defaults in

**6. モータースピード** (rows 182–208, units µm/s and ms) — Drive / Capture / Origin / Jog, columns X / Y / Z:
| Mode | initial speed | top speed |
|---|---|---|
| Drive | 2000 / 1000 / 125 | 40000 / 10000 / 2500 |
| Capture | 2000 / 1000 / 125 | 30000 / 10000 / 1500 |
| Origin | 2000 / 500 / 125 | 20000 / 5000 / 750 |
| Jog | 10 / 10 / 5 | 20 / 20 / 10 |

**7. アラーム** (rows 236–259; ON/OFF, threshold, delay s):
| Alarm | ASTEC |
|---|---|
| Drawer Over temp | ON 0.3 / 0 |
| Drawer Under temp | ON −0.3 / 1 |
| Chamber Over temp | ON 0.8 / 0 |
| second "Drawer Under temp" row (row 239, same position as chamber under) | ON −0.3 / 1 |
| Stage box Over / Under | ON 2 / 30 s; Under OFF −2 / 30 s |
| CO2 Over / Under conc | ON ±0.5 / 8 s |
| O2 Over / Under conc | ON ±0.5 / 8 s |
| Over flow / Under flow | ON 760 / 60 s; 60 / 60 s |
| Drawer open | ON delay 60 |
| Gas Circ err | ON 0.5 / 8 |
| ADC Reset temp / Gas / Flow | ON; ch 0 / 60, ch 2 / 60, 0 / 360 |
| Hardware Over temp, Flow / Temp / CO2 / O2 sensor err, Ctrl Com. Err | ON |
| Camera Light err | OFF |

| Item | ASTEC |
|---|---|
| カメラタイプ / モニタータイプ (listed twice, ②③) | A / A / A |
| アラームボリューム | 50 |
| 撮影ディレイ (after move / after LED) | 0 / 0 |
| シリアル番号 | enter the product serial (※) |

### MAINT — メンテナンス画面設定項目 (客先操作不可部; "基本的に確認のみ", adjusted in the factory screen at shipping)
- Menu (rows 28–37): 温度 / ガス / 流量 / タイムラプス / 深度合成 / サーチ位置 / 座標 / モータースピード / アウトプット / その他. Versions are checked in the factory screen.
- タイムラプス (rows 85–91) and 深度合成 (rows 98–104), per dish stage:
| Stage | TL time / slice / thickness / tone |
|---|---|
| 1 cell | 168 / 11 / 10 / B |
| 2 / 4 / 8 cells, morula, blastocyst | 1 / 1 / 1 / B |
- その他 (rows 184–200):
| Item | ASTEC |
|---|---|
| オートサーチ | OFF |
| オートスタート / 時間 | ON / 60 |
| ディッシュタイプ | ※1: A = Grid, B = Pod |
| タッチスクリーン感度 / バックライト輝度 / 画像圧縮率 | 26 / 150 / 75 |
| ファン点検時間 / グリス点検時間 | ※3: reset on site, confirm it becomes 365 |
| 画像フォルダ | ※2 network path `[MASKED]` |

### INI — iniファイル設定項目 (3 files; key = value as listed, "備考" = ASTEC note)
Files and paths in the install baseline: `C:\ProgramData\Astec\TL-4\` + `DeviceControl.ini`, `TL-4.ini`, `ImageProcessing.ini` (; the baseline checks only the keys listed in its ).

| Key (section) | ASTEC |
|---|---|
| [Incubator-A] DevInsPath | empty |
| [USB-IO] SerialNumber | `TL4_IO` |
| [Camera] DeviceID / DevInsPath / EthernetAdapterName | empty |
| [Motor] SlaveAddress-X / Y / Z | 1 / 2 / 3 |
| [Motor] COM-Number | "●" = match the USB Serial Port COM number in Windows Device Manager (note row 19) |
| [Motor] COM-DevInsPath | empty |
| [Board-PC] CpuTempThreshold | 0 |
| [Debug] Stub-IncubatorA / USB-IO / Camera / Motor / TouchPanel / BoardPC | 0 |
| [Debug] ForceExistWell | 0 (note: confirm 0; well-presence check ON as of 2025/11/26) |
| [Debug] ForceExecTimelapse | 1 (note: confirm 1; embryo-presence check OFF as of 2025/11/26) |
| [Debug] ForceInterval1Minute / OutputRawImageToD / EvacuateZHome | 0 / 0 / 0 |

| Key (section) | ASTEC |
|---|---|
| [WINDOW] Top / Left / Bottom / Right | 0 / 0 / 800 / 2560 |
| [PARAM] ShotLedLimit | 180 |
| PcUnitOverTemp | 110.0 (PC error temp) |
| NasRemainWarning | 3000000 MB (3 TB) |
| NasRemainError | 102400 MB (100 GB) |
| ShortenTaktTime | 1 (fast mode) |
| NetworkInfoNo | 1 |
| ShotOneWellTime | 0 |
| AfCalibSlice / StartTimeType / DayStartCount / DaySwitchTiming / DayTotalTime | 0 / 0 / 0 / 0 / 0 |
| DeleteSliceImage | 1 (delete images before focus stacking) |
| FirstShotTime | 1 (min after dish-in) |
| AF-BottomToWell-A / -B / -C | 100 / 150 / 0 |
| AF-WellToEmbryo-A / -B / -C | 40 / 90 / 0 |
| DishCheck-Slice / -Thickness | 11 / 4 |
| DispTabletPcSetting | 1 |
| CombineON_WellLimit | 90 |
| Enable_WellConfirmView / Enable_WellDetect-AS | 1 / 1 |
| Enable_WellDetect-TL / Enable_EmbryoDetect | 0 / 0 |
| Enable_WellAdjust-XY / -Z | 1 / 1 |
| Disable_TLStartBtn_UntilAS | 0 |
| Disable_LedBoardAlarm / Disable_NasDrawerIni_Check | 1 / 1 |
| EnableUiLog | 1 |
| CalcPosLimit_XY / _Z (µm) | 800 / 1000 |
| [DEBUG] UseDummyNas | 1 |
| [CAMERA] Gain / Sharpness / FrameRate | 0 / 0 / 22 |
| [CAMERA] Exposure | 4500 |
| [CAMERA] MarkE-Gain / -Exposure / -Sharpness | 0 / 4500 / 0 |

| Section · key | ASTEC | Baseline |
|---|---|---|
| [BrightnessJudgment] JudgmentThreshold | 0 (0 = even black passes) | 30 |
| [WellDetection] FilterKernel / OpenProcCount / FittingType / MaskTarget | 0 / 3 / 0 / 0 | same |
| [WellDetection] CloseProcCount | 20 (black-fill correction count) | 0 |
| [WellDetection] JudgmentAreaHi / Lo | 2600000 / 1400000 ||
| [WellDetection] JudgmentPerimeterHi / Lo | 6000 / 3500 ||
| [WellDetection] JudgmentCircleLvLo | 0.90 | — |
| [EmbryoDetection] FilterKernel / OpenProcCount / CloseProcCount / FittingType | 0 / 3 / 0 / 0 | same |
| [EmbryoDetection] JudgmentAreaHi / Lo / PerimeterHi / Lo | 1800000 / 10000 / 5000 / 400 | same |
| [FocusComposite] CenterOffset | 1000 | 0 |
| [FocusComposite] CenterTarget / CenterInterporate / CompositeAlgorithm / WindowSize | 0 / 0 / 0 / 1 | same |
| [JustFocus] BrightnessDifference / FittingDataSize | 5 / 3 | 5 / 3 |
| [MarkEDetection] FilterKernel / CloseProcCount / FittingType | 0 / 20 / 2 | same |
| [MarkEDetection] JudgmentAreaHi / Lo | 2000000 / 800000 ||
| [MarkEDetection] JudgmentPerimeterHi / Lo | 6000 / 500 ||
| [Debug] InputFloderCh1–10, OutputFolder | empty | — |
| [Debug] OutputWell / Embryo / Center / Composite / Focus / MarkE | 0 | — |

## Open points
- The sheet is a draft that ASTEC will update; every ⚠️ needs the final list before the KB treats it as shipping values.
- Whether the shipping value of each differing key is the ASTEC list or the Config.json baseline (C-164, C-165, C-170).
- `UseDummyNas` = 1 in a shipping list (row 141): confirm with ASTEC.
- Alarm "Camera Light err OFF" vs the factory alarm `ShotLedLimit`: relation not confirmed.
- The sheet's yellow cells (clinical-research use, MAINT rows 105–106) and drawer-coordinate numbers (images) were not read.

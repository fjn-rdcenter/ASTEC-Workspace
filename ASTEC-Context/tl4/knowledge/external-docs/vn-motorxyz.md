---
type: reference
owner: AIIC
updated: 2026-12-15
sources: [doc:VN-MotorXYZ]
authority: AIIC
---
# VN-MotorXYZ — 基本設計仕様書 – Di chuyển Motor XYZ (AIIC old design)

Old AIIC Excel design, information only: the delivered TL4 software wins ([design-vs-software](../design-vs-software.md)).
## Scope

## Section map
| Sheet | Content | Ref |
|---|---|---|
| 表紙 | 基本設計仕様書 / Di chuyển Motor XYZ; プロジェクト名 ASTEC - TL4; 版数 1.0 | 表紙 A13, R26, U27 |
| 改正履歴 | 1 2026-04-27 新規作成 · 2 2026-05-05 Thêm sheet Interface stage control · 3 2026-07-06 Bổ sung [8. Điều tra…] (作成者 quan-nm2) | 改正履歴 B6-M8 |
| Mục lục | Only heading 目次 — empty | Mục lục B8 |
| Mô tả | §1 Giới thiệu · §2 Mục đích dùng motor · §3 Input/Output · §4 Các loại move · §5 Tính năng dùng motor · §6 INI · §7 Tài liệu Pulstec · §8 Thông số motor/stage · §9 Điều tra | Mô tả A6-A442 |
| Flowchart || Flowchart A9, A56, A101 |
| Interface stage control | : 38 functions | rows 18-55 |
| AZ Driver class | : 30 functions | rows 17-46 |
| ModbusRTU class | : 7 static functions | rows 17-23 |

## Key facts
- X/Y move the optical unit (光学ユニット) to drawer / dish / well, also used in auto search, manual search, coordinate setting, position correction; Z adjusts focus (autofocus, slice capture, focus stacking) (VN-MotorXYZ - Mô tả §1).
- Driver X/Y/Z controlled via RS-485 (Mô tả §1, C15; Pulstec DS652 - 2.2.5 per §7).
- Move mode / 移動モード: Drive (通常移動), Capture (撮影時移動), Jog (JOG移動), Origin (原点復帰移動); each with X/Y/Z initial speed, top speed, acceleration time, deceleration time (Mô tả §4.1).
- 加減速モード: Trapezoidal 台形駆動 / Rectangular 矩形駆動 (Mô tả §4.2, images).
- Move operation / 移動操作: 原点位置出し移動 (押し当て移動), 原点復帰移動, 指定位置移動, JOG移動, 絶対値移動, 相対移動量 (relative offset for correction, "not incremental command") (Mô tả §4.3).
- Auto search position adjustment: move XY so well center = image center; double-click on well image centres the click point; relative movement can be reflected to all wells of the drawer (Mô tả §4.4).
- Functions using the stage: Dish-in / Auto search, Manual search / correction, Search base position setting, Coordinate position setting, Motor speed setting, Timelapse / slice capture / focus stacking (Mô tả §5.1-5.6).
- Save location of DeviceControl.ini: `C:\ProgramData\Astec\TL-4` (Mô tả §6.1).
- Coordinates stored per drawer + well + axis (Drawer1 A-1 X/Y/Z … Drawer10), with Z batch; speed settings Drive/Capture/Jog/Origin × X/Y/Z × initial/top/accel time/decel time/accel mode/decel mode (Mô tả §6.2).
- DishInfo.ini (per dish-in session folder): camera position, slice width, slice pitch, dish-in time, capture start/end, drawer used, well usage state, LOG; not a permanent coordinate store (Mô tả §6.4).
- Home: AZM with ABZO sensor (battery-less absolute); preset once at physical origin via driver / MEXE02 → position kept after power-off, homing at each start can be skipped (Mô tả §8, rows 417-423).
- Conversion: 1000 P/R = 0.36°/pulse (wedge 1/4 included for Z); X 0.004 / Y 0.001 / Z 0.00025 mm/pulse; Hz = µm/s ÷ µm/step, e.g. X 40000 ÷ 4 = 10000 Hz (Mô tả §8, rows 425-438).
- Investigation notes 2026/06/23 (Mô tả §9, rows 487-516): (1) 028Eh unit "đang dùng là second", class C → not changed; (2) short moves: accel/decel = 0, low speed; use DD Incremental push-motion (based on command position) at ~5 Hz; (3) macro continuous not stable → DD Continuous operation (position control) ~5 Hz; (4) moving below 0 / above max → decel + overload alarm, ALM-A at 0179h, must reset; (5) writing class C/D registers needs configuration, INFO ON, READY OFF; (6) return-to-home is macro, uses 02B0h speed / 02B2h accel (often 1,000,000 = kHz/s value, unsuitable for "second"); (7) command-position based more accurate than feedback-based for small moves; (8) read right after a move may fail → retry; (9) 007Dh must be cleared after write or READY stays OFF; 0079h auto-clears after 250 µs; (10) macro inching not achieved.
- ID share mode "hiện không sử dụng": common virtual slave ID (currently 15), 0980h–0985h; 48 registers 0990h–09BDh = 24 × 32-bit values, 12 read + 12 write (Mô tả §9, rows 443-477). Consistent with HM-60423J p.25-28 (0990h read area, 09A8h write area).
- "Motor move flow" swimlane: check position limit → retrieve speed/accel/decel → move direct data → parameter valid? → driver ready? → convert to packet → send (retry 3 times) → in position? → else read alarm, try clear, display error (Flowchart image row 102).

## Hardware (Mô tả §8 text vs Pulstec spec image, Mô tả rows ~349-385)
| Item | Text (§8) | Image (Pulstec spec, 要求ID) |
|---|---|---|
| XY stage | ATC-9-2A | — |
| X axis | ±220 mm (mech. ±222); AZM26AK; precision ball screw lead 4 mm; 0.004 mm (1000 P/R); max 40 mm/s | — |
| Y axis | ±15 mm (mech. ±15.8); AZM24AK; lead 1 mm; 0.001 mm; max 10 mm/s | — |
| Z stage model | ZA05A-W2C01-1Q | ~~ZA07A-W2C02~~ → 変更予定 (SY106061) |
| Z motor | AZM24AK | 5相ステッピングモーター PK544PMB (オリエンタルモーター) (SY106075) |
| Z drive | 1/4-wedge, ball screw lead 1.0 mm | 1/4-クサビ ボールねじ リード1.0mm (SY106067) |
| Z resolution | 0.25 µm (1000 P/R) | full 0.25 µm / half 0.125 µm / micro (1/20) 0.0125 µm (SY106068-070) |
| Z max speed | 2.5 mm/sec (?) | 1.25 mm/sec (SY106071) |
| Z other | — | 移動範囲 ±2.5 mm (SY106066); 精密クロスローラーガイド; motor input XW4B-05B1-H1 (OMRON); 原点/リミット出力 16P MIL 2.54; DC24V / 0.75A; 繰り返し位置決め精度 ≦±0.5 µm; ロストモーション ≦0.3 µm; 垂直度 ≦5 µm/5 mm; リミットセンサー F-116 (KOHZU) (SY106062-076) |
| Driver | — | AZD-KR2D (Oriental motor) (SY106077); 入力電源 1-1827864-2, RS-485 1-1827579-1, モーター接続 1-1827864-6 (TE); 1軸; DC24V / 0.15A (制御部) (SY106078-082) |

- Inference: the image headed "2) XYZ ステージモーター" describes the Z stage (±2.5 mm, wedge). Images likely come from 《TL-4》システム要求仕様書 (TD210209R01), not in input (Ctx §9).

## Parameters (Mô tả §7 table, DS652 - 2.2.5)
| Name | Min | Max | Default | Note | Ref |
|---|---|---|---|---|---|
| SlaveAddress-X / -Y / -Z | 1 | 31 | 1 / 2 / 3 | slave address | Mô tả E344-W346 |
| COM-Number | 1 | 256 | 1 | COM port | Mô tả E347 |
| COM-DevInsPath | — | — | 空白 | device instance path string | Mô tả E348 |
| [Debug] Stub-Motor / EvacuateZHome | — | — | — | stub flag / Z return home between dishes | Mô tả §6.1 |

## Known errors in this file (do not carry over; Ctx §3.4, verified here)
- Z stage model and max speed differ between §8 text and the Pulstec image (ZA05A-W2C01-1Q vs ZA07A-W2C02 → 変更予定; 2.5 vs 1.25 mm/s; AZM24AK vs PK544PMB) ✅ verified.
- Flowchart sheet numbering "2." used twice (A56, A101) ✅.
- ModbusRTU class sheet title A6 = "Mô tả họat động của Az driver class" (copied) ✅.
- Title 基本設計仕様書 but function/class tables are DD-level content ✅.
- Mục lục empty ✅. Cover 版数 1.0 and filename date 20260505 while 改正履歴 has Rev 3 2026-07-06 ⚠️.
- Old company address on headers (Ctx §3.4) — not re-verified which address is current ⚠️.
- HM-60262E page refs in §9 (p.313, 312, 298, 411, 133, 212) do not match `docs/HM-60262E` (DD p.272-281/342, ZHOME p.71/262, 028Eh p.388) ⚠️.

## Open points
- ⚠️ Z-axis conflict (model, motor, max speed 2.5 vs 1.25 mm/s) unresolved; BD takes models from this file and marks ⚠️ (Ctx §1.4 N4).
- ⚠️ ID share "15 set by assembler" is an assumption in the file (Mô tả D446 "Cho rằng…").

## Conflicts listed in design-vs-software

Differences recorded in [design-vs-software.md](../design-vs-software.md) that involve this document and are not discussed above:

- C-30: Motor RS-485 parameters
- C-31: Z stage / Z motor model, Z max speed
- C-32: 028Eh accel / decel unit; comm parameters 1386h / 1388h / 138Ah
- C-34: HM-60262E page numbers cited by VN-MotorXYZ
- C-39: ID share on the AZ mini drivers

---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:STC-BxS500-GIGE]
authority: vendor
---
# STC-BxS500 — STC-BxS500POE-BC / STC-BxS500GE-BC Product Specifications and User's Guide (Sentech GigE Vision 5M board camera) + outline drawing STC-BCSxxPOE-BC

Vendor document. How TL4 uses it belongs to the code repository.
- Japanese edition (日本語版, 製品仕様書・ユーザーズガイド): `…/STC-BCS500POE/20S103_STC-BxS500xx_Spec_Manual_JP.pdf` · No.20S103-04 · **Rev 04, 2023/07/05** · 74 pages (sha256 8a6be77e…a646) — see § Japanese edition 20S103 vs English 21S012. The English 21S012-02 above stays the base of this page; JP page numbers are cited as `(20S103 p.N)`.
- Delivered in `STC-BCS500POE.zip` (2026-04-02) with vendor software FactoryDriveRecorderSetup v1.2.0, P213Ctrl v105, SentechSDK v1.2.2, StCamUSBPack_JP_240308 — names only, not stored; the zip readme lists Sentech download pages (access key [MASKED], never copied).

## 0. Summary
- Four 5-megapixel Sony IMX264 (2/3", global shutter, 2,448 × 2,048, 3.45 µm) GigE Vision 2.1 board cameras: mono / colour × PoE / external-DC (p.11–12).
- Max frame rate at full resolution 21.9 fps (8 bit) (p.12; feature list says 21.95 fps (p.11); GenICam default 21.954012 (p.40)).
- Trigger: edge-preset / pulse-width / free run; hardware trigger on Line0 (one input), three outputs Line1–3 (strobe via ExposureActive / Timer) (p.12, 18–20, 31–37).

## 1. Models and naming (p.1, 11)
| Model | Sensor | Colour | Power / connector |
|---|---|---|---|
| STC-BBS500POE-BC | IMX264 mono | Monochrome | RJ45, PoE |
| STC-BBS500GE-BC | IMX264 mono | Monochrome | RJ45, external DC |
| STC-BCS500POE-BC | IMX264 colour | Colour (IR-cut filter) | RJ45, PoE |
| STC-BCS500GE-BC | IMX264 colour | Colour (IR-cut filter) | RJ45, external DC |
- Naming `STC-BxS500POE-BC` (p.11): POE = GigE PoE / GE = GigE non-PoE (RJ45); C = C mount (lens mount); B = board type; B = monochrome / C = colour; S = Sony sensor; 500 = 2/3", 5M sensor.
- Features (p.11): GigE, PoE and DC models, small board camera, CMOS global shutter, up to 2,048 defective-pixel corrections (default ON), 8 / 10 / 12 bit output.
- Outline drawing (1 page, KVBD004): covers STC-BCS43POE/GE-BC, STC-BCS163POE/GE-BC, STC-BCS312POE/GE-BC and STC-BCS500POE/GE-BC (size variants of the same family); C mount; unit mm; scale 1:1; I/O connector marked; screw-hole note 4×M3 / 2×M3 / 2×M2 depth callouts. Individual dimensions are not transcribed here (graphics-only page; text extraction mixes values of the four models).

## 2. Electrical specification (p.12–13)
| Item | Value |
|---|---|
| Sensor | 2/3" 5M progressive CMOS, SONY IMX264, global shutter |
| Active pixels / cell | 2,448 (H) × 2,048 (V) / 3.45 × 3.45 µm |
| Scanning | full / ROI |
| Frame rate (full) | 8 bit 21.9 fps · 10 bit 10.9 · 10 bit Packed 14.6 · 12 bit 10.9 · 12 bit Packed 14.6 · RGB8 7.3 fps; max 1,314.25 fps @ 4 lines (8 bit) |
| ADC | 12 bit |
| Output formats | mono: Mono8 / 10 / 10Packed / 12 / 12Packed; colour adds BayerRG8 / 10 / 10Packed / 12 / 12Packed and RGB8 |
| Noise (gain 0 dB) | 8 bit < 2.8 digits; 10 bit < 11.2; 12 bit < 44.8 |
| Sensitivity (*1 test conditions p.13) | mono 230 lux; colour 420 lux |
| Exposure | 1 µs to 16.777 s (default 45,345 µs) |
| Gain | analog 0–20.8 dB (default 0); digital ×1 to ×3 (default ×1) |
| ROI | H 264–2,448 px, V 4–2,048 lines (default full); size / offset step 8 px (H), 4 lines (V) |
| Gamma | 0.1–4.0 (default 1.0) (p.12); the function page says range 0–4.0 (p.49) |
| Binning / decimation | binning N/A; decimation 2×2 / Off |
| Flip | H / V / H+V / Off |
| Defective-pixel correction | up to 2,048 points (default On) |
| Auto control | auto exposure and auto gain supported (default OFF); auto white balance (colour): Auto / Manual / Push to Set |
| Operation modes | edge preset trigger / pulse width trigger / free run |
| Protocol | GigE Vision 2.1, GenICam SFNC 2.4, IEEE1588 (PTP) |
| Interface | PoE model IEEE802.3af CLASS2 + 1000BASE-T (802.3ab); GE model IEEE802.3ab 1000BASE-T |
| I/O | PoE model: 1 opto-isolated input, 3 opto-isolated outputs; GE model: 1 non-isolated input, 3 non-isolated / open-collector outputs |
| Power input | PoE (IEEE802.3af); or +10.8 to +26.4 Vdc external (GE) |
| Consumption | PoE 5.1 W; +12 V / +24 V 3.8 W |

## 3. Mechanical and environment (p.16)
| Item | Value |
|---|---|
| Size (excl. connectors) | 38 × 38 × 40.2 mm (mono) / 40.5 mm (colour) |
| Weight | about 49 g |
| Optical filter | mono none; colour IR-cut |
| Optical centre accuracy | ±0.5 mm (H / V position), ±1.5° rotation |
| Material / mount | aluminium alloy; C mount |
| Connectors | RJ45; Power/IO SM06B-SRSS (JST) (cable SHR-06V or equivalent, p.18) |
| Screw holes | 12 × M3 (4 front, 2 each on top, bottom, both sides), 8 × M2 (2 each on top, bottom, both sides) |
| Operating | environment min 0 °C (no condensation); camera sensor temperature must not exceed +67 °C; humidity 20–85 %RH |
| Storage | −20 to +70 °C, 20–85 %RH |
| Vibration / shock | 20–200–20 Hz (5 min/cycle) 10 G, XYZ 30 min each / 38 G, 6 ms half amplitude, XYZ 3 times each |
| RoHS | compliant |
- Heat dissipation of the installed system must keep the sensor temperature below the limit, also during evaluation (p.16 note).

## 4. Connectors (p.17–22)
- **RJ45** (p.17): use a 1 Gbps NIC / switch / cable; pins 1–8 = TA+, TA−, TB+, TC+, TC−, TB−, TD+, TD−. LED: green ON + yellow OFF = power on (1 Gbps NIC); green OFF + yellow OFF = power on (100 Mbps NIC); green ON + yellow blinking = 1 Gbps transferring; green OFF + yellow blinking = 100 Mbps transferring. PoE model takes power only from RJ45 (no external DC); GE model only from the Power/IO connector (no PoE).
- **Power/IO connector, 6 pins** (p.18): power from this connector has priority when PoE and DC are both present.
| Pin | PoE model | GE model | Level |
|---|---|---|---|
| 1 | POWER IN | POWER IN | +10.8 to +26.4 Vdc (see PoE caution below) |
| 2 | Opto-isolated in (Line0) | Non-isolated in (Line0) | Low < +1.0 V, High +3.0 to +26.4 V |
| 3 | Opto-isolated out (Line1) (direction printed IN / OUT) | Non-isolated out (Line1) | +3.0 to +26.4 V / open collector |
| 4 | Opto-isolated out (Line2) OUT | Non-isolated out (Line2) | same |
| 5 | Opto-isolated out (Line3) (direction printed IN) | Non-isolated out (Line3) (direction printed IN) | same |
| 6 | Signal GND | Signal GND / Power GND | 0 V |
- Caution (p.7, 18): on PoE models do not connect signal GND (pin 6) to camera frame GND or other devices' case — risk of short / malfunction with some PoE suppliers; PoE models cannot use external DC through the Power/IO connector (p.16 note).
- Output: external current-limiting resistor needed to keep < 50 mA; input has built-in limiting (p.21–22).
- **Output signal assignment** (Line1–3, by GenICam `LineSource`) (p.19–20): Frame Trigger Wait (default for all), Frame Trigger, Sensor Read Out, Acquisition Trigger Wait, Acquisition Trigger, Exposure Active (HIGH while exposing), Line0 (debounced), User Output 1 / 2 / 3, Timer 0 Active, Timer 1 Active (usable as strobe when synchronised with Exposure Active), Software Signal 0 / 1, Logic Block 0, Pulse Per Second (50 % duty, 1 Hz).
- **Hardware trigger delay** (Line0, measured, reference only) (p.26–27): PoE model positive polarity Tdelay 8.2 / 4.6 / 4.4 µs and negative polarity 47 / 53.2 / 53.2 µs at +3.3 / +12 / +24 V pull-up; minimum active pulse 6 / 3 / 2 µs. GE model positive 3.9 / 3.8 / 2.2 µs, negative 0.6 / 0.8 / 0.8 µs; same minimum pulses.

## 5. Operation modes and timing (p.31–37)
| Mode | Behaviour |
|---|---|
| Normal (p.31) | free run; exposure time same for each line |
| Pulse width trigger (p.32–34) | positive polarity: exposure starts at rising edge, ends at falling edge (exposure = active pulse width); negative polarity reversed. 1H = 17.293 µs; T1' = T1 + 13.73 µs; pulses shorter than `LineDebounceTime` are filtered |
| Edge preset trigger (p.35–36) | exposure starts at trigger edge, duration = preset `ExposureTime` |
| Edge preset, trigger while image out (p.37) | as above, but a trigger input during previous exposure / image output is disregarded |
- Software trigger timing / hardware trigger timing diagrams: p.23–24 (parameters `ExposureTime`, `LineDebounceTime`, `TriggerDelay`, `TimerDelay`, `TimerDuration`).
- Trigger source choices (p.51): Software, Software Signal 0 / 1, Action 0, Line 0, Logic Block 0 (via debounce → AND / OR → trigger delay → timing generator).

## 6. Camera functions and GenICam parameters (p.38–58)
| Function (p.) | Parameters and ranges |
|---|---|
| Save / load settings (38–39) | `UserSetSelector` (Default / UserSet0–7), `UserSetLoad`, `UserSetSave` (not for Default), `UserSetDefault` (loaded at power-on); Default set cannot change |
| Frame rate (40) | `AcquisitionFrameRate` Hz; range changes with exposure; default 21.954012 |
| Gain (40) | `GainSelector` AnalogAll / DigitalAll; `Gain` 0–208 (dB = Gain/10), default 0; `DigitalGain` 0–255 (× = 1 + value/128), default 0 |
| Exposure (41) | `ExposureMode` Off ("1 / frame rate") / Timed; `ExposureTime` 1.0–16,777,215 µs, default 45,345; `ExposureAuto`; limits `ExposureAutoLimitMin` (default 14) / `Max` (45,345), range 1–16,777,215 (p.45) |
| Black level (41) | `BlackLevel` 12 bit 0–240 / 10 bit 0–60 / 8 bit 0–15; default 0 |
| ALC (42–45) | `AutoLuminanceTarget` 0–255 (default 128), 9 weight regions (`AutoLuminanceRegionSelector`, Width 4–2,448 default 794, Height 2–2,048 default 658, OffsetX, OffsetY, Weight 0–15, Peak 0–255); `GainAuto` Continuous / Off, `GainAutoLimitMin` / `Max` 0–208; auto shutter first, AGC after |
| White balance, colour only (46–48) | `BalanceRatioSelector` Red / Green / Blue, `BalanceRatio` 0–255, `BalanceWhiteAuto` Off / Once / Continuous / Preset0–2 (default Off); calculation region parameters (default 2,448 × 2,048) |
| Gamma (49) | `Gamma` 0–4.0, default 1.0 |
| ROI (49) | `Width` 264–2,448 step 8, `Height` 4–2,048 step 4, `OffsetX` 0–2,184 step 8, `OffsetY` 0–2,044 step 4; Width+OffsetX and Height+OffsetY within the maximum |
| Pixel format (50) | `PixelFormat`: Mono8 / Mono10 / Mono10Packed / Mono12 / Mono12Packed; colour BayerRG8 / 10 / 10Packed / 12 / 12Packed, RGB8 |
| Decimation (50) | `DecimationHorizontal` / `DecimationVertical` 1 or 2; H and V change together; shorten exposure to raise frame rate |
| Flip (52) | `ReverseX`, `ReverseY` (default False) |
| LUT (52) | `LUTSelector` Luminance, `LUTEnable`, `LUTIndex` / `LUTValue` 0–4,095 |
| Defective pixel (53) | `PixelCorrectionAll` (default True), index 0–2,047, X 0–2,447, Y 0–2,047 |
| Timer / counter (54) | `Timer0` fixed: `TimerDelay` 0–16,777,215 µs, `TimerDuration` 1–16,777,215, `TimerTriggerSource` (default Off), `TimerTriggerActivation` (default Rising Edge); `Counter0` event / reset sources |
| Event (55) | `EventSelector`: Exposure Start / End, Frame Trigger, Frame Start / End, Line 0 Rising / Falling Edge, Block Discard, Action Late, Frame Trigger Missed; sent over GVCP |
| Chunk (56) | `ChunkModeActive` (default False); chunk items Image, Counter Value, Gain, Black Level, Exposure Time, Line Status All, Timer Value, Device Temperature |
| Action (56) | `ActionQueueSize`, `ActionDeviceKey`, `ActionSelector` (fixed 0), `ActionGroupKey`, `ActionGroupMask` |
| IEEE1588 PTP (57–58) | PTP v2 (IEEE 1588-2008), BMC, E2E transparent clock; enable with `GevIEEE1588` (the feature list names `PtpEnable`, p.69); synchronised exposure needs action commands with timestamp |

## 7. GenICam feature lists (p.59–70)
Categories and counts of names only (full names in the manual): 11.1 DeviceControl (identity, SFNC / manifest versions, TL type / version, `DeviceMaxThroughput`, `DeviceLinkSpeed`, `DeviceLinkHeartbeatTimeout`, `DeviceLinkCommandTimeout`, `DeviceStreamChannelCount`…) · 11.2 ImageFormatControl · 11.3 AcquisitionControl (`AcquisitionMode`, `AcquisitionStart` / `Stop`, `TriggerSelector` / `Mode` / `Software` / `Source` / `Activation` / `Delay`, `ExposureMode` …) · 11.4 AnalogControl · 11.5 LUTControl (incl. pixel correction) · 11.6 DigitalIOControl (`LineSelector`, `LineMode`, `LineFormat`, `LineSource`, `LineInverter`, `LineDebounceTime`, `LineStatus`, `LineStatusAll`, `UseOutputSelector`, `UseOutputValue`) · 11.7 LogicBlockControl · 11.8 SoftwareSignalControl · 11.9 CounterAndTimerControl · 11.10 EventControl · 11.11 UserSetControl · 11.12 ChunkDataControl · 11.13 ActionControl · 11.14 FileAccessControl · 11.15 TestControl · 11.16 TransportLayerControl (`PayloadSize`, `Ptp*`, `Gev*`: MAC, LLA / DHCP / PersistentIP configuration, current / persistent IP, subnet, gateway, `GevCCP`, `GevMC*`, `GevSCPSPacketSize`, `GevSCFTD`, `GevSCPD`, `GevSCDA`…; p.69–70).

## 8. Precautions, warranty, licence (p.6–10)
- Safety (p.6–8): do not use in flammable atmospheres or for human-safety applications; use within specified voltage / environment; wire with power off; do not block heat-radiation holes; install up-to-date antivirus on the connected PC (added in Rev 02).
- Handling (p.9): avoid shock, wrapping, condensation, direct sunlight, strong magnetic fields, vibration; keep lens cap on; clean glass with non-Freon air duster / isopropyl alcohol / non-woven wipe; defective pixels may appear due to sensor characteristics.
- Warranty (p.9): one year from delivery; paid repair for misuse, impact, disaster, wrong voltage; covers the camera only.
- Software (p.10): contains LWIP TCP/IP (BSD-style licence, Swedish Institute of Computer Science, 2001–2004).
- Revision history (p.71): Rev 00 2021/03/30 new; Rev 01 2021/09/28 dimensions revised; Rev 02 2022/08/23 antivirus note added.

## Japanese edition 20S103 vs English 21S012
Compared chapter by chapter at summary level (JP text extracted with pymupdf; graphics not compared).
| Item | JP 20S103-04 | EN 21S012-02 | Result |
|---|---|---|---|
| Revision / date | Rev 04, 2023/07/05 (20S103 p.73: Rev 00 2021/03/30 new; 01 2021/07/26 interface corrected to PoE IEEE802.3af CLASS2 (1000BASE-T); 02 2021/09/27 outline drawing (外形寸法図) revised; 03 2022/08/19 antivirus note (アンチウィルス保護) added; 04 2023/07/05 PTP licence information added) | Rev 02, 2022/08/23 | JP is newer; Rev 03 (2022/08/19) matches EN Rev 02 content (antivirus); the Rev 00–03 dates differ slightly between editions |
| Pages | 74 | 72 (printed p = PDF p) | JP +2 pages: extra chapter 3.2 PTP Licensing (p.11) and a longer table of contents |
| Chapters | 1 使用上の注意 · 2 保証 · 3 ライセンス (3.1 LWIP, 3.2 PTP) · 4 はじめに · 5 仕様 (電気 / 分光感度 / 機構・外形 / 使用環境) · 6 外部接続コネクタ · 7 センサ情報 · 8 カメラ動作モード · 9 カメラ機能 (9.1–9.20) · 10 GenICam コマンド (10.1–10.16) · 11 更新履歴 | same topics; licence chapter has LWIP only | same structure; only the PTP licence section is new in JP |
| Features / electrical (5.1, JP p.13–14) | 2,448 × 2,048, 3.45 µm, 8 bit 21.9 / 10 bit 10.9 / 12 bit 10.9 / Packed 14.6 / RGB8 7.3 fps, exposure 1 µs–16.777 s (45,345 µs), analog gain 0–20.8 dB, digital ×1–×3, ROI 264–2,448 × 4–2,048 step 8 / 4, decimation ×2 / Off, flip, 2,048 defective-pixel points, auto exposure / gain default OFF | same values | no difference found, except max frame rate @ 4 lines 1,314.24 fps (JP p.13) vs 1,314.25 (EN p.12) |
| Camera functions (9.x) and GenICam lists (10.x) | same function set; frame-rate default 21.954012 (p.42); `Gain` dB = Gain / 10; `UseOutputSelector` / `UseOutputValue` in 10.6 DigitalIOControl (p.66) | same | no difference found at summary level |
| I/O, output signal list, timing (6.2, 8.x) | present, with "User Output 1–3" as LineSource (p.22) | same | no difference found at summary level (not compared line by line) |
- Edition cited by `docs/DS652.md:16`: **20S103-02**. The delivered JP file is **-04** (newer, 2023/07/05); the -02 content itself is not available, so which parts changed between -02 and -04 is known only from the JP revision history (-03 antivirus note, -04 PTP licence).
- Page references of this page `(STC-BxS500 p.N)` stay on the EN edition; JP pages run about +2 to +3 from EN p.11 onward (e.g. frame-rate default EN p.40 = JP p.42; DigitalIOControl EN p.64 = JP p.66).

## Open points
- **OPEN-233** · Trạng thái: mở · Which of the four models is installed in TL-4 units is not stated in the documents read. · Nguồn: STC-BxS500 p.1; `docs/DS652.md:30`
- **OPEN-234** · Trạng thái: mở (gamma partly settled: JP 20S103 p.13 and p.51 both say 0.1–4.0, so the EN p.49 "0–4.0" looks like a typo; frame rate still open: JP p.12 feature list 21.95 fps, p.13 table 21.9 fps, p.42 default 21.954012 — same inconsistency as EN) · Gamma range printed as 0.1–4.0 (p.12) and 0–4.0 (p.49); frame rate 21.9 (p.12) vs 21.95 (p.11) fps. · Nguồn: STC-BxS500 p.11–12, 49
- **OPEN-235** · Trạng thái: mở · Drawing page lists size variants (43 / 163 / 312 / 500) but the dimensions of each are not machine-readable; use the PDF if sizes are needed. · Nguồn: STC-BCSxxPOE-BC.pdf p.1

## Policy findings
- None. No class A data, credentials, IP addresses, host names, phone / e-mail in either PDF; drawing title-block person names deliberately not copied. Photos / spectral graphs not described.

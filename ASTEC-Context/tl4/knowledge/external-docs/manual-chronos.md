---
type: reference
owner: quan-nm2
updated: 2026-12-15
sources: [doc:MANUAL-CHRONOS]
authority: customer-old-design
---
# MANUAL-CHRONOS — CCM-CHRONOS 取扱説明書 (user manual)

Old design (Pulstec / ASTEC customer document), information only: the delivered TL4 software wins. Differences with the software are listed in [design-vs-software](../design-vs-software.md).
## Scope
How an end user (doctor / nurse / embryologist) operates the dry-type multi-gas incubator with built-in time-lapse microscope: safety, hardware, home / menu screens, dish-in, image check, pause / resume, dish-out, menu settings, external outputs, maintenance, alarms / notifications with error codes, troubleshooting, specification. 10 drawers in one chamber; CO2 + N2 mixed gas; images stored on a NAS and analysed on an Astec Image Intelligence PC (MANUAL-CHRONOS p.19–24).

## Section map (PDF pages)
| § | Title | Page | What matters for TL4 / software |
|---|---|---|---|
| — | 記号 / 安全 / 使用上の注意 / 貼付記号 | 7–18 | safety only |
| 1 | 概要 (製品概要, 原理, ブロック図, 使用目的, 適用) | 19–23 | functions: temperature control, CO2 / O2 (N2) control, external output, **ガスガード** (switch to spare cylinder), time-lapse shooting; intended use = human embryo culture in ART |
| 2 | 機器構成 | 24 | LAN cable 1: CHRONOS (LAN1) ↔ NAS; LAN cable 2: NAS ↔ analysis PC (LAN2) |
| 3 | 同梱品 | 25 | 10 dish holders (EmbryoGrid or EmbryoPod), CO2 / N2 tube sets ×2 each, USB hub, wireless keyboard / mouse, table tap |
| 4 | 各部の名称と機能 | 26–33 | 4.2 home screen (drawer display, alarm / notice display, CO2 / O2, **storage display**, menu, date, name / ID), 4.2.2 drawer tile, 4.2.3 shooting-state colours, 4.2.4 menu screen (11 items) |
| 5 | 設置 | 34–37 | install conditions, layout figure |
| 6 | ご使用の前に | 38–43 | 6.1 run / stop (gas 0.05 MPa on both routes; stable at set value ±0.1 °C, ±0.2 % before use), 6.2 displays (main + sub, touch), 6.3 drawer open / close (N2-driven), 6.4–6.5 dishes / holders |
| 7 | 使用方法 | 44–82 | 7.1 setup, 7.2 dish-in (7.2.1 flow, 7.2.2 well view, 7.2.3 image adjust, 7.2.4 zoom, **7.2.5 manual search**, 7.2.6 well layout, **7.2.7–7.2.8 camera settings**, 7.2.9–7.2.10 exclude / add shooting target), 7.3 image check, **7.4 pause / resume**, 7.5 dish-out |
| 8 | メニュー画面 | 83–116 | 8.1 incubator, 8.2 time-lapse, 8.3 network, 8.4 language, 8.5 time, 8.6 ID, 8.7 temperature log (+ export 8.7.3–8.7.5), 8.8 gas-concentration log, 8.9 event log, 8.10 log settings, 8.11 gas sampling mode |
| 9 | 外部出力 | 117–123 | contact output (alarm / notice, power failure), analog output (voltage / current), temperature monitor port, effects of external-device failure |
| 10 | 保守 | 124–165 | cleaning, inspection, 10.3 alarm screens (131–133), **10.4 alarm list with error codes (134–152)**, **10.5 notice list (153–159)**, 10.6 troubleshooting (160–164), storage, disposal |
| 11 | 仕様 | 166–169 | performance, physical, electrical, packing list; II. dimensions p.170; contacts p.171 |

## Key facts
### Dish-in flow (7.2, p.44–53)
Setup temp / CO2 / O2 → select drawer on home screen (drawer opens automatically) → place dish (EmbryoGrid: pull toward you; EmbryoPod: push to the back) → 閉じる → dish-in information screen (patient info right, wells to shoot left; patient name / ID fields exist, values not copied) → **高画質撮影 ON = focus stacking (深度合成)**; it cannot be chosen when the target wells of all drawers exceed **150 wells**, and the shooting cycle may get slower (p.48) → 撮影画像確認 screen: automatic X/Y/Z position adjustment per well; the two most distant wells first (EmbryoGrid A5 and B1 first, then A1…A4, B4…B1; EmbryoPod 3 and 7 first, then 1, 2, 6, 5, 8), results shown as thumbnails (p.50–51) → manual correction if needed → start time-lapse from the information screen. **Manual search** (p.60–64) is used when selected at installation or when auto search fails; the two most distant wells are set by hand, other wells are interpolated (Inference: "interpolated" from "他のウェルの設定"; text cut at p.60).
### Pause / resume / out (7.4, 7.5, p.77–82)
Pause = from the image-check screen; message "タイムラプス撮影停止中処理中..."; drawer opens, close button; resume = select the paused drawer, message "ディッシュ検知停止処理中...", reinsert dish, close, then repeat dish-in step 7 on (p.80). Dish-out ends shooting early ("タイムラプス停止処理中…").
### Settings and ranges
| Item | Default | Min | Max | Ref |
|---|---|---|---|---|
| Temperature (インキュベーター設定) | 37.0 °C | 35.0 | 39.0 (0.1 step) | 8.1, p.85 |
| CO2 | 5.0 % | 3.0 | 10.0 | p.85 |
| O2 | 5.0 % | 3.0 | 10.0 | p.85 |
| Shooting interval, focus stacking ON | 30 min | 15 | 60 | 8.2, p.89 |
| Shooting interval, focus stacking OFF | 15 min | 15 | 60 | p.89 |
| Shooting period | 7 days | 0 | 14 | p.89 |
| Camera gain | 0 | 0 | 255 (**do not set ≥ 209**: manual correction error) | 7.2.8, p.67 |
| Camera exposure | 5000 | 0 | 40000 | p.67 |
| Log update interval | 1 min | 1 | 60 | 8.10, p.113 |
| Incubator ID | — | 1 | 999 | 8.6, p.99 |
| Incubator name length | — | — | 26 half-width / 21 full-width alpha / 19 full-width digits / 15 Japanese chars | p.99 |
- Interval steps shown: 15 → 20 → 30 … 60 min (p.89). Changing the interval can affect analysis on the analysis PC (p.88). Network settings (TCP/IPv4) are edited by direct number entry; a wrong value can cut NAS / external connection (p.92). Camera setting change may affect image analysis; "全ウェルに反映" applies gain / exposure to all wells (p.66). Storage display on the home screen has three states: normal, capacity low, connection error (p.29).
- Gas sampling mode (8.11): stops gas supply temporarily for 5 minutes, 0.5 s buzzer at start and end, CO2 / O2 display flashes "SMP" (p.115–116).
- Gas / spec (11.1–11.2): temperature 35.0–39.0 °C (±0.1), CO2 and O2 3.0–10.0 % (±0.2, duty control), gas pressure 0.05 MPa, CO2 purity ≥ 99.9 %, N2 ≥ 99.997 % and O2 ≤ 20 ppm, 100 V 50/60 Hz 320 W, W680×D588×H370 mm, 55 kg, ambient 22–28 °C, service life 7 years.
### External output (9.1)
Contact output (rating AC250 V / 2 A, DC30 V / 2 A): ALM COM / ALM NO (alarm / notice), POW COM / POW NC (power failure). Analog output: voltage DC 0–5 V or current 4–20 mA; temperature 0–50 °C (10 ch, drawers 1–10), CO2 0–20 %, O2 0–50 %; meter input impedance ≥ 1 MΩ. Temperature monitor port: Pt1000, 3.5 mm 3-pole jack per drawer. The alarm / notice list sent to the contact is on p.117–118.
### Alarms and notices with error codes (10.4 p.134–152, 10.5 p.153–159)
Alarm = buzzer + Alarm lamp + alarm screen (blocks other operation until closed); notice = buzzer + Notification lamp + notice screen; long press on the display silences the buzzer (p.131–133).
| Item | Error code in the manual | Ref |
|---|---|---|
| Drawer over-temp / under-temp | 04-08-23…2C / 04-08-2D…36 | p.134–135 |
| Chamber over / under, chamber-surround over / under | 04-08-37, 38, 39, 3A | p.136–139 |
| Drawer hardware over-temp | 04-08-51…5A | p.140 |
| CO2 high / low, O2 high / low | 04-08-3C, 3D, 3E, 3F | p.141–144 |
| Flow abnormal high / low | 040840, 40841 | p.145 |
| Drawer-open detection; drawer temp-sensor abnormal | 40842…4B; 4085D…66 | p.146–147 |
| CO2 sensor / O2 sensor / camera lighting / gas circulation | 4084D / 4084E / 4084F / 40850 | p.148–150, 152 |
| Incubation-controller communication | 4086C…6E | p.151 |
| Camera communication notice | 30221 | p.153 |
| Camera lighting notice (not lit), well-detection notice | 41100; 41101…09, 0A | p.154 |
| Dish-position notice, embryo-check notice | 4110B…14; 04-11-15…1E | p.155 |
| Pause-release suggestion | 4111F, 41120…28 | p.156 |
| Stage communication (motor driver X / Y / Z) | 40204, 40304, 40404 | p.156 |
| Touch-panel monitor communication | 03010A | p.157 |
| Shutdown-circuit, memory, system-monitor notices | 408320 (sic), 40821 / 40827, 40822 | p.157–158 |
| Image-storage notice, consumables notice, grease notice | 41129, 4112A, 4112B | p.158–159 |
- Behaviour that matters for the app: camera-lighting-off notice stops shooting (p.154); well-detection and dish-position failures store the image in a quarantine folder (隔離フォルダ) and show an information screen with the well thumbnail and a re-shoot button (p.154–155); stage communication notice stops shooting (p.156); pause-release suggestion appears when a dish is detected in a paused drawer (p.156).
- Troubleshooting (p.160–164): includes "drawer temperature unstable" → check gas pressure because drawers open / close with N2 pressure; drawer works at N2 ≥ 0.03 MPa (see `TRANSPORT.md`).

## Open points
- No edition / 管理番号 in the extracted text; date from file name and PDF metadata only (2026-07-29).
- Images, wiring photos, screen mock-ups were not described; p.22 block diagram, p.37 layout figure, p.170 dimensions are figures only.
- Pages 8–18 (safety), 124–130 (cleaning / inspection), 160–165 (troubleshooting details) only skimmed.

## Conflicts listed in design-vs-software

Differences recorded in [design-vs-software.md](../design-vs-software.md) that involve this document and are not discussed above:

- C-65: Manual code notation and typos
- C-78: 150-well limit for 高画質撮影 (KB-internal)
- C-79: Exposure range
- C-80: Gas purity

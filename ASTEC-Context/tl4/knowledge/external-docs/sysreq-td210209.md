---
type: reference
owner: quan-nm2
updated: 2026-12-15
sources: [doc:SYSREQ-TD210209]
authority: customer-old-design
---
# SYSREQ-TD210209 — 《TL-4》システム要求仕様書 (System Requirements Specification, TL-4 base spec) R03

Old design (Pulstec / ASTEC customer document), information only: the delivered TL4 software wins. Differences with the software are listed in [design-vs-software](../design-vs-software.md).
## 0. Summary
- Base **system requirement** of the time-lapse incubator TL-4 (開発ID 2102; Assisted reproduction heater / incubator; models **TL4-100 / TL4-120MD / TL4-230MD**). About 1,450 lines of text; requirement IDs **SY104xxx … SY119xxx** (overview SY104, block diagrams SY105, I/O and parts SY106, control SY107–SY116, notice SY117, alarm SY118, safety SY119).
- Content: 10 drawers / dishes, auto-loading, temperature control (10 drawers + 3 chamber lids + 1 surroundings = 14 PID points), one gas unit (CO2 + O2), XYZ stage + camera optical unit, embryo auto-search, analog / contact / RS485 external outputs, NAS image storage.
- Regulations / standards listed: EU MDR 2017/745, RoHS, WEEE; US FDCA, 21 CFR; EN ISO 14971:2019, EN 60601-1, EN 62304, EN 62366(-1); IEC 60601-1 / -1-2 / -1-6, IEC 62304, IEC 62366-1. Alarm buzzer / lamp: EN 60601-1-8:2007 (SY118001, SY118009).
- **Not in this R03 text:** pressure switch, O2 sensor B, 3-way-valve pressure changeover (see "Relation to SYS").

## 1. Revision, scope, overview (SY104)
| Item | Content |
|---|---|
| Revision table | Rev 01 2021/06/25 初版; Rev 02 2025/04/14 第二版 (names omitted); approval boxes: 開発部責任者 / 品質管理課 / 確認 / 開発部 |
| Scope | system requirements of TL-4 |
| Overview | chamber holds **10 dedicated dishes**, 10 auto-open drawers; temperature per drawer, chamber (3), surroundings; **one** gas unit controls CO2 and O2 (SY104003); optical unit (camera + illumination) on XYZ stage (SY104004–005); embryo auto-search by temporary shots + image analysis (SY104006); outputs to external recorder (drawer temp, CO2, O2; SY104007), I/O for temp / gas / flow / alarm / notice / device info (SY104008), alarm and power-monitor contact outputs (SY104009–010), image save to NAS (SY104011) |
| Block diagrams | SY105001 system outline, SY105002 system block (two boxes labelled 追加 = "added" in the drawing), SY105003 piping, SY105004 imaging part — **all images, not read** |

## 2. Input / output and parts (SY106)
External:
| Item | Key values |
|---|---|
| Power | IEC60320-C13 cords (TL4-100 / 120MD type A, 230MD-1 SE, 230MD-2 BF …); input AC100 V (TL4-100), AC110–120 V (120MD), AC220–240 V (230MD) (SY106001–009) |
| Keyboard / mouse | USB 1.1/2.0, 5 V max 500 mA; 106-key (printed "TL3-100") / 104-key (SY106010–015) |
| NAS | Ethernet RJ45 1000BASE-T × 2 or more; CPU ≥ 2.00 GHz, ≥ 4 cores / threads, cache ≥ 2 MB; HDD write ≥ 180 MB/s, cache ≥ 256 MB, ≥ 5400 RPM (SY106016–024) |
| Analog voltage out | 0–5 V, 12 ch (drawer 1–10 temp, CO2, O2); 0.0–50.0 °C = 0–5 V, CO2 0.0–20.0 % = 0–5 V, O2 0.0–50.0 % = 0–5 V (SY106025–031) |
| Analog current out | 4–20 mA, 10 ch as printed (SY106035); same scaling (SY106034–038) |
| Alarm / power-monitor contact | voltage-free, 4 ch (alarm NO/NC, power NO/NC), AC250 V/2 A, DC30 V/2 A (SY106039–044) |
| RS485 | RS485 interface, connector spec only (SY106045–047); protocol → TD210214R01 |

Internal parts:
| Part | Type / key values |
|---|---|
| Camera | STC-BBS500GE-BC, mono, GigE, 5.0 MP, 2448×2048, 21.9 fps (8 bit), 2/3", 3.45 µm, IMX264, C-mount, global shutter (SY106048–060) |
| XYZ stage motor | ZA07A-W2C02 "→変更予定" (to be changed); range ±2.5 mm; ball screw lead 1.0 mm; resolution full 0.25 µm / half 0.125 µm / micro (1/20) 0.0125 µm; max 1.25 mm/s; repeat ≤ ±0.5 µm; 5-phase PK544PMB; limit sensor F-116 (SY106061–076) |
| XYZ motor driver | AZD-KR2D, 1 axis, RS-485 connector, DC24 V (SY106077–082) |
| Camera illumination | VLMK334BACB-GS08, 619–639 nm (peak 632), 70 mA max, 2200 mcd (SY106083–088); illumination controller 保留 / undecided (SY106089–093) |
| Display / operation panel | GTWX101VHB00P, 10.1" gloss, 1280×800 (planned), capacitive (SY106094–102); PC controller 保留 (to discuss with PLS) |
| Culture controller A / B / C | boards, type 未定. A = main control + I/O (CO2 / O2 sensor input, lamps, fans, analog outputs, alarm, RS485, solenoid A/B, 3-way valve A/B, PC USB comm, B-board link; ≤ 200×180 mm); B = temperature sensors (drawer 1–10, chamber 1–3, surroundings 1), flow sensor A/B, drawer-open sensors 1–10, lighting controller, A / C links; C = heaters (drawer 1–10, chamber 1–3, surroundings), pumps A/B, camera / panel / X-Y-Z driver power (SY106103–148). Power-input lines "AC50V / AC100V" printed as in source (SY106136–137) |
| Temperature sensors | 103AT-2 (SEMITEC) NTC 10.0 kΩ ±1 %, B 3435 K ±1 %, −50…+110 °C; same for chamber and surroundings (SY106149–160) |
| Drawer cylinders 1–10 | CS03R-10L-ND-90, double acting, air, bore 10 mm, 0.08–0.7 MPa (SY106161–168) |
| Drawer-open sensor | E2S-W13 1M (Omron), detect 1.6 mm ±15 %, NO (SY106169–176) |
| **CO2 sensor A, B** | K33-ICB-F (Senseair), NDIR, 0–20 %, 0.001 %vol, output 0–1 V linear, 4.5–14 V (SY106177–188) |
| **O2 sensor (single)** | FCX-MV-F (Fujikura), zirconia, **0–25 %**, ±1 %, 90 % response ~30 s, output **1 mV–256 mV / 0–25 % logarithmic**, DC5 V 1 A (5 W), −10…+50 °C (SY106189–198) |
| Flow sensor A, B | D6F-P0010A1 (Omron), MEMS, 0–1 L/min, ±5 %FS, 0.50–2.50 V, withstand 50 kPa (SY106199–209) |
| Pump A, B | MV-10F (EMP), AC100 V 0.1 A, ≥ 2 L/min, ≥ 4.0 kPa (SY106210–216) |
| 3-way valve A, B | VDW250-6G-2-M5 (SMC), DC12 V 3 W, direct-acting poppet (SY106217–221) |
| Solenoid valve A, B | VDW12HZ1DX36 (SMC), DC12 V 2.5 W (SY106222–226) |
| Lamps / fans | operation lamp white AP8M211PW, notice lamp blue AP8M211S, alarm lamp red AP8M211R (IDEC, DC12 V, 22 mA); cooling fans A/B 06025SA-12L-AA-00 (Minebea) (SY106227–244) |

## 3. System control (SY107)
### 3.1 State machine (SY107001–016)
| Mode | Purpose |
|---|---|
| 起動 Start-up | after main power ON: initialisation, sensor setup |
| 通常 Normal | shows chamber temp, CO2, O2, shooting state |
| ディッシュイン Dish-in | register dish, patient info, positions |
| イメージチェック Image check | view past images from external storage |
| サンプリング Sampling | CO2 / N2 supply paused for external measurement |
| ユーザー設定 / メンテナンス設定 / 工場設定 | setting levels (user / maintenance / factory) |
| ログ閲覧 Log view | temperature, CO2, O2 and event logs; USB export |

### 3.2 Start-up sequence (SY107017–040)
Power lamp ON → init culture controller, timers, communication, error flags, variable parameters, filters → read fixed parameters + checksum → **temperature control start** → power to imaging / display controller → start-up GUI, read interrupted-shooting state, usage-caution screen → init connected hardware → **CO2 / O2 control start after a 3-minute wait** (CO2 / O2 displays blink before start) → automatic transition to normal mode.

### 3.3 Normal mode (SY107041–058)
Shows per-drawer state (none / pre-input / shooting / paused / finished), drawer temperature, CO2, O2, notices / alarms (when active), settings button, time (yyyy mm dd hh mm), mode (Home), NAS capacity. Settings button → user mode; 10 s long-press → password dialog (maintenance / factory). Patient info per drawer is read from `Drawer○○.ini` (one file per drawer, watched and reloaded on change; stored under the image destination folder).

### 3.4 Dish-in (SY107059–078)
Drawer opens automatically; input fields (labels only) include 患者名, 患者ID, 培養回数, 培精時間. Wells to shoot and camera coordinates by image analysis; XY so the field centre = well centre; Z focus by markers and **contrast method**; if auto-recognition fails twice → manual search. Patient info is appended to `Drawer○○.ini` (retry on write failure); shooting conditions saved as **`DishInfo.ini`** inside the dish-in date-time folder (camera position, slice width / pitch …); a settings list is shown before start and shooting starts automatically after a no-operation timeout.

### 3.5 Image check / sampling / user mode (SY107079–125)
- Image check: all-well thumbnails (focus-stacked), per-well enlarged view (stacked image first; with / without stack switchable).
- **Sampling mode**: reachable from settings; 0.5 s buzzer on entry; CO2 / O2 display flashes value ⇔ SMP; **solenoid valves A / B control stopped**; after **5 minutes** supply resumes and returns to normal (0.5 s buzzer) (SY107088–097).
- User mode: ↑↓ keys only (no keyboard numbers); 30 s without operation at top menu → normal. Items: target temperature, target CO2, target O2, sampling mode, image save destination, shooting interval, shooting period, network settings, language, time, log interval, incubator name / ID, temperature / gas / event log display, software version (SY107110–125).

### 3.6 Maintenance and factory setting modes (SY107126–202)
| Mode | Items (selection; IDs) |
|---|---|
| Maintenance (SY107137–174) | correction values: drawer / chamber / surroundings temperature, **CO2 span / zero (SY107140–141), O2 span / zero (SY107142–143)**, flow zero / span; CO2 / O2 / CO2-O2 calibration ON; slice count / pitch; auto-search ON/OFF; auto-start; search reference / coordinates; image compression; stack pitch / count; tone curve; analog output correction; touch sensitivity; backlight; image destination; motor speed; drawer-button show/hide; initialisations (all / per category); software update from USB; software end; version |
| Factory (SY107175–202) | the same correction / calibration items with separate variables (CO2 span SY107185, O2 span SY107187 …), temperature control parameters (cycle, Kp, Ki, Kd, ARW), CO2 / O2 control parameters (ON/OFF, cycle, proportional start concentration, valve output upper / lower, hysteresis close / open), alarm parameters (ON/OFF, threshold, delay), flow span / zero, output setting, search reference, coordinates, camera type, motor-driver type |

Common rules: set values coloured until mode end; 60 s (maintenance) without operation → normal; values outside range revert to the previous value.

### 3.7 PID (SY108)
Kp, Ki, Kd and anti-reset value for each of **14** points (drawer ×10, chamber lid ×3, surroundings ×1); details in TD210212.

## 4. Gas control (SY109, SY110)
| Item | CO2 (SY109) | O2 (SY110) |
|---|---|---|
| Sensor for control | CO2 sensor **A** (SY109002) | **O2 sensor** (single, SY110002) |
| Monitor | CO2 sensor **B** = circulation-line monitor (SY109006) | none stated |
| Gas added by | solenoid valve A (SY109003) | solenoid valve B, N2 (SY110003) |
| Target | one value (gas unit only); changeable in setting / factory mode | same |
| Zero point / span point | 0.00 % (air) / target concentration (SY109012–013); control and monitor corrected together | zero = target concentration (SY110011); span = **20.80 % (air)** (SY110012); one correction system |
| Calibration | zero auto-correction: display flashes value ⇔ CAL (1 s), solenoid A/B OFF, **3-way valve A/B ON**, after a time correct to 0.00 %, valves OFF, solenoid resumes; times in factory mode (SY109018–032) | same flow, span to 20.80 % (SY110015–029; SY110021 prints "CO2" in the O2 text, as in source) |

Control details → TD210213. Gas-circulation alarm: difference between control CO2 and monitor CO2 at or above a set value (factory mode, SY118 gas circulation).

## 5. Imaging, storage, pause, dish-out (SY111–113)
- Procedure: camera power ON 1 min before (provisional); move to dish mark → illumination ON → wait for shooting delay → check dish position → per well: move, illumination, brightness judgement, embryo presence (change recorded in `DishInfo.ini`), slice shots (slice count + stack count), illumination OFF; update planned end time if shifted (SY111001–015).
- Well order: A1→A5, B5→B1, C1→…→E5 (SY111016).
- Slices: **1–21** (maintenance mode), pitch in 1 µm units; focus stacking and tone adjustment, settings changeable per elapsed time (SY111017–028).
- Saving: shot data + stacked / tone-adjusted images to NAS in a user-specified folder with a tree of patient-ID / dish-in date-time / shooting date-time / well / isolation folder / failed wells (SY111029–031). After an interruption (power cut, restart) the next schedule is shot, interrupted schedules are not (SY111032).
- Pause (SY112): per drawer, from image-check mode; drawer opens, dish removed, `DishInfo.ini` gets stop info; resume re-runs dish-in style search, `DishInfo.ini` gets resume info. Dish-out (SY113): drawer opens, `DishInfo.ini` gets end info and schedule corrected, `Drawer○○.ini` entry cleared.

## 6. Log, language, input devices (SY114–116)
| Item | Value |
|---|---|
| Data log | temperature, CO2, O2; interval **1–60 min (1 min units)**; stored in internal DB, **24000 points** (older deleted); USB CSV with period selection; **6000 points per CSV file** (new file beyond); graphed in log-view mode (SY114001–011) |
| Event log | internal DB, **24000 points**; USB output; CSV 6000 per file; columns date-time, category, content (SY114012–019) |
| Language | switchable in user mode; per-language setting files in the device (SY115) |
| Mouse | cursor move, left click only (SY116001–003) |
| Keyboard | accepted only in listed situations (dish-in info, setting numbers by arrows, network input, log output destination …); allowed keys: letters, digits, symbols, ten-key, 半角/全角, CapsLock, Shift, Space, Backspace, Delete, arrows (SY116004–024) |

## 7. Notice function (SY117) and alarm function (SY118)
- Notice common: blue lamp 2 Hz, 50 % duty; buzzer parameters "to be decided after consultation" (SY117001–007); buzzer stop by long-press, mute mark; several notices alternate every 3 s (SY117008–016).
- Alarm common: red lamp 2 Hz, 50 % duty, EN 60601-1-8; buzzer parameters "to be decided" (SY118001–017).

| Group | Items (IDs) |
|---|---|
| Notices | camera communication (SY117017–030), camera illumination not lit (SY117031–043), well detection (SY117044–058), dish position (SY117059–073), embryo confirmation (SY117074–086), pause-release proposal (SY117087–096), stage communication (SY117097–107), touch-panel monitor communication (SY117108–117), shut-off circuit latch (SY117118–127), EEPROM memory / checksum, system watchdog (WDT), image-save destination (falls back to internal storage, retries NAS, then moves images), consumable replacement (filter, fan), grease replacement (stage; SY117167–177) |
| Alarms — temperature | drawer / chamber / surroundings over-temp and under-temp (under-temp monitoring starts **30 min after start-up**), hardware over-temp (3rd heater cut-off; SY118100–107) |
| Alarms — gas | CO2 / O2 over- / under-concentration (monitoring starts after a **10 min** delay; set value and delay in factory mode), overflow / underflow of flow sensors A and B (SY118168–190) |
| Alarms — others | drawer-open (SY118191–203), temperature-sensor fault (open → over-temp overlap, short → under-temp overlap; SY118204–217), **CO2 sensor fault → CO2 supply stop (SY118218–230)**, **O2 sensor fault → N2 supply stop (SY118231–243)**, camera illumination abnormal lighting (SY118248–), culture controller communication (all heaters / valves power off; SY118260–), gas circulation |

## 8. Safety function (SY119)
Culture controller watchdog (external IC, clear pulse 100 ms); imaging-controller watchdog monitored from the culture controller; application alive-monitoring (mutual, with log); ADC monitoring (no variation for a set time → hardware reset); **culture control independent of the PC** (temperature, CO2, O2, notice / alarm monitoring, analog outputs run on the culture controller; SY119013–019); over-heat cut-off circuit (comparator, no software; heater cut-off, release after 90 s, again after 30 s, 3rd cut-off held until power re-cycle; SY119020–031); temperature-sensor open-circuit detection circuit (same pattern).

## Open points
- **OPEN-212** · Trạng thái: mở · File name says R03 but the revision table lists only Rev 01 (2021/06/25) and Rev 02 (2025/04/14 第二版); the delta xlsx calls its base "R01, 20220630", a different date from this document's Rev 01. The R01 edition is not in the workspace · Nguồn: docx cover table; [SYS](sysreq-250415.md).
- **OPEN-213** · Trạng thái: mở · Images (block diagram SY105002, piping SY105003, GUI examples) not read; the two 追加 boxes of the block diagram cannot be tied to the delta's O2 B / pressure switch · Nguồn: docx.
- **OPEN-214** · Trạng thái: mở · Printed inconsistencies kept as in source: analog current "10 ch" vs voltage "12 ch" with 12 listed items (SY106028 / SY106035); SY110021 says "CO2" in the O2 calibration; "AC50V" line of controller C (SY106136); notice-lamp / buzzer parameters "to be decided" · Nguồn: docx.
- **OPEN-215** · Trạng thái: mở · Items marked 保留 / 未定 / 変更予定 (illumination controller, PC controller, A/B/C board types, XYZ motor type) are undecided in this issue; current status is in newer docs ([DE630-boards](de630-boards.md)) · Nguồn: docx.

## Policy findings
- No class A data and no credentials found. Labels only, no values: dish-in field names 患者名 / 患者ID (SY107059 area, SY111030 folder-structure text box); revision table person names (cover, omitted).

## Conflicts listed in design-vs-software

Differences recorded in [design-vs-software.md](../design-vs-software.md) that involve this document and are not discussed above:

- C-82: System requirement revision cited

---
type: reference
owner: quan-nm2
updated: 2026-12-15
sources: [doc:DE630-boards]
authority: customer-old-design
---
# DE630 — 設計仕様書 (ハードウェア 培養コントローラー A / B / C 基板) (Design Spec, culture controller boards A / B / C – hardware)

Old design (Pulstec / ASTEC customer document), information only: the delivered TL4 software wins. Differences with the software are listed in [design-vs-software](../design-vs-software.md).
- Sources (3 PDFs, Japanese, publisher パルステック工業 for アステック): all under `docs/customer-old/20260413_CCM_CHRONOS_仕様書/`
  - A board: `MD09-DE63001M-2_設計仕様書 (ハードウェア 培養コントローラーA基板).pdf` · 管理番号 MD09-DE63001M-2 · **3版 2025.10.07** (file "-2" ≠ edition; 初版 2023.03.17, 2版 2023.12.25, 3版 2025.10.07) · 47 PDF pages (printed p = PDF p − 4) · board name / no. **B-N540037-010-2 / 2211-9203-00**
  - B board: `MD09-DE63002M-1_設計仕様書 (ハードウェア 培養コントローラーB基板).pdf` · MD09-DE63002M-1 · **2版 2023.12.25** (初版 2023.03.17) · 35 PDF pages · board **B-N540037-020-1 / 2211-9201-00**
  - C board: `MD09-DE63003M-1_設計仕様書 (ハードウェア 培養コントローラーC基板).pdf` · MD09-DE63003M-1 · **第2版 2024.04.04** (初版 2023.03.17) · 29 PDF pages · board **B-N540037-030-1 / 2211-9202-00**

## Scope
Hardware design of the three culture-controller boards of the 新型タイムラプスインキュベーター: **A** = top controller (RX64M CPU, USB to PC, CO2 / O2 / pressure sensors, valves, lamps, buzzer, DAC outputs, USB-I/O), **B** = temperature / flow controller (RX64M CPU + FPGA, 14 temperature sensors, 2 flow sensors, heater cut-off latch), **C** = power stage (heater / pump drivers, camera / light-controller / display-panel / motor-driver power). Chain: PC —USB— A —UART— B —I/O— C.

## Section map
| Doc | § | Title | PDF p. | Key content |
|---|---|---|---|---|
| A | 1–3 | 概要 / 関連文書 / 構成 | 5–9 | board no., supply (+5 V ≤2.5 A, +12 V ≤12 A), env. 20–30 °C, 5 min warm-up; function overview; block diagram |
| A | 4 | CPU | 10–14 | RX64M (R5F564MLHDFC#31), CodeFlash 4 MB, RAM 512 KB, DataFlash 64 KB, USB0, IRQ, UART, SPI, I2C, PWM, RS485, I/O table, E1 debug |
| A | 5 | Reset | 15–16 | WDT IC BD87A29FVM-TR, resets, WDT switch |
| A | 6 | USB-I/O | 17–19 | FT4232H, 4 ports (ADBUS … DDBUS), auto-loading board IO, PC control lines |
| A | 7 | CO2/O2 sensor (+ pressure, ADC) | 20–21 | sensor models and conversion formulas, ADS7951 ADC with power-cycle reset |
| A | 8–12 | valve / 3-way valve / fan / lamp / buzzer | 22–28 | 2-way valves A / B, 3-way valves A / B, large 3-way valves CO2 / N2 (added), cooling fans, lamps + LED (added), buzzer |
| A | 13–18 | voltage out / current out / RS485 / alarm contact / power-monitor contact / RS485 to motor driver | 29–34 | 12-ch DAC outputs, RS485 9600 bps, contacts, FT234XD + LTC1484 motor-driver link |
| A | 19–21 | 電源 / コネクタ / 外形 | 35–47 | power tree, connectors CN101–CN137 (pin tables; new CN128–CN137 for O2 sensor B, LED, large 3-way valve, pressure sensor, PC power) |
| B | 1–4 | 概要 … CPU | 5–13 | supply +5 V ≤2 A / +12 V ≤1 A; RX64M, no USB, external bus 16 bit to FPGA, UART, 2 SPI, I/O |
| B | 5–6 | FPGA / Reset | 14–15 | FPGA details in MD09-DE63004M; WDT 4.7 s |
| B | 7–8 | temperature / flow sensor | 16–18 | thermistors, linearisation polynomial, ADCs |
| B | 9–15 | light error / heater cut-off / stop control / heater I/O / pump I/O / external power I/O / drawer-open sensors | 19–26 | cut-off comparator + latch, stop-signal OR, 14 heater lines, 2 pump lines, 4 power lines, 10 proximity sensors |
| B | 16–18 | 電源 / コネクタ / 外形 | 27–35 | +3.3 / 1.8 / 1.0 V for FPGA, power sequencing |
| C | 1–3 | 概要 … 構成 | 4–8 | supplies +5 V ≤3 A, +12 V ≤1 A, +12 V heater ≤18 A, +24 V ≤7 A (to be measured by アステック), AC100 V pump ≤0.5 A |
| C | 4–7 | drawer / chamber / surround heaters, pump | 9–17 | FET + relay chains, cut-off relays, triac pump drive |
| C | 8–12 | camera / light / panel / motor-driver power, power block | 18–22 | FET power switches |
| C | 13–14 | コネクタ / 外形 | 23–29 | CN801… |

## A board key facts (DE63001)
- **CPU / memory** (§4): RX64M 24 MHz crystal (spread spectrum ±2.0 %), CodeFlash 4 MB, RAM 512 KB, DataFlash 64 KB. Interrupts IRQ8 / IRQ9 from PC, IRQ0 from B board. UART: TXD0 / RXD0 debug, **TXD7 / RXD7 B board** (⚠️ DS653 §3.1.6 says SCI0 / SCI2 — channel names differ between the documents). SPI 10 MHz (SDO4 = ADC, SDO5 = DAC), I2C 100 / 400 kHz to the buzzer potentiometer (address 0101111b, AD5121), PWM MTIOC0B buzzer 150 Hz–1 kHz, RS485 on TXD3 / RXD3.
- **I/O signals** (§4.11): DIPSW0–3 (H = OFF), USB VBUS0 / VBUS1 power-connection bits, WDT enable switch, PC power monitor, DAC beacon input, valve-stop signal, **HW version identification 2 bit: 00b = B-N540037-010-1, 01b = B-N540037-010-2, 10b / 11b spare**; outputs: heater / pump stop (CPU side, OR-ed with USB-I/O), B-board CPU reset, LEDs, valves A / B, 3-way valves, lamps (operation / notice H = ON, alarm L = ON), alarm contact (H = COM-NO), RS485 driver / receiver enable, WDT clock every 100 ms, ADC / DAC power ON, op-amp Hi-Z, PC reset, LED outputs, large 3-way valve (H = spare side).
- **Reset / WDT** (§5): BD87A29FVM-TR; CPU clock input interval 100 ms, **monitor time 4700 ms**, reset time 1566 ms, delay 324 ms; reset sources: power-on, WDT, PC (via USB-I/O), manual button; CPU can reset the PC; WDT enable slide switch (state read by CPU).
- **USB-I/O** (§6): FTDI **FT4232H** (USB2.0 High-Speed), all ports ASYNC BitBang. Ports: auto-loading board inputs READY (D0), BUSY (D1); outputs READY, drawer open (D1), drawer close (D2), drawer number bits D3–D6 (drawer 1…10, None = 0); GPOUT0–3 inputs; **DDBUS: D0–D3 GPIN, D4 CPU reset (L = reset, H = normal), D5 valve stop (L = stop, H = normal), D6 heater stop (H = stop), D7 pump stop (H = stop)**; heater / pump stop outputs are OR-ed with the CPU's; default so valve / heater / pump do not stop when the A board resets the PC (valve pull-up, heater / pump pull-down).
- **Sensors** (§7): CO2 sensor A / B GSIS-020A (SSC), 0–1 V = 0–20 %, ×2 amp, CO2 [%] = 0.01 × VOUT [mV]; O2 sensor A / B FCX-MV-F (Fujikura), log output 1–256 mV = 0.1–25 %, ×8 amp, O2 [%] = {1 − exp(−(VOUT/8)/891)} × 100; pressure sensors CO2 / N2 PSE540A-R06 (SMC) 0–1 MPa (extended −0.1…0 MPa), ×0.5 amp, **pressure [MPa] = 0.5 × VOUT [V] − 0.25**; single 12-bit 8-ch ADC **ADS7951** shared by CO2 A / B, O2 A / B, pressure CO2 / N2; ADC power through a load switch (CPU can power-cycle = "ADC reset", H = ON).
- **Actuators** (§8–12): 2-way NC valves A (CO2) / B (O2) VDW12HZ1DX36, 3-way valves A / B VDW250-6G-2-M5 (ON = air side / OFF = gas side), **large 3-way valves CO2 / N2 VDW350-6G-2-01-A (ON = spare side / OFF = main side)**, valve-stop line (L = all OFF); cooling fans A / B; lamps AP8M211 (PW / S / R); LEDs ×4 Dialight 559-0202-007F (CO2 main / spare, N2 main / spare); buzzer CCG-1206 with burst spec notice 2 kHz / alarm 800 Hz per EN60601-1-8 (spec table: notice 1000 pulses, alarm 400 pulses).
- **Outputs** (§13–18): DAC AD5674 (12-bit 16-ch; alt. AD5679) 12-ch monitor output 0–5 V / 4–20 mA (XTR111): drawer 1–10 temp 0–50 °C, CO2 (sensor A) 0–20 %, O2 0–50 %, plus a 0–5 V beacon channel looped back to the CPU for DAC-abnormality detection (power OFF → ON = DAC reset); RS485 9600 bps SN65HVD78 (external monitoring); alarm contact and power-monitor contact relay G6B-2114P-US (1a1b, AC250 V 5 A); motor-driver link: USB-to-UART FT234XD (bus powered) + RS485 LTC1484, **up to 230 400 bps** (driver side max).
- **Power / connectors** (§19–20): +5 V, +12 V, +3.3 V; PC supply +12 V ≤8.5 A; CN103 / CN104 / CN126 USB, CN105 PC link, CN106 B-board CPU link, CN107 JTAG, CN108 debug, CN109 / CN110 CO2 A / B, CN111 O2 A, CN128 O2 B, CN112–115 valves, CN129–CN132 LEDs, CN133 / CN134 large 3-way valves, CN135 / CN136 pressure sensors, CN137 PC power. Pin tables not digested.
- **Revision 3版 (2025.10.07)** adds: board no. change, O2 sensor B + pressure sensor circuits, CO2 sensor change, large 3-way valve circuit, LED circuit, buzzer model change, connectors CN128–CN137, PC power supply connector (DE63001 改定履歴).

## B board key facts (DE63002)
- **Role** (§3): CPU (PID temperature control → FPGA), FPGA (heater / pump / external-power I/O output, receives light-controller error and drawer-open signals → IRQ8), temperature ADC, flow ADC, comparator + latch heater cut-off, WDT IC. UART to A (TXD7 / RXD7), IRQ14 from A; **no USB**.
- **Sensors** (§7–8): thermistor 103AT-2 (SEMITEC, 10 kΩ, B = 3435 K) ×14 (drawer 10, chamber 3, chamber surround 1), linearised amp, 5th-order polynomial for temperature; control range +35.00…+39.00 °C, display 0.0–80.0 °C; ADC **AD4695BCPZ** (alt. AD4696); flow sensor D6F-P0010A1 (Omron, 0–1 L/min) ×2, ADC ADS7958 (alt. ADS7959).
- **HW version identification 2 bit** (§4.8): 00b = AD4695 + ADS7958 (temperature + flow ADC), 01b = AD4696 + ADS7959, 10b / 11b spare.
- **Heater cut-off** (§10): comparators with latch; low threshold 0.156 V (≈ −17 °C, sensor open), high threshold 1.166 V (≈ +45 °C, sensor short); 12 cut-off I/O (drawer ×10, chamber ×1 for 3 chambers, surround ×1) + one all-heater line; latch resettable by one CPU I/O, latch output readable by CPU (H = abnormal); heater drivers are on the C board.
- **Stop control** (§11): PC heater-stop I/O①, pump-stop I/O① OR FPGA / CPU I/O② → heater / pump stop to C board. **Output lines**: heater 14 (drawer 10, chamber 3, surround 1), pump 2, external power 4 (camera, light controller, display / operation panel, motor driver), drawer-open sensors 10 (E2S-W13, H = open), light-controller error (L = error) (§9, §12–15).
- WDT: same BD87A29FVM-TR numbers as A (monitor 4700 ms). Power: +5 V, +12 V, FPGA rails +3.3 / 1.8 / 1.0 V with power-on sequencing (§16).

## C board key facts (DE63003)
- Heaters (12 V silicone rubber): drawer ×10 (6 W each), chamber ×3 (≈10–11 W; chamber 1 / 3 = side 4 W + extra heater beside drawer 1 / 10 6 W in parallel), surround ×1 (≤120 W / ≤10 A, FET RS1E350BNTB1); FET switching from B-board lines; cut-off relays: per-drawer (G5V-1-DC12), all-chamber, **all-heater relay (1) drawers + chambers and (2) surround** driven by the heater-stop I/O; all relay lines "H = cut off".
- Pump: electromagnetic air pump MV-10F ×2 in series at AC50 V, 2 circuits (1 spare), triac TLP3062A + L4004D3, relay cut-off by pump-stop I/O.
- Power outputs from B-board I/O: camera +24 V (STC-BBS500GE-BC, 3.6 W; 12 / 24 V selectable), light controller +12 V (2102-9203-01), display / operation panel +5 V (GTWX101VHB00P, 1.5 A typ), **motor driver +24 V** (AZD-KR2D ×3; XYZ stage motors X AZM26AK, Y / Z AZM24AK, Oriental Motor). Inrush-limiting capacitor on every FET gate-source.
- 第2版 (2024.04.04): heaters changed to DC drive, triac model, light-controller / XYZ motor models, power block, connector names.

## Open points / not digested
- Block diagrams, circuit figures, board outlines and the connector pin tables (A p.37–46, B p.29–34, C p.23–28) are images / long tables: not digested. FPGA design (MD09-DE63004M) and register map (MD09-DE63005M) not available.
- Revision-history author names not copied.

## Conflicts listed in design-vs-software

Differences recorded in [design-vs-software.md](../design-vs-software.md) that involve this document and are not discussed above:

- C-72: Pressure sensing device
- C-73: UART channel numbers

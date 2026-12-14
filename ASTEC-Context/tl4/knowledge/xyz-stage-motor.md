---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-kb-tl4-xyz-stage-motor]
---
# XYZ stage and motors

Behaviour of the delivered TL4 software as read by FJS (source of December 2026), with the design documents where they agree. Differences with the old design: [design-vs-software](design-vs-software.md). Code-level detail stays in the code repository.

Source priority agreed by the PL-BrSE (2026-11-03): delivered software first, then the AIIC motor design workbook ([vn-motorxyz](external-docs/vn-motorxyz.md)), then the Pulstec specifications ([ds652](external-docs/ds652.md), reference only). The Oriental Motor manuals give the meaning of registers and alarms ([hm-60262e](external-docs/hm-60262e.md), Japanese edition [hm-60252j](external-docs/hm-60252j.md), RS-485 mini driver [hm-60423j](external-docs/hm-60423j.md)). Terms: [stage and motor glossary](../../shared/knowledge/glossary/stage-and-motor.md).

## Hardware chain

PC (TL-4 app) → serial port `COM<n>` → RS-485, Modbus RTU → three AZ mini drivers on one line → AZ motors with ABZO sensor (absolute, battery-less) → stage.

| Item | Value |
|---|---|
| Serial line | 230400 bps, 8 data bits, even parity, 1 stop bit, no flow control. 230400 bps = factory setting SW1-No.3 ON (HM-60423J p.22). |
| Port | Chosen by number only: `DeviceControl.ini [Motor] COM-Number` (default 1, range 1–256). No USB VID / PID or device-name check. `COM-DevInsPath` is read and logged only. |
| Slave IDs | X 1, Y 2, Z 3 (`[Motor] SlaveAddress-X/-Y/-Z`, range 1–31). ID share (slave 15, 0980h–09BDh) is not used. |
| Motor power | Switched by Incubator A (培養A) through its motor-driver power bit. |
| Driver | AZD-KR2D (Oriental Motor), αSTEP AZ series mini driver RS-485 (DS652 1.7, 2.2.5). |
| XY stage | ATC-9-2A. Speed limits in DS652 3.1.8 are "神津精機様による計算値". |
| Z stage | ZA05A-W2C01-1Q, motor AZM24AK, max 2.5 mm/s "(?)" (ASTEC Q&A, [qa-motor-units](external-docs/qa-motor-units.md); see C-31). |
| Limit sensor | F-116 (KOHZU), from the Pulstec image. |

The software contains no motor or driver model name. The AZ series can be recognised only from the registers it uses.

### Axes and units

| Axis | Old design (VN-MotorXYZ §8) | Software |
|---|---|---|
| X | AZM26AK, ball screw lead 4 mm, 0.004 mm at 1000 P/R, max 40 mm/s, ±220 mm (mech. ±222) | 4.0 µm/step; 0–111000 step = 0–444 mm |
| Y | AZM24AK, lead 1 mm, 0.001 mm, max 10 mm/s, ±15 mm (mech. ±15.8) | 1.0 µm/step; 0–31600 step = 0–31.6 mm |
| Z | 1/4 wedge, lead 1.0 mm, 0.25 µm | 0.25 µm/step; 0–10000 step = 0–2.5 mm ("from customer requirement") |

- Speed limit per axis: 10000 Hz = 40 / 10 / 2.5 mm/s for X / Y / Z. Same as the old design and DS652 (Z limit 2500 µm/s).
- Z targets outside 0–10000 step are rejected without an abnormality (see [errors-messages](errors-messages.md)).
- The system requirement says Z ±2.5 mm; the software uses 0–2.5 mm. Open point.
- Inference (medium): Z is the fine-focus axis (0.25 µm/step, short travel, low default speeds).

### Origin (home)

- The ABZO absolute position is preset once at the physical origin, from the driver or from MEXE02 ([mexe02](external-docs/mexe02.md), [az-home-preset](external-docs/az-home-preset.md)). The sensor keeps coordinate 0 after power-off, so no homing is needed at each start (ASTEC Q&A; see C-163).
- The app never presets the origin and never does sensor homing. At start-up it only checks that the X / Y / Z origins are set (ABSPEN bit). If an origin is not set, it reports "origin not set" (原点未設定) and continues.
- "Return to origin" in the app = driver ZHOME (return-to-home operation), after an ABSPEN check.
- "押し当て" in the app = a Jog push move, not homing.
- X / Y ZHOME: when the axis is far from home (|position| > 11750 step), the app first moves it near home (2937 step). If reading the position or this move fails, ZHOME is not started; the home-operation error or the move abnormality is reported.

## Modbus frames

- FC03 read (8-byte query). FC06 write one register (commands at 0079h). FC10 write multiple (direct data, 0284h, ZHOME parameters, alarm reset). FC10 carries 1–123 registers.
- Exception response = FC + 80h, 5 bytes. Data big-endian, CRC little-endian (HM-60262E p.233).
- Response check order: length ≥ 5 → slave ID → cut to the expected length (late extra bytes ignored) → CRC → exception → function code → for FC06 / FC10 the echo of address and value / count must match. An echo mismatch counts as a failure and is retried.

## Register map

HM-60262E page numbers = PDF pages of the copy in the knowledge base (the old design cites another edition; see C-34).

| Address | Manual name | Use in the software |
|---|---|---|
| 0058h–0067h | Direct data: data no., type, position, speed, starting / changing rate, stopping decel, current, trigger (p.342-343) | FC10, 16 words: data no. 0, type, position, speed, accel rate, decel rate, current 100 %, trigger "all reflected". Continuous move: type 17, position 1, ±speed, rates 1, current 100 %. |
| 0079h | Driver input command, automatic OFF after 250 µs (p.337) | ZHOME (0010h), STOP (0020h) |
| 0080h–0081h | Present alarm (p.348) | Read when ALM-A is ON (low 16 bits) |
| 00C6h / 00CCh / 00D0h | Command position / feedback position / feedback speed (p.349) | Current position = feedback position; speed for diagnostics; command position for the resend check |
| 0178h | IO status, upper: bit0 HOME-END, bit1 ABSPEN (p.352, 359) | ABSPEN before ZHOME, before absolute moves and at start-up; HOME-END after ZHOME |
| 0179h | IO status, lower: bit1 ALM-A, bit4 READY, bit6 MOVE, bit8 SYS-BSY, bit10 IN-POS (p.359) | Polled during every move |
| 017Dh | IO status 7 lower: bit12 DCMD-RDY (p.359) | Must be ON before a direct-data or continuous move |
| 0180h–0181h | Alarm reset (p.345) | Write 0 → 1 → 0, 10 ms apart; no retry |
| 0284h–0285h | Starting speed, 0–4,000,000 Hz, default 500, update B (p.388) | Written to RAM when the value must change (no upper-limit check) |
| 028Eh–028Fh | Accel / decel unit: 0 = kHz/s (default), 1 = s, 2 = ms/kHz; update C (p.388) | Read once per driver; used to convert accel / decel times. Read error or unknown value → kHz/s, read again next time. |
| 02B0h–02B5h | ZHOME operating speed / accel-decel / starting speed (p.390) | FC10, 6 words, written before each ZHOME |
| 007Dh, 007Fh, 0148h, 0480h | Input command (reference), supply voltage, … | Defined, not used |

The app writes no driver communication parameter (1380h–1392h). Inference (high): the driver-side values must match the host values above and are set outside the app (MEXE02 or switches).

Direct-data types used (HM-60262E p.342):

| Type | Use |
|---|---|
| 1 Absolute | Absolute moves |
| 2 Incremental (command position) | Relative moves |
| 17 Continuous push-motion | Jog hold, AF scan, continuous-Z capture |
| 21 Incremental push-motion | Moves shorter than 5 step |

Other types (3, 7–16, 18, 20, 22) are not used.

## Speed profile

1. Factory screen モータースピード設定 stores, per mode (Drive / Capture / Jog / Origin) and per axis: initial and top speed [µm/s], accel / decel time [ms], 台形 / 矩形. Values are kept in the factory parameter file. Defaults come from `Setting_Default.ini` sections `[MOTOR-DRIVE]`, `[MOTOR-CAPTURE]`, `[MOTOR-JOG]`, `[MOTOR-ORIGN]` (spelling as in the file).
2. When a mode is selected, Hz = round(µm/s ÷ µm/step). A value ≤ 0 falls back to a built-in default. With `TL-4.ini [PARAM] ShortenTaktTime = 1` the top speed is capped at 10000 Hz.
3. Starting speed (0284h) is written when it must change. Jog: starting speed = top speed (no ramp). Other modes: starting speed = initial speed.
4. Accel / decel rate per command, in the unit read from 028Eh. For kHz/s: rate = round((top − start) × 1000 ÷ ms), clamped to 1 … 1,000,000,000. ZHOME uses one rate for accel and decel.
5. 台形 / 矩形 is stored but not sent to the driver.

| Mode | Initial µm/s → Hz (X / Y / Z) | Top µm/s → Hz (X / Y / Z) | Accel / decel ms | 0284h | Rate Hz/s (X / Y / Z) |
|---|---|---|---|---|---|
| Drive | 2000→500 / 1000→1000 / 125→500 | 40000→10000 / 10000→10000 / 2500→10000 | 250 / 100 / 5 | 500 / 1000 / 500 | 38,000 / 90,000 / 1,900,000 |
| Capture | as Drive | 30000→7500 / 10000→10000 / 1500→6000 | 250 / 100 / 3 | 500 / 1000 / 500 | 28,000 / 90,000 / 1,833,333 |
| Jog | 10→3 / 10→10 / 5→20 | 20→5 / 20→20 / 10→40 | 1 / 1 / 1 | = top: 5 / 20 / 40 | n/a (push / continuous at starting speed) |
| Origin | 2000→500 / 500→500 / 125→500 | 20000→5000 / 5000→5000 / 750→3000 | 250 / 50 / 5 | 500 / 500 / 500 | 18,000 / 90,000 / 500,000 |

- Setting ranges: speed X 0–40000, Y 0–10000, Z 0–2500 µm/s. Time X / Y 0–5000, Z 0–2500 ms. Jog and Origin have one combined accel / decel time (decel time not stored).
- Built-in fallbacks (setting ≤ 0): initial 500 Hz; top Drive / Capture / Origin 5000 / 3000 / 1000 Hz, Jog 2 / 10 / 30 Hz; time 250 / 100 / 50 ms.
- Continuous-Z capture sets its own Z speed, and AF sets its own Z accel / decel time. Both stay until the next mode change. See [continuous-z-capture](continuous-z-capture.md) and [autofocus](autofocus.md).
- Speeds are set on the Factory screen only (not in Maintenance). See C-33 and C-143.

### Move behaviour

- Before a move the app reads the current position. A zero-distance move is skipped.
- Moves shorter than 5 step use incremental push-motion (type 21) at the Jog top speed (5 / 20 / 40 Hz).
- Jog hold uses continuous push-motion (type 17) with starting speed = top speed.
- Automatic mode for XY moves: Drive when the first axis (X if |ΔX| ≥ 5 step, else Y) moves more than 11750 step, else Capture.
- Simultaneous X / Y moves for centre correction when `TL-4.ini [PARAM] Enable_SimultaneousXY = 1` (default 1).
- "Origin Soft" in manual control = Origin-mode speed, then an absolute move to 0 without automatic mode selection.
- A relative offset for all wells of a drawer (old design) is not implemented. Only centring relative moves, Z batch and anchor interpolation exist.

## Z evacuation, Z interlock, start-up Z

| Rule | Value |
|---|---|
| Long XY move → Z evacuates first | \|ΔX\| > 5500 step (22 mm) or \|ΔY\| > 22000 step (22 mm) → Z to 200 step (50 µm). XY move: X → Y → Z back. XYZ move: X → Y → Z to target. Single X / Y absolute move and X incremental move: only when Z > 220 step; Z returns afterwards. |
| Speed mode of the evacuation | XY / XYZ absolute moves and the worker retry: Z evacuates in the XY mode (Drive or Capture, rule above). A simultaneous XY move keeps the mode it already set. |
| `DeviceControl.ini [Debug] EvacuateZHome` (default 0) | Any value ≠ 0: inside each evacuation, Z 200 step → ZHOME at Origin-mode Z speed → Z 200 step. 0 = evacuation move only. |
| Z interlock | An X / Y absolute move or X / Y ZHOME is refused when the measured Z > 12000 step (3 mm). MSG041007 "AppCtrl avoid Z-axis collision" is always reported (never muted). |
| Start-up | After the motor settings are applied, Z moves to 200 step. Z origin not set → skipped, start-up continues. Other failure → start-up aborted with a motor error. |
| Stop on exit / start-up | Axes still moving are stopped before the motor port is closed at app exit, and before the driver-state recovery at start-up. |

- Inference (medium): an app-commanded Z cannot exceed 10000 step, so only a physical or feedback overshoot can trigger the 12000-step interlock. The interlock value is above the Z travel limit (see C-36, C-160). Confirm with AIIC.
- The values 22 mm / Z 200 step / 3 mm have no design-document or manual source. An older software comment named "the old app TL-4.exe". See C-36.
- Old design: `EvacuateZHome` = Z home when moving between dishes. See C-33.
- Continuous-Z scan: speed utilisation 1, approach margin 0. When `TL-4.ini [PARAM] Enable_WellAdjust-XY = 0` the alternating-direction scan is used; when it is 1 (default) the well-centre version is used. See [continuous-z-capture](continuous-z-capture.md).

## Retry and reconnect

| Level | Behaviour |
|---|---|
| Frame | At least 3 ms after the previous frame (shared by the 3 drivers; manual HM-60262E p.232 asks ≥ 3.0 ms). Write wait 20 ms. First byte within 50 ms, then 50 ms loops to the full length. Buffers are cleared after a write failure. |
| Driver command | 1 send + 3 retries (5 ms apart) for read, direct data, ZHOME, continuous move, STOP and 0284h. Alarm reset: no retry. Relative moves (types 2 / 3 / 21 / 22): before each resend the command position (00C6h) is compared with the value before sending. Changed → no resend (already executed). Unreadable → communication error. |
| Motion wait | Direct data: the expected time is computed before sending; poll every 20 ms until expected time + 3.0 s, then STOP. Absolute move / ZHOME: feedback position unreadable → communication error, move not started. ZHOME: poll every 100 ms, start wait 600 ms. Continuous move: MOVE must be ON within 1000 ms, else STOP + motion timeout. STOP: MOVE OFF within 1000 ms. |
| Start-up connect | 8 tries (open + init + communication check, 3000 ms apart) → motor power OFF → ON → 8 more tries. Then alarm recovery; if that fails, power cycle + 8 tries. |
| Shooting worker | A long XY move first runs the Z evacuation step (in the XY speed mode; Z back if there is no Z target). On failure: reconnect the COM port → retry from the failed step → motor power OFF / ON + reconnect + wait for the drivers to answer (up to 10000 ms, every 500 ms) → retry. Final result: the driver-alarm abnormality if the last failure was an alarm, else "Failed to communicate with the motor driver" (MSG040204 / 040304 / 040404). No retry on Z interlock or origin not set. Move reports, including alarms, are muted during the retry. |

- The worker retries every failure type (see C-38). Other causes, such as an out-of-range target, still end in the communication-failure message.
- The power cycle sends OFF then ON with no wait between. The manual asks for communication to start ≥ 1 s after power-on (HM-60262E p.284). Inference (medium): the first reconnect after a power cycle may meet a driver that is still booting; the 10000 ms wait covers this.

## Driver alarms

When ALM-A is ON the app reads the present alarm (0080h) and raises the matching abnormality. An alarm raises only its alarm abnormality (no extra "operation failed"). It goes through the same retry gate as move failures. All motor abnormalities are level Information, with dialog, cleared automatically, content "Please contact the manufacturer."

Message ID = `MSG04` + axis (X `02`, Y `03`, Z `04`) + suffix. Example: X overcurrent = MSG040221. Alarm names follow HM-60262E p.433-439.

| Alarm code | Meaning | Suffix | Reset by driver alarm reset (manual) |
|---|---|---|---|
| 10h | Excessive position deviation | 20 | yes |
| 20h | Overcurrent | 21 | no |
| 21h | Main circuit overheat | 22 | yes |
| 22h | Overvoltage | 23 | yes (DC) |
| 23h | Main power off | 24 | — |
| 25h | Undervoltage | 25 | yes |
| 26h | Motor overheat | 26 | yes |
| 28h | Sensor error | 27 | no |
| 29h | CPU peripheral circuit error (mini driver, HM-60423J p.55) | 28 | — |
| 2Ah | ABZO sensor communication error | 29 | no |
| 30h | Overload | 2A | yes |
| 31h | Overspeed | 2B | yes |
| 33h | Absolute position error | 2C | no (preset / home) |
| 34h | Command pulse error | 2D | — |
| 41h | EEPROM error | 2E | no |
| 42h / 43h | Initial sensor error / initial rotation error | 2F / 30 | — |
| 44h | Encoder EEPROM error | 31 | — |
| 45h | Motor combination error | 32 | — |
| 4Ah | Home seeking incomplete | 33 | — |
| 51h / 53h | Regeneration resistor overheat / HWTO input circuit error | 34 / 35 | — |
| 60h–64h | LS simultaneous input, LS reverse connection, home operation error, home not detected, TIM / Z / SLIT signal error | 36–3A | — |
| 66h / 67h | Hardware overtravel / software overtravel | 3B / 3C | yes |
| 68h / 6Ah | HWTO input detection / home seeking offset error | 3D / 3E | — |
| 6Dh | Mechanical overtravel | 3F | yes |
| 70h / 71h / 72h | Abnormal operation data / electronic gear setting error / wrap (round) setting error | 40 / 41 / 42 | — |
| 81h / 83h | Network bus error / communication switch setting error | 43 / 44 | — |
| 84h / 85h | RS-485 communication error / RS-485 communication timeout | 45 / 46 | yes |
| 88h / 89h / 8Ah | Command undefined / not executable (user I/F communication in progress) / not executable (NV memory processing) | 47 / 48 / 49 | — |
| 8Ch / 8Dh | Out of range / command not allowed | 4A / 4B | — |
| 8Eh | Network converter error | 4C | — |
| F0h | CPU error | 4D | power cycle |

"—" = not checked against the manual.

Handling:

- Every mapped alarm: report → alarm reset on that axis.
- Overload (30h) on X or Y: alarm reset → Z evacuation + Z interlock check → ZHOME of that axis at built-in speeds → report. Overload on Z: reset → ZHOME → report. If the reset fails, or the Z evacuation / interlock fails, ZHOME is skipped and the overload is still reported. During the evacuation, move abnormalities are muted; only the Z interlock is reported.
- The overload ZHOME rate also depends on the 028Eh unit.
- Unknown or unreadable alarm code: the alarm is reset on all three axes, and the caller reports its own "operation failed" message. See C-37.
- Failed moves, ZHOME and stop write a detail line to the debug log (driver message, status 0179h, status 017Dh, alarm code). Move, mode and COM-port log lines carry target / offset, axis and port name.

## Open points

- 028Eh unit and communication parameters (1386h / 1388h / 138Ah) on the real drivers are not verified (see C-32).
- Model of the USB / RS-485 converter in the TL4 unit: not in the software or vendor pages. Inference (high): any converter that appears as a Windows virtual COM port works; VCS08 is a candidate only ([vcs08](external-docs/vcs08.md)). Confirm with the PL-BrSE or ASTEC.
- Actual switch settings (SW1-No.3, SW3, ID) on the installed drivers. HM-60423J only explains the switches (see C-39).
- Who runs the home preset (MEXE02) and when (factory or installation). The ASTEC Q&A only says "preset once at the physical origin".
- Reason for U = 0.8 without focus images, and which PC configuration was chosen: not in the software. Ask ASTEC / AIIC.
- Z direction vs optics: light above the dish, camera / objective below (PL-BrSE, 2026-11-05). Whether Z + moves the optical unit up towards the dish, and whether the light moves with it, is not confirmed (see C-35). Ask ASTEC.
- System requirement Z ±2.5 mm vs software 0–2.5 mm: open.
- Source of the Z evacuation and interlock values (see C-36).
- The stage design documents (DD-STG open items 2–3) still describe the older alarm and retry behaviour.
- Product catalogue of the AZ series: [v-209](external-docs/v-209.md).

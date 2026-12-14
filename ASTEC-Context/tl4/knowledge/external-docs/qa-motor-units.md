---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:QA-MOTOR-UNITS]
authority: customer-current
---
# QA-MOTOR-UNITS — ASTEC answers to FJS: XYZ stage, motors, units, HOME coordinate (customer Q&A)

Current ASTEC document or answer. Where it differs from the delivered software, the difference is listed in [design-vs-software](../design-vs-software.md).
## Scope
Digest of one customer reply: a hardware extract from the stage drawings, then answers to 7 FJS questions on units (rev / mm / µm / step / Hz / rpm), the HOME coordinate and factory settings. Text only (no pictures or tables in the file). Class B (device specification). Order in the file: drawing extract → questions, each with an `→` answer.

## Content

### q.0 Drawing extract (customer data)
| Item | XY Stage Unit `ATC-9-2A` — X axis | Y axis | Z stage `ZA05A-W2C01-1Q` — Z axis |
|---|---|---|---|
| Travel | ±220 mm (mechanical ends ±222 mm) | ±15 mm (mechanical ends ±15.8 mm) | not stated |
| Motor | `AZM26AK` | `AZM24AK` | `AZM24AK` (the Z stage motor is a standard product) |
| Drive | precision ball screw, lead 4 mm | precision ball screw, lead 1 mm | 1/4-wedge + ball screw, lead 1.0 mm |
| Resolution (at 1000 P/R) | 0.004 mm | 0.001 mm | 0.25 µm = 0.00025 mm |
| Max speed | 40 mm/s | 10 mm/s | 2.5 mm/s, written "(?)" (unconfirmed) |
- A reference link to the Kohzu catalogue page of the Z stage is given. The "Attachment" line is empty (only the zip name appears).
- The customer asks that the drawing content be handled under the confidentiality agreement.

### q.1 "1 rev = 1.0 mm = 1000 µm — correct?"
→ Correct, but **changed**: X axis 1 rev = 4.0 mm; Y / Z axis 1 rev = 1.0 mm.

### q.2 Step ↔ µm (FJS understanding: 1 full-step 0.25 µm, 1/2 step 0.125 µm, 1/20 micro-step 0.0125 µm, max speed 1.25 mm/s)
→ Correct, but **changed**. Because the X lead differs from Y / Z, the control software must use a different mm/pulse per axis. Assumption given: 1000 P/R = 0.36°/pulse (1000 pulse = 360°). Result: X 0.004 mm/pulse, Y 0.001 mm/pulse, Z 0.00025 mm/pulse (Z includes the 1/4 wedge reduction).

### q.3 Hz ↔ step/s (FJS: Hz ≈ step/s = velocity_µm_per_s ÷ resolution_µm_per_step)
→ Agreed. Hz = target speed (µm/s) ÷ resolution (µm/step). Example X at max: 40000 ÷ 4 = 10000 Hz.
- Calculation from the answers (not stated by ASTEC): Y 10000 ÷ 1 = 10000 Hz; Z 2500 ÷ 0.25 = 10000 Hz — all three axes reach 10000 Hz at their maximum.

### q.4 rpm (FJS: rpm = velocity_µm_per_s ÷ 1000 × 60)
→ Agreed, with a note: the X lead is 4000 µm, so the divisor is 4000 for X (rpm = µm/s ÷ lead_µm × 60).
- Calculation (not stated by ASTEC): X 40000 ÷ 4000 × 60 = 600 rpm; Y 10000 ÷ 1000 × 60 = 600 rpm.

### q.5 HOME coordinate of the motor
→ Motors are Oriental Motor AZM series with the **ABZO sensor** (battery-less absolute sensor). Method: at the physical origin run **Preset** from the driver or from the support software **MEXE02**; the position is stored in the motor as origin = coordinate 0. Done once, the position survives power-off, so homing / origin return can be skipped at every start-up.

### q.6 Settings such as well coordinates and speeds (example IDs TL4-GCRS 3.37, 3.52, 3.53): managed how, entered before shipping?
→ Yes, they are entered at the factory.

### q.7 Reference documents for the setting method / initial values; other XYZ motor-control documents
→ The CHRONOS initial-setting file is attached (`初期設定資料_260220.zip`) but is "still expected to be updated". It is also the only XYZ motor-control document available (answer to the follow-up).

## Open points
- Z max speed "(?)" remains unconfirmed in the customer file (ASTEC / hardware documents).
- "Changed" (q.1, q.2) versus the SRS that FJS reads: ASTEC is still confirming internally; no revised SRS is in the source.
- The drawing extract has no Z travel and no driver model; the zip named in q.7 is not stored as a zip (only the xlsx digested in `INIT-PARAM-260220.md`).
- Who runs the preset (MEXE02) and when (factory / installation) is not described.
- Inference: (vừa) the Z speed 2500 µm/s in the Q&A equals the factory default top speed, so the "(?)" concerns the drawing, not the software default.

---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:AZ-home-preset]
authority: vendor
---
# AZ-home-preset — AZシリーズ 原点の確定方法 (Oriental Motor, 1-page leaflet)

Vendor document. How TL4 uses it belongs to the code repository.
## Scope
Leaflet on how to fix ("確定") the origin / home position of an AZ-series driver. At factory shipment **no origin is set**; it must be set once before operation, and the information is kept after power-off (AZ-home p.1). Three methods; details are in the driver manual (ドライバ編) and 機能編 (HM-60262E).

## Section map
| Method | Page | Content (own words) |
|---|---|---|
| ① HOME PRESET switch | p.1 | Move the output shaft by hand to the wanted origin → power main + control (DC24 V) → hold the HOME PRESET switch 1 s until the PWR/ALM LED blinks red + green together → within 3 s release, then press it again within 3 s → LED red+green lit, then green only = origin fixed. If the second press is late (> 3 s) the LED returns to steady green and the steps restart. |
| ② MEXE02 | p.1 | Toolbar → teaching / remote operation → move with the JOG buttons → click 位置プリセット and confirm with はい → origin written to the driver. |
| ③ P-PRESET input | p.1 | Turning the P-PRESET input ON rewrites command position and detected position to the "preset position" parameter value and writes NV memory. Not executable while the motor moves, during a PAUSE-input stop, or when the deviation between command and detected position is large (TLC output ON). |

## Differences vs the KB pages / other edition
- The leaflet pictures the standard AZD driver (terminal block, HOME PRESET switch beside the LEDs). The mini driver manual (`HM-60423J.md`, p.11) lists SW1 / SW2 / SW3, two LEDs, CN1–CN3 and the USB connector, with no HOME PRESET switch. Inference: on the TL4 mini driver (AZD-KR2D) method ① is not available; use ② (MEXE02 over the USB connector) or ③. Not verified on hardware.

## Open points
- Which method the assemblers used on TL4 units is not documented in the shared sources (VN-MotorXYZ only says "preset once").
- The leaflet is generic for the AZ series (2019年6月); the mini-driver manual and 機能編 HM-60262E win on conflict.

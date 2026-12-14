---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:VCS08]
authority: vendor
---
# VCS08 — コネクションサポートモジュール USB/RS-485変換モジュール (Oriental Motor)

Vendor document. How TL4 uses it belongs to the code repository.
## Scope
Product leaflet of the USB/RS-485 converter module VCS08: it turns a PC USB port into an RS-485 serial interface so the PC can drive RS-485-capable Oriental Motor drivers over Modbus. List price and download addresses are not copied.

## Section map
| Block | Page | Content |
|---|---|---|
| 特徴 | p.1 | Modbus control of RS-485 drivers from a PC; USB side and RS-485 side are isolated (GND separated); USB bus powered, no external supply; after installing the vendor device driver it works as a Windows COM port |
| 適用製品 | p.1 | AZ series driver AZD (positioning-built-in and RS-485 pulse-train types) plus AR, RKII, CRK, BLE, BLV families of RS-485 type |
| 仕様 | p.1 | USB 2.0 full speed 12 Mbps, Mini-B female; RS-485 EIA-485, half duplex, built-in 120 Ω termination, 9,600–230,400 bps; DC5 V, 70 mA (max 200 mA); 0–50 °C, ≤ 85 % RH; up to 31 drivers; termination ON at the end unit |
| 外形図 | p.1 | outline drawing (not summarised) |

## Differences vs the KB pages / other edition
- the topic xyz-stage-motor and [VN-MotorXYZ](vn-motorxyz.md) describe PC → RS-485 → 3 drivers without naming the converter; VCS08 is the vendor accessory for that link. Whether TL4 units use VCS08 or another converter is not stated in the leaflet or the shared sources.
- MEXE02 uses a different link: the vendor cable CC05IF-USB or a USB cable to the driver's own USB connector (see `MEXE02.md`), not VCS08.

## Open points
- Converter model installed in TL4 units: not documented here.
- Termination (120 Ω in VCS08 and SW3 on the last driver) and the device-driver version are installation items, not verified.

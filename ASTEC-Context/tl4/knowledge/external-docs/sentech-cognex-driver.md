---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:SENTECH-COGNEX-DRIVER]
authority: vendor
---
# (no doc no.) — COGNEX VisionPro driver installation for Sentech USB cameras (Sentech)

Vendor document. How TL4 uses it belongs to the code repository.
- Request:

## Scope
- Short Sentech technical note: how to install the COGNEX VisionPro driver that supports Sentech USB cameras.
- The driver ships inside the StCamSWare installer (custom install, one component to tick).
- Screenshots only illustrate the steps; not reproduced here. No camera model, VisionPro version or OS list is printed.

## Section map
| Page | Content |
|---|---|
| p.1 | Title, date, steps 1-4 (run installer, language, next, accept licence) |
| p.2 | Steps 5-7 (custom setup, install folder, component check); installation then runs to completion |

## Key steps
| Step | Action (own words) |
|---|---|
| 1 | Run the installer `StCamSWare_x64` (64-bit) or `StCamSWare_x86` (32-bit) (p.1) |
| 2-4 | Choose language, Next, accept licence, Next (p.1) |
| 5 | Choose "Custom" setup (カスタム), Next (p.2) |
| 6 | Choose install folder, Next (p.2) |
| 7 | Confirm the component `CognexVisionProInterface` is ticked, Next; install then completes (p.2) |

## Open points
- Date 2013/07/12; the installer version this applies to is not stated.
- No credentials in this document.

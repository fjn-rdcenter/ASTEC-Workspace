---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:USB-CAMERA-STARTUP-21S001]
authority: vendor
---
# 21S001-03 — USB Camera Start-up Guide (USB カメラ スタートアップガイド) (Sentech)

Vendor document. How TL4 uses it belongs to the code repository.
- Request:

## Scope
- Start-up guide for Sentech USB 2.0 / 3.0 cameras: PC requirements, installing StCamSWare and the USB driver, uninstall, trigger-function notes, power-saving CPU issue, FAQ.
- Examples use Windows XP 32-bit (p.8). Supported OS in the text is old (see table). Screenshots not reproduced.

## Section map
| Section | Pages |
|---|---|
| 1 Safety notes (antivirus, latest OS, latest software) | 3 |
| 2.1 Environment check (OS, CPU, USB ports, PCI-Express link) | 3-6 |
| 2.2 CD-ROM contents | 7 |
| 3 Install / uninstall (StCamSWare, USB driver) | 8-16 |
| 4 Trigger function notes | 17 |
| 5 Power-saving CPU notes | 18-21 |
| 6 FAQ (6.1-6.8) | 22-30 |
| 7 Revision history | 31 |

## Key settings and facts
| Item | Content |
|---|---|
| OS | Windows XP SP2+ (x86/x64), Vista, 7, Linux (p.3) |
| USB | USB 2.0 camera needs USB 2.0 port; USB 3.0 camera needs USB 3.0; check Device Manager for "Enhanced / EHCI" or "USB3.0 / xHCI" (p.3-4) |
| Host controllers | Vendor test table: Renesas D720200/1/2 and Intel 7 Series OK; Fresco OK with newer driver; VIA, TI problems on XP; ASMedia and Etron problems (p.5) |
| PCI-Express | USB 3.0 board needs Gen2.0 (5.0 Gb/s link, else 2.5 Gb/s slows transfer) (p.6) |
| Software | StCamSWare: `StCamSWare_x86.exe` / `_x64.exe`; USB 3.0 camera needs ver. 3.01 or later (p.8) |
| CD contents | StCamSWare, SDK (StandardSDK, TriggerSDK), DirectShow / LabVIEW / Linux drivers (USB 2.0), application notes (p.7) |
| Install order | Remove old StCamSWare/StCamDemo; do not connect camera until install finishes; then connect and run driver install (p.8, 13) |
| Setup type | "Full" includes DirectShow and Twain drivers; "Custom" lets you pick (p.10-11) |
| Trigger | Without trigger use StandardSDK / StCamSWare; with trigger use TriggerSDK or sample app; StCamSWare trigger screen is for simple checks, settings not saved, and is unlocked in the Help > details dialog by a password [MASKED] (p.17) |
| Power saving | Intel Core i3/i5/i7: no image or dropped frames; fixes: BIOS ACPI C State disabled / lowered (C3-C2-C1), Sentech tool StPowerCtrl (manual / auto), or lower camera clock / frame rate (p.18-21) |
| FAQ | HUB not recommended, cables up to 5 m, max ~2 VGA 60 fps cameras per PC, STC-TC202USB / TB202USB may need external 5 V, no official Windows Embedded support (p.26-30) |

## Open points
- Credential found: a feature-unlock password on p.17 (not copied, written as [MASKED]); location only. Treat as a vendor default, not for the KB.
- Page 32 holds vendor contact data; not copied (policy).
- Supported OS list is old (XP to Windows 7); current OS support not stated.

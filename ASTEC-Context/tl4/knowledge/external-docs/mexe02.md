---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:MEXE02]
authority: vendor
---
# MEXE02 — サポートソフト MEXE02 取扱説明書 (HM-60130 Ver.3 and HM-60378 Ver.4) (Oriental Motor)

Vendor document. How TL4 uses it belongs to the code repository.
## Scope
MEXE02 is the Windows setup software of Oriental Motor for editing operation data and parameters, writing / reading them to the product ("対象製品"), test operation, monitors and diagnosis. HM-60130 is the full manual of Ver.3 (screens and procedures per function). HM-60378 is a short manual for Ver.4.00+, whose screens and procedures differ from older versions (HM-60378 p.1); it explains the new window layout, opening data files, editing / test run and the waveform monitor, with an AZ EtherNet/IP driver as the example screen (HM-60378 p.2). Neither names the mini driver AZD-KR; the combinable-product list is on the vendor website (HM-60378 p.2).

## Section map
| Manual · chapter | Page | Content |
|---|---|---|
| HM-60130 §1–2 | 4–7 | Overview, PC requirements (Windows XP–10, .NET 4 Client Profile), communication cable CC05IF-USB (RS-485 9,600 bps) or plain USB cable, safety (USB / data-setter connector not isolated) |
| HM-60130 §3–4 | 8–11 | Start / exit, version check, download of the latest version; connecting, **COM port setting** (CC05IF-USB shows "Virtual COM Port", USB cable shows "Common Virtual COM Port"), product check |
| HM-60130 §5 | 12–19 | New data file, edit screen, save, initialise data, open existing file |
| HM-60130 §6 | 20–25 | Write to product (p.20), read from product (p.21), compare (p.21–23), **reset product to factory settings (NV memory)** (p.24), Configuration (p.25), go offline |
| HM-60130 §7 | 26–29 | Print |
| HM-60130 §8 | 30–36 | Setup: operation data (p.30), parameters (p.32), teaching / remote operation (p.33), remote operation (p.34), I/O test (p.36) |
| HM-60130 §9–10 | 37–45 | Monitors (status / I/O, remote register, **RS-485 status monitor** p.41, remote monitor), waveform monitor (p.44) |
| HM-60130 §11 | 46–48 | Diagnosis: **alarm monitor** (latest 10 history entries; for AZ also the operation and I/O state at the time, cause and remedy shown by click; p.46), warning monitor (p.47), RS-485 communication monitor (p.48) |
| HM-60130 §12 | 49–65 | Use cases: run the motor (positioning, return to home, ZHOME, JOG, teaching; p.49), **software-limit teaching** (p.54), waveform use, wiring check by I/O test (p.61), write-warning by user names (p.63), **firmware update** (p.64–65; cannot be reverted, parameters kept) |
| HM-60130 §13 | 66–71 | Troubleshooting, error messages, communication-timeout option (p.68) |
| HM-60378 §1–3 | 2–7 | Intro, safety, Ver.4 window layout (docking / floating) |
| HM-60378 §4–6 | 8–15 | Open data file / read from connected product, screen use, edit and **write to product** (edit alone does not change the product; do not cut power during write; p.12), test run |
| HM-60378 §7 | 16–19 | Waveform monitor (CH1–CH4 product state, CH5–CH12 I/O signals) |

## Differences vs the KB pages / other edition
- Ver.3 (HM-60130, 2020年3月) vs Ver.4.00+ (HM-60378, 2019年10月 print): Ver.4 uses a different window layout and procedures; the Ver.3 chapter numbers above do not map to Ver.4. Note the print date of the Ver.4 manual is earlier than that of the Ver.3 manual.
- `HM-60423J.md` p.5 only states that operation data and parameters can also be set by MEXE02; the topic xyz-stage-motor mentions MEXE02 for the home preset. This page adds the function list and manual references.

## Open points
- Which MEXE02 version the field engineers use, and whether they back up driver data before servicing: not documented.
- HM-60130 pages 12–19 and 33–45 (edit-screen detail, remote operation, monitors) were skimmed by chapter title only; AZ-specific parameter screens are not digested here (parameter meaning is in HM-60262E).
- The 72-page Ver.3 text describes products generally (examples use NETC01-CC and AZ pulse-train / positioning types); whether every function applies to the mini driver is not stated.

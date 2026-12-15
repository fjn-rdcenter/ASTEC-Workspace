---
type: reference
owner: quan-nm2
updated: 2026-12-15
sources: [doc:TRANSPORT#B2-B96, doc:TRANSPORT_更新#ガスボンベについて]
authority: customer-old-design
---
# TRANSPORT — CHRONOS輸送関連 (CHRONOS shipping / unpacking / connection notes, 2 workbooks)

Old design (Pulstec / ASTEC customer document), information only: the delivered TL4 software wins. Differences with the software are listed in [design-vs-software](../design-vs-software.md).

Two workbooks in Japanese: `CHRONOS輸送関連.xlsx` (created 2026-08-17, modified 2026-08-18) and `CHRONOS輸送関連_更新.xlsx` (modified 2026-08-18). Message-style notes from the CHRONOS maker side to FUJINET, written for the shipment of a CHRONOS unit to FUJINET. No 管理番号, no edition. Text only in column B. References: `(TRANSPORT - B17)` for sheet `CHRONOS輸送関連`, `(TRANSPORT_更新 - ガスボンベについて!B57)` for the added sheet. A person's first name (addressee of item ①) and a backlog URL are masked.

## What changed in `_更新`
- Sheet `CHRONOS輸送関連` (B2:B96, 6 images): **identical** in both files (all text cells and all 6 image hashes equal).
- `_更新` adds a second sheet **`ガスボンベについて`** (gas cylinder notes, B2:B73, 8 images) — the only change; the file is larger because of those images.

## Section map — sheet `CHRONOS輸送関連`
| Cells | Topic | Key content |
|---|---|---|
| B2–B27 | 【同梱物】 packed items | ① Orbital2 STERNA wheel mouse (to `[MASKED]`, for checking operation delay of All Wells / Well screens' Next action; ticket `ASTECFUJINET-199` "【Intelligence】マウスホイール操作時のパフォーマンス改善"); ② dishes EmbryoPod ×10 + EmbryoGrid ×10; ③ dish holders EmbryoPod ×10 + EmbryoGrid ×10; ④ gas tube 3 m ×4 (N2 ×2, CO2 ×2; route 1 and route 2 → 4 tubes connected); ⑤ analog cables (voltage and current, manual p.120); ⑥ contact-output / power-monitor cable (manual p.117); ⑦ SE power plug (adapter to be prepared if it does not fit) |
| B29–B49 | 【開梱】 unpacking | carry by the two side handles, **two people, body > 50 kg**; handles were removed for shipping and packed in another box; attach handles first (3 photos) |
| B60–B96 | 【接続】 connection | manual p.26 onward; ① LAN (manual p.24), ② USB: connect USB hub, keyboard, mouse; ③ main power; ④ power plug; ⑤ gas inlets (photos) |

## Key facts
- **Gas guard test** (B17): throttle the gas of the active route with a manual valve to lower pressure and confirm the route switches. Cylinders are arranged by FUJINET; one N2 and one CO2 cylinder are enough (branch to CHRONOS) (B19–B20). Extra processing needed on tubes is "to be forgiven" (B18).
- **Power-off order** (B90–B92): **quit the TL-4 app → shut down the PC → switch the main power off**. Reason: the PC is an IoT PC and survives a main-power cut, but the current TL-4 app may save its settings with unintended values when the power is cut while it runs. Related: the UWF write filter and overlay settings of the PC unit ([pcu-adj.md](pcu-adj.md)).
- The analog output and contact cables are board outputs; FUJINET check is "not a must" (B23, B25).
- Ticket `ASTECFUJINET-199` (item ①, mouse-wheel performance) concerns Astec Image Intelligence (All Wells / Well screens of the Viewer), not TL-4.

## Section map — sheet `ガスボンベについて` (only in `_更新`)
| Cells | Topic | Key content |
|---|---|---|
| B3–B28 | サイズ感 | photos; Astec uses the **6000 L** size (B28) |
| B30–B42 | CO2 | liquefied CO2 gas, **30 kg** cylinder (10 kg also heard of), **non-siphon** type; pressure stable until the liquid is gone, then gas ends suddenly; weigh the cylinder to estimate replacement time (B31–B42) |
| B44–B54 | N2 | purity ≥ 99.99 %, high pressure 14.7 MPa (about 150 atm); no weight change, so watch the pressure fall (B45–B46) |
| B56–B61 | レギュレーター | secondary pressure must be settable to **0.05 MPa**; supply at 0.05 MPa; drawer works with N2 ≥ 0.03 MPa, below that it fails; the **gas guard initial value 0.035 MPa** exists for this reason (B57–B60) |
| B71–B73 | その他 | cylinders carried on a cylinder trolley and fed to the CHRONOS verification unit from it; fix the cylinder so it cannot fall (images at rows 62, 74, 88) |

## Compared with the manual and the software

- The manual page references in the notes match [manual-chronos.md](manual-chronos.md): p.24 LAN (2.1), p.26 appearance and connections (4.1), p.117 contact output (9.1), p.120 analog output (9.1.1).
- Gas pressure: manual 6.1.1 and 11.1 give a supply pressure of 0.05 MPa. The notes agree.
- Gas purity differs: notes N2 ≥ 99.99 %, manual 11.1 N2 ≥ 99.997 % and O2 ≤ 20 ppm. Both are old design. The manual is later and more specific ([design-vs-software.md](../design-vs-software.md) C-80).
- Gas guard: the delivered TL-4 software has the gas guard on by default, and the cylinder changeover threshold defaults to 0.035 MPa (range 0.010–0.050 MPa). This matches the gas guard initial value in B60. Inference: the order of the three software values is default / minimum / maximum.

## Open points
- Photos / screenshots (6 in sheet 1, 8 in the gas sheet) not described.
- The notes do not say the date of shipment or the recipient company beyond "Fujinet".

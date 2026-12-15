---
type: reference
owner: quan-nm2
updated: 2026-12-15
sources: [doc:PC-SPEC]
authority: not stated
---
# PC-SPEC — アステック様代替 Z1 Tower G9 ‗ 4060 構成 (replacement PC configuration)

Author not stated. Information only: the delivered TL4 software wins.
## Scope
- HP Z1 Tower G9 workstation configurations proposed as the replacement ("代替") PC for ASTEC (TL4 / CCM Chronos). Two configurations side by side, no header row, **no prices**, no quantities.
- Left block: columns A (option/part no.) + B (description). Right block: column D (product no., D1 only) + E (description). Column C is a spacer.
- Yellow fill in the right block: E4, E8, E11, E16, E17 (PC-SPEC - Sheet1!E4…E17).

## Configurations
| Item | Left: `7F0E1AV-ABTB` (A1) | Right: `B7NK6PT#ABJ` (D1) |
|---|---|---|
| Model (row 1) | HP Z1 Tower G9 Workstation おすすめ構成モデル 1 | HP Z1 G9 TWR i514500 32GB/1TB |
| Chassis | ミニタワー型筐体 (Z1 Tower G9) 1 (`7F0E1AV`, B2) | ミニタワー型筐体 (Z1 Tower G9) 1 (E2) |
| OS | Windows 11 Pro (`4H0C1AV`, B3); 日本語版オペレーティングシステム (`4YQ39AV#ABJ`, B6) | **FreeDOS (HP Linuxインストーラキットは付属しません)** (E4 🟨); 日本語版オペレーティングシステム (E6) |
| Language / power cord | 日本語版 (`4G9H6AV#ABJ`, B5); 日本向け電源コード (`4H0F5AV#ABJ`, B7) | 日本語版 (E5); 日本向け電源コード (E7) |
| CPU | インテル(R) Core(TM) i7-14700 プロセッサー (2.1GHz / 20Core / 33MB / 5600MHz) (`9D2G5AV`, B8); i7 vPro Enterpriseラベル (`7E3S3AV`, B9) | **インテル(R) Core(TM) i5-14500 プロセッサー (2.6GHz / 14Core / 24MB / 4800MHz)** (E8 🟨); i5ラベル (E9) |
| Memory | 32GB DDR5 SDRAM(4800MHz / Non-ECC / Unbuffered / 16GBx2) (`4H0D4AV`, B10) | same (E10) |
| Storage | 512GB SSD (M.2 NVMe PCIe TLC) (`4G9F7AV`, B11) | **1TB SSD (M.2 NVMe PCIe TLC)** (E11 🟨) |
| GPU | NVIDIA GeForce RTX 4060 8GB (`9D2G8AV`, B12) | NVIDIA GeForce RTX 4060 8GB (E12) |
| Flex I/O / card reader | フレックスI/Oポートなし (`4H097AV`, B13); メディアカードリーダーライターなし (`5D6X1AV`, B14) | same (E13, E14) |
| Optical drive | DVDライター（スリムライン） (`4H0A2AV`, B15) + SLIM ODD BAY SATA ケーブルキット (`4H0E3AV`, B16) | オプティカルドライブ（なし） (E15, not highlighted) |
| Keyboard / mouse | USB 320 キーボード (日本語版109Aキーボード) (`4G9H4AV#ABJ`, B17); USB 128 レーザーマウス (`4H092AV`, B18) | **キーボード（なし）** (E16 🟨); **マウス（なし）** (E17 🟨) |
| Office | Microsoft(R) Officeイメージなし (`2A0A4AV`, B19) | — (not listed) |
| Security | スマートカバーロック (`4H0E4AV`, B20) | — (not listed) |
| Warranty | 3年オンサイト 休日修理付 翌日対応 (`U48R6E`, B21); 標準保証(3年翌日オンサイト) (`4H0F3AV#AB4`, B23) | 3年オンサイト 休日修理付 翌日対応 (E18); 標準保証(3年翌日オンサイト) (E19) |
| Other | TCO認証ラベル (`4H068AV`, B4); Not Included HP QX118 (`4H099AV`, B22); 梱包材 (`4H086AV`, B24); Made in Tokyo (`2A0X7AV`, B25) | 梱包材 (E20) |

## Key facts
- Both configurations: Z1 Tower G9 mini-tower, 32GB DDR5-4800 (16GBx2), NVIDIA GeForce RTX 4060 8GB, Japanese OS/keyboard locale, 3-year next-day on-site warranty with holiday repair (PC-SPEC - Sheet1!B10, B12, B21, E10, E12, E18).
- Differences (right vs left): i5-14500 instead of i7-14700, 1TB instead of 512GB SSD, FreeDOS instead of Windows 11 Pro, no optical drive, no keyboard/mouse (E4, E8, E11, E15–E17).
- Inference: the yellow cells mark how the right-hand fixed model differs from the left-hand recommended configuration (E15 also differs but is not highlighted).

## Open points
- ⚠️ The sheet does not say **which** configuration is the chosen replacement PC, nor which PC it replaces.
- ⚠️ Right configuration ships with FreeDOS — a Windows license/install would be needed for TL-4 (Windows app) (Suy luận; not stated in the sheet).
- ⚠️ Date: folder 2026-10-01 vs workbook metadata 2025-11-27 — the content may predate the folder.
- No prices / quantities / delivery info in the source.

## Conflicts listed in design-vs-software

Differences recorded in [design-vs-software.md](../design-vs-software.md) that involve this document and are not discussed above:

- C-91: Replacement PC

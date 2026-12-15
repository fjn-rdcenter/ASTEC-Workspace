---
type: reference
owner: quan-nm2
updated: 2026-12-15
sources: [doc:GCRS]
authority: customer-old-design
---
# GCRS — 画面要求仕様書 / Graphic Control Requirements Specifications

Old design (Pulstec / ASTEC customer document), information only: the delivered TL4 software wins. Differences with the software are listed in [design-vs-software](../design-vs-software.md).
- Cover: 開発ID / Development ID 2102 · 製品類別 Assisted reproduction heater / Incubator · 品名 Time-lapse Incubator · 対象型式 TL4-100 / TL4-120MD / TL4-230MD (GCRS - cover)

## Scope
Requirements for every TL-4 application screen: display hardware (2 × 10.1" touch monitors), common display, user / maintenance / factory / test modes, image check, dish-in, AutoSearch, manual correction / manual search, setting screens and dialogs. No device-control or image-processing algorithm content.

## Section map
| § | Title | Page | Key content (1 line) |
|---|---|---|---|
| 1 | 概要 (overview) | 4 | defines TL-4 series screen specs |
| 2 | 制御仕様 (display spec) | 4 | 10.1", 1280×800, 16.7M色 |
| 3 / 3.1–3.3 | ユーザーインターフェース / 共通表示 / 起動時画面 / 起動時注意画面 | 4–8 | SDI, 2-screen 2560×800 app, initial language English, Arial |
| 3.4 | 通常モード (normal mode) | 9–15 | drawer status, NAS capacity |
| 3.5–3.16 | ユーザー設定モード (user settings) | 16–40 | 3.7 タイムラプス設定, 3.8 ドロワーカラー設定, 3.16 ソフトウェアバージョン表示 |
| 3.17–3.18 | イメージチェックモード（一覧表示 / ウェル拡大表示）(image check) | 41–46 | 3.18.3 深度合成表示切替; AutoFocus / manual focus buttons |
| 3.19 | ディッシュインモード（新規撮影）(dish-in) | 47 | input on left screen; 胚検出有効/無効 variants |
| 3.20 | オートサーチ (AutoSearch) | 51 | sequential well images, start TL before completion |
| 3.21 / 3.22 | オートサーチ手動補正（位置補正 / カメラ補正）(manual correction) | 54 / 57 | XYZ jog + AutoFocus; Gain / Exposure |
| 3.23–3.25 | マニュアルサーチ（ウェル選択 / 位置補正① / ②）(manual search) | 59–63 | shown when Auto search OFF or AutoSearch failed |
| 3.26–3.43 | メンテナンス設定モード (maintenance) | 65–110 | 3.30 TL, 3.31 stacking, 3.32–3.35 サーチ基準位置設定1–4, 3.36 座標, 3.37 motor speed, 3.39 other / maint. adj., 3.41 ガス供給設定, 3.42 テストモード |
| 3.44–3.59 | 工場設定モード (factory) | 111–146 | 3.48–3.51 search ref. 1–4, 3.52 座標, 3.53 motor speed, 3.56 その他設定 |
| 3.60–3.74 | ダイアログ (dialogs) | 147–167 | 3.64 dish-in confirm, 3.65 pause-release notice, 3.73 パスコード, 3.74 alarm |

Numbering offset vs DS651: GCRS 3.20 = DS651 4.19 (offset +1 from dish-in on, because GCRS adds 3.8 and 3.16); GCRS 3.30–3.37 = DS651 4.29–4.36; GCRS 3.48–3.53 = DS651 4.44–4.49.

## Key facts
- Display: 10.1インチ (display area 216.96mm × 135.60mm), 1280 × 800, 16.7M色 (24bit color) (GCRS - 2).
- App is SDI without title bar; 2-screen spec with 2 touch monitors; software is one 2560×800 application projected to two 1280×800 monitors; full-screen, not movable (GCRS - 3).
- Initial language English, font Arial Regular; mouse always accepted; keyboard limited to listed keys (GCRS - 3.1).
- Maintenance mode: MENU 10 s long press; factory mode: モード表示 10 s long press; both via パスコードダイアログ (GCRS - 3.4, 3.73).
- Image check (enlarged well): zoom ×0.3～×2.0; first image = 深度合成 image; playback target 30fps, required 20fps; 深度合成表示切替 button hidden by default, shown via factory setting (GCRS - 3.18, 3.56).
- Image check adds オートフォーカス (AutoFocus) — 「AutoFocusを実行し、ジャストフォーカス位置をZ軸位置に反映する」, slice count / interval from INI, may need repeating — and マニュアルフォーカス → マニュアルサーチ（位置補正） for the shown well (GCRS - 3.18).
- Dish-in: input on the left screen; screen varies with 胚検出 有効/無効; character limits 患者名 32, 患者ID 20, メモ 22; 高画質撮影 auto-unchecked when total target wells of all drawers > 150 (GCRS - 3.19).
- AutoSearch: shows completed well images in turn; ウェル位置補正（個別） ON → image centre = well centre; auto focus on embryo; time-lapse may start before AutoSearch completes (GCRS - 3.20).
- Manual correction (position) adds AutoFocus button; after correction, re-AutoSearch of all wells uses 1 image (no slices) (GCRS - 3.21).
- Manual correction (camera): Gain and Exposure ±1 (hold: every 0.1 s), apply-all to wells of the same drawer, 撮影除外; no Sharpness (GCRS - 3.22).
- Manual search is shown when Auto search is OFF at dish-in or AutoSearch failed (GCRS - 3.23); 3.24 / 3.25 add AutoFocus.
- サーチ基準位置設定 has 4 screens (no 5); setting 1 shows A-1 image after drawer selection, and 「ALL」 selects all drawers (no image shown) (GCRS - 3.32–3.35, 3.48–3.51).
- 座標位置設定 still has Mark-E X/Y/Z fields (0～999999) (GCRS - 3.36, 3.52).
- Maintenance adjustment adds a 撮影 button and multi / ALL drawer selection for drawer open/close (GCRS - 3.39.2).
- Pause-release notice dialog shows 「基準ウェル画像」 (GCRS - 3.65).

## Parameters
| Name | Value | Unit | Ref |
|---|---|---|---|
| Screen size / resolution / colours | 10.1" (216.96 × 135.60 mm) / 1280×800 / 16.7M (24bit) | — | GCRS - 2 |
| App canvas | 2560×800 over 2 monitors | px | GCRS - 3 |
| 患者名 / 患者ID / メモ max length | 32 / 20 / 22 | chars | GCRS - 3.19 |
| 高画質撮影 auto-off threshold | > 150 wells (all drawers) | wells | GCRS - 3.19 |
| Image zoom | ×0.3～×2.0 | — | GCRS - 3.18 |
| Playback | target 30, required 20 | fps | GCRS - 3.18 |
| 初速 / トップスピード / 加速時間 / 減速時間 | 「X軸：0～40000、Y軸：10000、Z軸：2500」; initial display 「Drive」 | not stated | GCRS - 3.37, 3.53 |
| 座標位置 X/Y/Z (incl. Mark-E) | 0～999999 | not stated | GCRS - 3.36 |
| Image compression rate | 75 | — | GCRS - 3.39.1 |
| Grease replacement time | 365 | day | GCRS - 3.39.1 |
| Image save folder | `\\192.168.40.10\CCM-CHRONOS\` | — | GCRS - 3.39.1 |
| 連続運転テスト | init 168; 1～720 | h | GCRS - 3.42.2 |
| ドロワー開閉テスト | init 2000; 1～5000 | cycle | GCRS - 3.42.3 |
| Camera / Monitor / Motor driver type | A | — | GCRS - 3.56 |
| Alarm volume | 100 (0～100) | — | GCRS - 3.56 |
| Shooting delay (Move) / (LED) | 100 (0～999999) / 100 | not stated | GCRS - 3.56 |
| Focus Stacking Button Visibility (Image Check Mode) | OFF (hidden) | — | GCRS - 3.56, 3.18 |

## Open points
- ⚠️ Rev.02 has no date; docx file metadata (modified 2026-04-08) is not a document date.
- ⚠️ Mark-E fields remain in 3.36 / 3.52 although search no longer uses Mark E (DS652 - 5.1).
- ⚠️ Speed-range text has no lower bound for Y/Z and is reused for accel/decel times (unit unclear), same as DS651 4.36.
- 3.73 補足 contains the maintenance/factory passcodes → `[MASKED]` (AI-Policy P4); not copied.
- 263 embedded screen images not inspected (UI mock-ups); text contains field definitions only, no patient records.

## Conflicts listed in design-vs-software

Differences recorded in [design-vs-software.md](../design-vs-software.md) that involve this document and are not discussed above:

- C-16: Mark E text left in documents
- C-40: Motor speed-range text
- C-81: Screen baseline GCRS vs DS651

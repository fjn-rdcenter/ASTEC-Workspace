---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:PARAM-DB]
authority: customer-current
---
# PARAM-DB — 別紙03 CCM-CHRONOS定義及びデータベース一覧 (parameter table)

Current ASTEC document or answer. Where it differs from the delivered software, the difference is listed in [design-vs-software](../design-vs-software.md).
- Origin: ASTEC folder `20260826_TL4_パラメータ表` (notes.md 2026-11-03)

## Scope
- Screen-by-screen list of every setting item (parameter) of the TL-4 / CCM-CHRONOS app with 初期値 / 上限値 / 下限値 / ステップ / 単位, for 4 screen modes, plus ASTEC review comments (column K).
- ⚠️ "別紙03" — the parent document is **not named** in the workbook. ⚠️ Despite "データベース一覧" in the title, **no database / table list exists** in either sheet (only parameters).

## Structure of sheet `パラメータ`
- Columns: C 大項目 · D 小項目 · E 初期値 · F 上限値 · G 下限値 · H ステップ · I 単位 · K comments (PARAM-DB - パラメータ!C3:Khối 3). Footnotes `※n` in a text cell under each block (C71, C169, C547, C1034).
- Colour legend (Khối 3, K4): **red cell** = current-machine default/limit that ASTEC wants FJS to re-evaluate (e.g. unnecessarily high limits); **yellow cell** = default already changed by ASTEC internal review. Grey = `(廃止)` items.
- Red: 392 filled cells, mainly 上限値 999999 of all X/Y/Z coordinates, 100000 limits of timelapse slices/thickness, flow offsets ±999, manual-test stage position, Zバッチ設定, chamber/stage temp alarm thresholds (E893, E895, E898, E900) + red-font gas/temperature alarm defaults (E888–E914).
- Yellow: 86 cells, e.g. camera exposure range F69/G69, span/gain upper limit 2 (F226…F739), focus-stacking ranges (F270:G281), motor accel/decel upper 5000 (F835…F881), pressure-alarm delay unit `sec` (E923…I932), sensor-error threshold rows (D936…D952).

## Parameter groups (rows with a 小項目; 991 rows total)
| Mode (header cell) | Rows | Groups (row count) |
|---|---|---|
| 通常モード (C2) | 4–70 · 67 | 枠外 5 · ドロワー部 10 · ディッシュインモード 40 · オートサーチ手動補正 12 |
| ユーザー設定モード (C81) | 83–168 · 86 | インキュベーター設定 3 · タイムラプス設定 3 · ドロワーカラー 1 · 言語 1 · 時刻 5 · ID 2 · サーチ基準位置 43 (new) · 清掃モード 10 (new) · ガスボンベ設定 4 (new) · ログ表示 ×3 · ログ設定 1 · ソフトウェアバージョン表示 9 · アプリケーション終了 1 |
| メンテナンス設定モード (C181) | 183–546 · 364 | 温度 39 · ガス濃度 15 · 流量 8 · タイムラプス 25 · 深度合成 14 · サーチ基準位置 42 · 座標位置 43 · モータースピード (廃止) 50 · アウトプット 12 · その他 11 · 初期化 7 · マニュアルテスト 44 · ドロワー開閉/撮影/通信テスト 11/6/9 · バージョン表示 (廃止) 8 · ソフトウェアアップデート 9 · 終了 1 · ガス供給 10 |
| 工場設定モード (C558) | 560–1033 · 474 | 温度 126 (D1–D10, CH1–CH3, SB × target/offset/PID/ARW) · ガス濃度 44 · 流量 10 · サーチ基準位置 42 · 座標位置 43 · モータースピード 62 · アラーム 83 · アウトプット 12 · その他 7 · 初期化 14 · 出荷前初期化 1 · バージョン/アップデート/終了 (廃止) 18 · ガス供給 12 |
- Coordinates are per drawer D1–D10 × X/Y/Z for `Grid：A～E-1～5` (25-well) / `Pod：1～15` (15-well) (PARAM-DB - パラメータ!D19:D48, D294:D365, D750:D821).

## Key parameters (selection)
| Name | Default | Range (下限–上限) / step | Unit | Ref |
|---|---|---|---|---|
| 温度設定 (user) | 37 | 35–39 / 0.1 | ℃ | パラメータ!E83:I83 |
| CO2設定 / O2設定 | 6 / 5 | 3–10 / 0.1 | % | !E84:I85 |
| 撮影インターバル | 15 | 15/20/30/40/45/60 (※2) | min | !E86:I86, C169 |
| 撮影期間 | 7 | 0–14 / 1 | Day | !E87:I87 |
| 画像保存フォルダ | NAS share `\\[MASKED]\Public\CCM-CHRONOS\` | — | — | !C169 ※3, C547 ※5 (`Pubric` typo in ※5) |
| カメラ設定 ゲイン / 露出 (from `TL-4.ini`, ※7) | 0 / 4500 | 0–255 / 1 ; 500–10000 / 10 | — / µs | !E68:I69, C71 |
| ドロワーカラー / 言語 | Pink / English | Pink/Blue/Green/Yellow/Gray/Dark ; ※5 検討中 | — | !E89:F90, C169 |
| インキュベーター名 / ID | Incubator / 001 | keyboard | — | !E96:E97 |
| ログインターバル | 1 | 1–60 / 1 | min | !E158:I158 |
| タイムラプス 1 cell 時間 / スライス枚数 / 厚さ | 999 / 11 / 10 | 0–999 ; 0–100000 ; 0–100000 | hour / — / µm | !E245:I247 |
| 深度合成 1 cell スライス枚数 / 厚さ | 3 / 2 | 2–5 ; 1–10 | — / µm | !E270:I271 |
| オートスタート時間 | 60 | 10–180 / 1 | sec | !E433:I433 |
| ディッシュタイプ | A | A = Embryo Grid, B = Embryo Pod | — | !E434, C547 ※4 |
| 画像圧縮率 | 75 | 1–100 / 1 | % | !E437:I437 |
| Drawer/Chamber PID (P, I, D, ARW, 制御周期) | 30, 0.1, 0.1, 1, 1 (Chamber2: P 20, I 0.3) | P 0–99.9, I 0–9.99, D 0–0.99, ARW 0–25 ℃, 周期 0.5–20 sec | — | !E577:I581, E666:E667 |
| Stage 目標温度 / ARW | 30 / 2 | 35–39 (⚠️ default outside range) | ℃ | !E678:I678, E685 |
| CO2 制御周期 / 比例制御閾値 / 上限 / 下限 | 16 / -0.6 / 3 / 3 | 0.5–20 ; -10–0 ; 0–100 ; 0–100 | sec / % | !E697:I700 |
| O2 制御周期 / 閾値 / 上限 / 下限 | 10 / 0.2 / 30 / 10 | 0.5–20 ; 0–10 ; 0–100 ; 0–100 | sec / % | !E714:I717 |
| キャリブレーション時間 / 校正後待機時間 | 60 / 180 | 0–600 | sec | !E726:I727 |
| CO2 / O2 キャリブレーション 設定値 | 0 / 20.8 | 0–20 ; 0–40 | % | !E728:I729 |
| Motor Drive トップスピード x/y/z | 40000 / 10000 / 2500 | 0–same | um/s | !E832:I834 |
| Motor Drive 加速時間 x/y/z | 250 / 100 / 5 | 0–5000 ; 0–5000 ; 0–2500 | ms | !E835:I837 |
| 加減速モード | 台形 | 台形/矩形 | — | !E841:H843 |
| オーバーフロー / アンダーフロー 閾値 | 760 / 60 | 0–1000 | ml/min | !E916, E919 |
| CO2/N2 オーバー/アンダープレッシャー 閾値 | 0.07 / 0.02 | -0.1–0.1 | MPa | !E922:I931 |
| ドロワー閉め忘れ ディレイ時間 | 15 | 0–30 | min | !E969:I969 |
| 使用ボンベ切り替え 設定値 / ディレイ | 0.035 / 2 | 0.01–0.05 ; 0.01–60 | MPa / sec | !E1025:I1026 |

## ASTEC requests in column K (requirements)
- Per-drawer X upper/lower limits instead of 999999, with margin, so that a wrong-drawer capture cannot happen (a real defect case is cited); Y/Z limits common to all drawers (K19–K23, K108–K109).
- User menu: 3 new items → 3-column layout (K81); item name 「インキュベーター設定」→「温度設定」 (K83).
- New user サーチ基準位置 (fine adjustment only, loads maintenance coordinates by default; no numeric coordinate screen for users) (K98–K101). New 清掃モード — spec details to follow (K141–K142). New ガスボンベ設定 (manual cylinder switching; fewer items than maintenance/factory) (K151–K152).
- User-mode アプリケーション終了 also shuts down the PC; maintenance/factory only close the app (K168–K169, K536).
- `ManualChangeover` → ガスガード機能 ON/OFF (switch cylinder above threshold; OFF exists for sites with their own system) (K537–K539, K1022–K1024); changeover delay settable on screen (K1026).
- Software version display abolished in maintenance/factory (software update screen suffices) (K519, K1004, K1012); factory アプリケーション終了 abolished (K1021).

## EC10(参考)
- Reference-only list with 3 blocks: ①ユーザーモード設定項目一覧 (4 items, B2), ②サービスモード設定項目一覧 (44 items, B9), ③工場調整モード設定項目一覧 (222 items, B56); columns 設定項目 / 初期値 / 上限値 / 下限値 / ステップ / 単位.
- Items: chamber 1–10 and cover (カバー) 1–10 temperature correction/PID, CO2 (two sensors: 調整1/2) and O2 valve control, leak detection, flow per chamber, analog outputs, serial number (上三桁 250 / 下三桁 001, B273).
- Inference: parameter list of another ASTEC incubator model "EC10", given for comparison; the sheet does not say what EC10 is. ⚠️ Values differ from TL4 (e.g. 温度設定 range 36–38, B4:G4).

## Open points
- ⚠️ Parent document of 別紙03 and the promised database list — ask ASTEC.
- ⚠️ フローセンサー異常 ON/OFF: 上限値 `OFF` (!F946) — likely typo for ON.
- ⚠️ Sensor-error thresholds (上限/下限) blank, highlighted yellow (!D936:D952) — values to be decided.
- ⚠️ Red cells: FJS is asked to propose new limits (Khối 3) — pending.
- Language list `※5 検討中` (C169).

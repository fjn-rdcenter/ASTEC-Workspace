---
type: reference
owner: quan-nm2
updated: 2026-12-15
sources: [doc:SETUP-LEGACY]
authority: customer-old-design
---
# SETUP-LEGACY — Old Pulstec setup / initial-setting procedures (INIT-MAIN, INIT-STAGE, SETUP-OLD)

Old design (Pulstec / ASTEC customer document), information only: the delivered TL4 software wins. Differences with the software are listed in [design-vs-software](../design-vs-software.md).
- Sources: 3 files from `…\DOCs\過去の参考資料\` (notes.md 2026-11-03) — see each section
- Passwords in these files are never copied: `[MASKED]` (see Policy). Most steps have screenshots; facts below come from cell text unless marked "screenshot".

## Scope
Pulstec-era procedures (2023–2024) to prepare a TL-4 unit: motor-driver switches, camera network (GigE) and NIC tuning, INI default values (INIT-MAIN); stage motor parameters with MEXE02 and teaching, then search base position setting in the TL-4 app (INIT-STAGE); installing drivers and the debug app on the board PC (SETUP-OLD).

---
## 1. INIT-MAIN — `TL-4本体 初期設定手順書.xlsx`

| Sheet | Steps | Content |
|---|---|---|
| ①モータードライバ接続 | 手順1-4 | Access drivers from unit rear; set 号機設定スイッチ, 終端抵抗設定スイッチ; check 機能設定スイッチ (not changed from shipping) (A1-B63) |
| ②カメラ接続 | 手順1-16 | Board-PC LAN, PC IPv4, camera IP via StViewer, NIC via StNICConfig (A1-G363) |
| ③iniファイルの設定 | 手順1-4 | `TL-4.ini`, `DeviceControl.ini`, `ImageProcessing.ini` in `C:\ProgramData\Astec\TL-4` (B2-B7) |

- ① Switch values are shown only in screenshots (img B9, B36, B64; photo of 3 drivers labelled `AZD-KR2D`, setting marks not readable in the extracted image). Driver = AZD-KR2D (`HM-60262E.md`, `VN-MotorXYZ.md`).
- ② Camera network (INIT-MAIN - ②カメラ接続):
  - 手順1: LAN cable on the board PC LAN connector (左) (B5). 手順2-4: Windows `ネットワークとインターネット` → `アダプターのオプションを変更する` → adapter `Intel(R) Ethernet Connection (11) I219-LM` → `インターネット プロトコル バージョン4（TCP/IPv4）` (B26-B66).
  - 手順5, 15: admin password if asked = `[MASKED]` (B91, B338).
  - 手順6: PC IP `192.168.1.3`, mask `255.255.255.0` (B111-B112). 手順7: camera power on by a tool — `※製作予定` (tool not yet made) (B135-C136).
  - 手順8-12: `Sentech SDK vX.X` → `StViewer_x64` → select camera, OK (if disabled: `Set IP Address...` for a temporary IP) → `Visibility` = `Guru` → `Remote Device` → `Transport Layer Control` → `GigE Version` (B141-B215); set `Gev Current IP Configuration DHCP` False, `… Persistent IP` True, `Gev Persistent IP Address` `192.168.1.1`, `Gev Persistent IP Subnet Mask` `255.255.255.0` (C262-G265).
  - 手順13-16: `StNICConfig_x64` → `NIC Configuration` → NIC `Intel(R) Ethernet Connection (11) I219-LM`, `StGigE Driver` チェックあり, `Jumbo Packet` 9014, `Receive Buffers` 2048, `Transmit Buffers` 2048 (B304-G363).
- ③ INI keys (INIT-MAIN - ③iniファイルの設定); "上記以外の項目は変更しないでください" (B37, B58, B119):

| File [section] | Key = default (doc) | Ref |
|---|---|---|
| `TL-4.ini` [CAMERA] | Gain 0 · Exposure 5000us · Sharpness 未使用 · MarkE-Gain 0 · MarkE-Exposure 5000us · MarkE-Sharpness 未使用 | G29-H34 |
| `DeviceControl.ini` [Camera] | DeviceID, DevInsPath, EthernetAdapterName = 未使用 | G44-H46 |
| `DeviceControl.ini` [Motor] | SlaveAddress-X/Y/Z = 1/2/3 · COM-Number (check in Device Manager) · COM-DevInsPath 未使用 | G51-H55 |
| `ImageProcessing.ini` [BrightnessJudgment] | JudgmentThreshold 未定 (0～255) | G65-H65 |
| [WellDetection] | FilterKernel 0 · OpenProcCount 3 · CloseProcCount 0 · FittingType 0 (0 楕円/1 輪郭/2 外接矩形) · JudgmentAreaHi 1800000 · Lo 1500000 · JudgmentPerimeterHi 6000 · Lo 4000 · MaskTarget 0 | G70-H78 |
| [EmbryoDetection] | FilterKernel 40 · OpenProcCount 3 · CloseProcCount 0 · FittingType 0 · AreaHi 1200000 · Lo 10000 · PerimeterHi 4000 · Lo 500 | G83-H90 |
| [FocusComposite] | CenterOffset 0 · CenterTarget 0 · CenterInterporate 0 · CompositeAlgorithm 0 (局所差分平均) · WindowSize 0 (0 8近傍/1 4近傍) | G95-H99 |
| [JustFocus] | BrightnessDifference 5 · FittingDataSize 3 (中心±n) | G104-H105 |
| [MarkEDetection] | FilterKernel 0 · CloseProcCount 20 · FittingType 1 · AreaHi 800000 · Lo 400000 · PerimeterHi 12000 · Lo 6000 | G110-H116 |
ImageProcessing sections: "基本的に変更する必要はありません" (B63 etc.).

---
## 2. INIT-STAGE — `TL-4ステージ 初期設定手順書.xlsx`

| Sheet | Steps | Content |
|---|---|---|
| ①初期設定 | 手順1-14 | MEXE02 parameter write + teaching per axis (A1-B318) |
| ②サーチ基準位置設定 | 手順1-16 | TL-4 app maintenance screen: 座標位置設定, サーチ基準位置設定 (A1-B424) |

- ①: PC with Oriental Motor `MEXE02`, USB to driver; set axes one by one in order **Z→Y→X** (collision prevention) (INIT-STAGE - ①初期設定 B2-B7). Load `Z_20230713.mxex` / `Y_20230713.mxex` / `X_20230713.mxex` from `\\File-srv01\root\nano-srv\共通データ\指示書作業\54期\N540037_TL-4 設計開発（DR1）\15．外部文書\20230713_モーターパラメーター` (C70-G72); select driver, write, open ティーチング・リモート運転 (B88-B166).
- 手順10 `原点復帰運転`: push against substitute mechanical stoppers — Z: 装置の底板, Y: 奥側のねじ, X: 押し当て用ブロック (PLS社内にて設置) (B192-C196).
- 手順11 (Z): teach `検出位置` = 200 (step) so the stage does not rub the bottom when X/Y move (B227-B228). 手順12 (Y) / 13 (X): teach lens to dish centre by eye (not exact); X for every drawer 1～10 (10 records); these are the base for サーチ基準位置設定 (B255-B288).
- 手順14 (Z): with X/Y at drawer-1 position, Z focus expected around 7000～10000 (step); confirm no collision with drawer glass (B315-B318).
- ② 手順1: start unit + TL-4 app; hold menu button 5 (10？) s → メンテナンス画面 (B2-B3) ⚠️ duration uncertain in source. 手順2: password `[MASKED]` → OK (B27).
- 手順3-4 `座標位置設定`: enter X/Y base from ① for each drawer at `A-1` and `E-5`; Z base = 7000 (B51-B77).
- 手順5-7 `サーチ基準位置設定`: select drawer (1～10 in turn); drawer opens, set dish, close (B122-B171).
- 手順8: on `A-1` screen first find マークE X/Y/Z ("only chance to search マークE") and record it (B195-B199). Jog step per click:

| Axis | 通常 | Shift | Ctrl | Ref |
|---|---|---|---|---|
| X | 4 um | 20 um | 100 um | D202-F202 |
| Y | 1 um | 10 um | 100 um | D203-F203 |
| Z | 0.25 um | 2.5 um | 10 um (衝突注意) | D204-G204 |
- 手順9-13: find A-1 (X/Y/Z) → 次へ; E-5 (X/Y only, Z not adjustable) → 次へ; A-2～E-4 auto-captured; click image to fine-tune position/focus; 戻る; 次へ to finish (B229-B330).
- 手順14-16: repeat from 手順5 for remaining drawers; check A-1～E-5 of all drawers in 座標位置設定; enter recorded マークE coordinates per drawer; 戻る (B354-B424).

---
## 3. SETUP-OLD — `セットアップ手順書.docx`

| § | Title | Key content |
|---|---|---|
| 1 | 用意するもの | USB stick with `ドライバ等/` Aaeon (ボードPC用SDK), Camera (カメラ用SDK), IncubatorA (培養A基板用デバイスドライバ), NoritakeTP (タッチパネル用ドライバライブラリ), USB-IO, VS2019; `プログラム/C-Root/TL-4` (debug app), `プログラム/ProgramData/Astec/TL-4` (settings) |
| 2.1-2.6 | ドライバ等のインストール | `Aaeon/Setup/setup.exe`; `Camera/SentechSDKInstaller.exe` (`Complete`); `IncubatorA/Driver/x64/dpinst.exe`; NoritakeTP: no install; `USB-IO/Steup/CDM212364_Setup.exe`; `VS2019/VC_redist.x64.exe` |
| 3.1 | TL-4のデバッグ用アプリ一式 | Copy `C-Root/TL-4` to root of C |
| 3.2 | 設定ファイル一式 | Show hidden files, copy `ProgramData/Astec` to `C:/ProgramData`, hide again |
| 3.3 | デバイス制御用設定ファイル | `DeviceControl.ini` [Debug] `Stub-IncubatorA`, `Stub-USB-IO`, `Stub-Camera`, `Stub-Motor`, `Stub-TouchPanel`, `Stub-BoardPC`: 0 = 通信有効 / 1 = 通信無効; "基本的には無効とし、必要に応じて有効"; if stage enabled set [Motor] `COM-Number` (Device Manager) |

---
## Open points
- ⚠️ ① switch values (号機 / 終端抵抗 / 機能設定) only in screenshots, not readable.
- ⚠️ INIT-MAIN 手順7 camera power tool "製作予定"; MAIN powers camera via IncubatorA (`devices-non-stage.md`).
- ⚠️ `.mxex` motor parameter files (2023-07-13) are on a Pulstec server — not in workspace; compare with current speed settings not possible.

## Conflicts listed in design-vs-software

Differences recorded in [design-vs-software.md](../design-vs-software.md) that involve this document and are not discussed above:

- C-51: Installer / procedure INI values vs code defaults
- C-62: Other `ImageProcessing.ini` defaults

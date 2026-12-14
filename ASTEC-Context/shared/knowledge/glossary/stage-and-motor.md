---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-tl4-glossary#5, doc:HM-60262E, doc:HM-60423J, doc:HM-60252J, doc:V-209, doc:DS651, doc:DS652, doc:PARAM-DB, doc:SETUP-LEGACY, doc:VN-MotorXYZ, doc:MD09-DS65101M-4, doc:MD09-DS65201M-3, doc:MD09-DS61001M-3, doc:TD210209R03, doc:TL-4-stage-initial-setup-procedure]
---
# XYZ stage and motor

A Vietnamese term marked `*` is a proposal that is not confirmed. `—` means no source gives the term. **Keep** means keep the original notation in all languages.

## Stage and axes

| English | JA | VI | Rule |
|---|---|---|---|
| XYZ stage | XYZステージ | bàn trượt XYZ / XYZ stage | Prefer `XYZ stage` internally |
| Stage | ステージ | stage / bàn trượt | Never "giai đoạn" here |
| X / Y / Z axis | X軸 / Y軸 / Z軸 | trục X / Y / Z | Z is mainly the focus axis |
| Stage controller | ステージコントローラー | bộ điều khiển stage | |
| Motor driver | モータードライバー | bộ điều khiển motor / motor driver | |
| Ball screw | — | vít me bi | |
| Travel range | 移動範囲 | phạm vi di chuyển | |
| Resolution | — | độ phân giải | |
| Mechanical stopper | メカストッパー | — | |
| Evacuate (Z retract) | 退避 | rút trục Z* | |
| Avoid collision | 衝突を防止する | tránh va chạm | |

## Position

| English | JA | VI | Rule |
|---|---|---|---|
| Coordinate | 座標 | tọa độ | |
| Coordinate position setting | 座標位置設定 | cài đặt vị trí tọa độ* | UI name |
| Position coordinate set (ABSPEN) | 位置座標設定 | — | Keep `ABSPEN` |
| Current / absolute / relative position | 現在位置 / 絶対位置 / 相対位置 | vị trí hiện tại / tuyệt đối / tương đối | |
| Movement amount | 移動量 | lượng di chuyển | |
| Move to a specified position | 指定位置移動 | di chuyển vị trí chỉ định | |
| Position deviation | 位置ずれ | sai lệch vị trí | |
| Relative correction | 相対移動量の位置補正 | hiệu chỉnh tương đối | |
| Origin | 原点位置 | vị trí gốc | |
| Origin search | 原点位置出し | tìm gốc | |
| Return-to-home | 原点復帰 | về gốc* | |
| High-speed return-to-home | 高速原点復帰 (ZHOME) | về gốc tốc độ cao* | Keep `ZHOME` |
| Homing (mechanical origin / software origin) | 原点復帰（メカ原点出し／ソフト原点） | về gốc (gốc cơ khí / gốc phần mềm)* | |
| Push-motion operation | 押し当て運転 | vận hành kiểu tì chặn* | |
| Push-against homing move | 原点位置出し移動（押し当て移動） | di chuyển tìm gốc kiểu tì chặn* | |
| Preset | プリセット | preset | |
| Battery-less absolute sensor | バッテリレスアブソリュートセンサ（ABZOセンサ） | cảm biến absolute không pin | |

## Operation and speed

| English | JA | VI | Rule |
|---|---|---|---|
| Motor / motor control / motor speed | モーター / モーター制御 / モーター速度 | motor / điều khiển motor / tốc độ motor | |
| Motor speed setting | モータースピード設定 | cài đặt tốc độ motor* | UI name |
| Motor parameters | モーターパラメータ | tham số motor | |
| Operation data | 運転データ | dữ liệu vận hành | |
| Positioning operation | 位置決め運転 | vận hành định vị | |
| Absolute / relative positioning | 絶対位置決め運転 / 相対位置決め運転 | định vị tuyệt đối / tương đối | |
| Direct data operation | ダイレクトデータ運転 (DD) | — | Keep `DD` |
| Continuous operation | 連続運転 | vận hành liên tục* | |
| JOG movement | JOG移動 / JOG運転 | JOG | |
| Stage move mode (Drive / Capture / Jog / Origin) | 移動モード | — | Keep the mode names |
| Stage move delay | ステージ移動ディレイ | độ trễ sau khi di chuyển stage* | |
| Starting speed | 起動速度 | tốc độ khởi động* | |
| Operating speed | 運転速度 | tốc độ vận hành* | |
| Initial speed / top speed | 初速 / トップスピード | tốc độ ban đầu* / tốc độ tối đa* | Pulstec wording |
| Acceleration / deceleration | 加減速 | tăng/giảm tốc | |
| Accel / decel rate | 加減速レート | tốc độ tăng/giảm tốc* | |
| Accel / decel time | 加減速時間 | thời gian tăng/giảm tốc | |
| Accel / decel mode (trapezoidal / rectangular) | 加減速モード（台形／矩形） | chế độ tăng/giảm tốc (hình thang / chữ nhật)* | |
| Speed limit | 速度制限 | giới hạn tốc độ | |
| Pulse | パルス | xung | |
| Torque / insufficient torque | トルク / トルク不足 | torque / thiếu torque | |
| Retry (driver command) | リトライ | thử lại | |

## Driver setup

| English | JA | VI | Rule |
|---|---|---|---|
| Slave address (server address) | 号機番号（サーバーアドレス） | địa chỉ slave* | |
| Address / termination-resistor / function switch | 号機設定スイッチ / 終端抵抗設定スイッチ / 機能設定スイッチ | — | |
| Termination resistor | 終端抵抗 | điện trở đầu cuối* | |
| ID share mode | IDシェアモード | — | |
| Support software | サポートソフト | công cụ hỗ trợ | |
| Initial setting | 初期設定 | cài đặt ban đầu | |
| Setup procedure | セットアップ手順書 / 初期設定手順書 | thủ tục setup | |

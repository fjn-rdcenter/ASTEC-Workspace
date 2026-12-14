---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-tl4-glossary#1, doc:astec-tl4-glossary#3, doc:DS610, doc:DS651, doc:PARAM-DB, doc:SETUP-LEGACY, doc:MD09-DS61001M-3, doc:TD210209R03, doc:TD210214R01, doc:CHRONOS-manual-20260729, doc:MD09-DS65301M-3, doc:MD09-DE63001M-2, user:quan-nm2@2026-11-03, user:quan-nm2@2026-11-06]
---
# Products and hardware

Product names, TL4 components and devices. A Vietnamese term marked `*` is a proposal that is not confirmed. Confirm it before you use it in a customer document. `—` means no source gives the term.

## Products and systems

| Term | JA | VI | Rule |
|---|---|---|---|
| CCM iBIS | CCM iBIS | CCM iBIS | Product name, usually TL3. Do not translate |
| CCM Chronos | CCM Chronos | CCM Chronos | Product name, usually TL4. Do not translate |
| TL3, TL4 | TL3, TL4 | TL3, TL4 | Keep |
| NEXT | NEXT | máy NEXT | Machine name, mostly used with TL4. Keep |
| ASTEC Image Intelligence (AII) | ASTEC Image Intelligence | ASTEC Image Intelligence | Product name. Do not translate |
| Image Intelligence Engine ("AII-Engine") | — | Image Intelligence Engine | The analysis engine of ASTEC Image Intelligence. Keep |
| Viewer | Viewer / ビューア | Viewer | Prefer `Viewer` in technical documents |
| Engine | Engine / エンジン | Engine | Keep `Engine` as the component name |
| Transfer | Transfer | Transfer | Keep when it is the module name. The verb is 転送 |
| ASTEC demo app | デモアプリ | ASTEC demo app | The slide heading "Demo App:" stays English |
| LifeWhisperer | LifeWhisperer | LifeWhisperer | Product and model name. Do not translate. "Light Whisperer" is a misspelling |
| Embryo Grid | Embryo Grid | Embryo Grid | Dish type A (25 wells). Product name, keep |
| Embryo Pod | Embryo Pod | Embryo Pod | Dish type B (15 wells). Product name, keep |
| Kohzu Seiki | 神津精機 | Kohzu Seiki | Stage maker. Company name, keep |

## TL4 components

| English | JA | VI | Rule |
|---|---|---|---|
| Incubator | インキュベーター | tủ nuôi phôi / máy ấp phôi | In TL4 technical text, `tủ nuôi phôi` is clearer |
| Time-lapse incubator | タイムラプスインキュベーター | máy nuôi cấy time-lapse | |
| Embryo culture observation device | 胚培養観察装置 | thiết bị quan sát nuôi cấy phôi | |
| Device | 装置 / 機器 | thiết bị | |
| Chamber | チャンバー | buồng nuôi cấy | Not the generic "phòng" |
| Drawer | ドロワー | ngăn chứa dish / ngăn kéo | In technical explanations, `ngăn chứa dish` |
| Dish | ディッシュ | đĩa nuôi cấy | `dish` is fine in internal chat |
| Dedicated dish | 専用ディッシュ | đĩa chuyên dụng | |
| Well | ウェル | giếng chứa phôi | Not simply "lỗ" |
| Pod | Pod / ポッド | pod | Keep unless an official translation exists |
| Oil | オイル | dầu | Culture or mineral oil |
| Thin oil layer / thick oil layer | 薄いオイル層 / 厚いオイル層 | lớp dầu mỏng / lớp dầu dày | |
| Air bubble | 気泡 | bọt khí | |
| Incubation unit | 培養部 | bộ phận nuôi cấy | |
| Imaging unit | 撮影部 | bộ phận chụp | |
| Display unit | 表示部 | bộ phận hiển thị | |
| Operation unit | 操作部 | bộ phận thao tác | |
| Control unit | 制御部 | bộ phận điều khiển | |
| Incubation controller | 培養コントローラー | bộ điều khiển nuôi cấy | |
| Incubator A (incubation control board A) | 培養A（培養A基板） | — | |
| Board PC | ボードPC | — | |
| Hardware / software | ハードウェア / ソフトウェア | phần cứng / phần mềm | |
| Board revision | 基板改版 | bản sửa đổi board | |
| Sensor | センサー / センサ | sensor | |
| Heater | ヒーター | heater | |
| Solenoid valve | 電磁弁 | van điện từ | |
| Three-way valve | 三方弁 | van 3 ngả | |
| Circulation pump | 循環用ポンプ | bơm tuần hoàn | |
| Cooling fan | 冷却ファン | quạt làm mát | |
| Port | 接続ポート | cổng kết nối | |
| Connector | コネクタ | đầu nối | |
| External device | 外部機器 | bộ điều khiển ngoại vi | |
| External recorder | 外部記録計 | thiết bị ghi bên ngoài | |

## Temperature and gas

| English | JA | VI | Rule |
|---|---|---|---|
| Temperature control | 温度制御 | điều khiển nhiệt độ | |
| Target temperature / set temperature | 目標温度 / 設定温度 | nhiệt độ mục tiêu / nhiệt độ cài đặt | |
| Chamber ambient temperature | チャンバー周囲温度 / チャンバー周辺温度 | nhiệt độ xung quanh chamber | Both forms occur in MD09-DS61001M-3 |
| Control resolution | 制御分解能 | độ phân giải điều khiển | |
| PID control | PID制御 | điều khiển PID | |
| Gas concentration / concentration control | ガス濃度 / 濃度制御 | nồng độ khí / điều khiển nồng độ | |
| Target concentration | 目標濃度 | nồng độ mục tiêu | |
| CO2 / O2 concentration | CO2濃度／O2濃度 | nồng độ CO2/O2 | |
| Gas flow rate / gas circulation / gas line | ガス流量 / ガス循環 / ガスライン | lưu lượng khí / tuần hoàn khí / đường khí | |
| Gas guard function | ガスガード機能 | — | Replaces the manual changeover |
| Active cylinder changeover | 使用ボンベ切り替え | chuyển bình khí đang dùng* | ⚠️ The parameter table says O2, the TL4 software uses N2. Not resolved |
| Calibration | キャリブレーション / 校正 | hiệu chuẩn | |
| Correction value | 補正値 | giá trị hiệu chỉnh | |
| ADC reset / ADC monitoring | ADCリセット / ADC監視 | — / giám sát ADC | |
| Span parameter | スパンパラメータ | — | |

## Electrical and firmware

| English | JA | VI | Rule |
|---|---|---|---|
| Board | 基板 | board / bo mạch | Not "bảng" |
| Control / interface / heater board | 制御基板 / インタフェース基板 / ヒーター基板 | bo mạch điều khiển* / giao tiếp* / gia nhiệt* | From an SD830 document, not TL4 |
| Firmware | ファームウェア | firmware | |
| Main firmware | MFW / メインファーム | firmware chính | |
| Initial program loader | IPL | khởi tạo chương trình | |
| I/O signal | 入出力信号 | tín hiệu I/O | |
| USB-IO signal lines | CDBUS / DDBUS | — | Keep |
| Board-to-board I/O | 基板間IO | tín hiệu giao tiếp board | |
| Serial communication | シリアル通信 | giao tiếp nối tiếp | |
| Handshake | ハンドシェイク | tín hiệu bắt tay | |
| Voltage / current output | 電圧／電流出力 | đầu ra điện áp/dòng | |
| Contact / dry contact | 接点 / 無電圧接点 | tiếp điểm / tiếp điểm không điện áp | |
| Power cutoff / cutoff circuit | 電源遮断 / 遮断回路 | ngắt nguồn / mạch ngắt | |
| Overheat cutoff circuit | 過熱遮断回路 | mạch ngắt quá nhiệt | |
| Main power / control power | 主電源 / 制御電源 | nguồn chính* / nguồn điều khiển* | |
| Watchdog (health monitoring) | Pwatchdog（死活監視） / ウォッチドッグ / WDT | giám sát hoạt động* / watchdog | Keep `Pwatchdog` as the name of the TL4 monitoring program |
| Restart | 再起動 | khởi động lại | |

## Camera tools and setup

| Term | JA | VI | Rule |
|---|---|---|---|
| StViewer / StNICConfig | StViewer / StNICConfig | — | Sentech camera tools. Keep |
| Persistent IP / Jumbo Packet | Persistent IP / Jumbo Packet | — | Network settings of the camera. Keep |
| Unified Write Filter (UWF) | UWF | — | Windows write filter on the TL4 PC. Keep |
| Pre-shipment initialization | 出荷前初期化 | khởi tạo trước khi xuất xưởng* | |
| Auto-loading | オートローディング | — | |

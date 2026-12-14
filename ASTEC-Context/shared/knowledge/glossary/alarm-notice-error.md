---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-tl4-glossary#13, doc:MD09-DS61001M-3, doc:MD09-DS65101M-4, doc:MD09-DS65101M-5, doc:MD09-DS65201M-3, doc:MD09-DS65201M-4, doc:MD09-DS65301M-3, doc:MD09-DE63001M-2, doc:MD14-DS65301M-0, doc:CHRONOS-definitions-and-database-list, doc:CHRONOS-manual-20260729, doc:TD210209R03, doc:DS651, doc:DS61002, doc:SW-TRACE, user:quan-nm2@2026-11-26]
---
# Alarms, notices, errors, and safety

## Keep the categories apart

| JA | English | VI |
|---|---|---|
| 異常 | abnormality, error condition | bất thường |
| 異常通知 | abnormality notice | thông báo bất thường |
| 通知 | notice, notification | thông báo |
| 警報 | alarm | cảnh báo / alarm |
| エラー | error | lỗi |
| 警告 | warning | cảnh báo |
| 情報 | information | thông tin |

- In TL4 documents, keep the source's distinction between notice, alarm and error. Never translate all of them as "cảnh báo".
- UI labels stay exactly as on the screen, for example `Alarm` and `Information`. Not アラーム or インフォメーション.
- 「通知を表示する」 (show a notice) is not 「警報を発生させる」 (raise an alarm).

## Detection

| English | JA | VI |
|---|---|---|
| Error detection | エラー検知 / 異常検知 | phát hiện lỗi |
| Detection condition / detection time | 検知条件 / エラー検知時間 | điều kiện phát hiện / thời gian phát hiện |
| Mutual monitoring | 相互監視 | giám sát qua lại |
| Runaway / uncontrollable | 暴走 / 制御不能 | chạy mất kiểm soát / không thể điều khiển |
| Recovery from an error / restore state | 復旧 / 復帰 | khôi phục sau lỗi / khôi phục trạng thái |

## Errors

| English | JA | VI |
|---|---|---|
| Communication error | 通信異常 | lỗi giao tiếp |
| Camera / stage / touch panel communication error | カメラ通信異常 / ステージ通信異常 / タッチパネルモニター通信異常 | lỗi giao tiếp camera / stage / touch panel |
| Controller communication error | 培養部コントローラー通信異常 | lỗi giao tiếp controller |
| Illumination not lit / abnormal illumination | カメラ照明異常（非点灯） / カメラ照明異常（異常点灯） | lỗi camera không sáng / sáng bất thường |
| Well detection error / dish position error | ウェル検出異常 / ディッシュ位置異常 | lỗi phát hiện well / lỗi vị trí dish |
| Image storage destination error | 画像保存先異常 | lỗi nơi lưu ảnh |
| Temperature sensor error / gas sensor error | 温度センサー異常 / CO2／O2センサー異常 | lỗi cảm biến nhiệt / lỗi cảm biến khí |
| Gas circulation error | ガス循環異常 | lỗi tuần hoàn khí |
| Drawer / chamber over- or under-temperature | ドロワーオーバーテンプ / ドロワーアンダーテンプ / チャンバーオーバーテンプ／アンダーテンプ | drawer quá / thấp nhiệt; chamber quá / thấp nhiệt |
| CO2 / O2 over- or under-concentration | CO2・O2オーバーコンセントレーション／アンダーコンセントレーション | CO2 / O2 quá / thấp nồng độ |
| Flow overflow / underflow | 流量オーバーフロー／アンダーフロー | lưu lượng quá / thấp |
| Drawer open detection | ドロワー開放検知 | phát hiện drawer mở |
| Timeout | タイムアウト | timeout |

The gas sensor error is written CO2／O2センサー異常 in the design document and CO2センサ異常 in the definitions list.

## Notices

A Vietnamese term marked `*` is a proposal that is not confirmed.

| English | JA | VI |
|---|---|---|
| Embryo confirmation notice | 胚確認通知 | thông báo xác nhận phôi |
| Consumables replacement notice | 消耗品交換通知 | thông báo thay vật tư |
| Grease replacement notice | グリス交換通知 | thông báo thay mỡ* |
| Pause-release suggestion notice | 一時停止解除提案通知 | thông báo đề xuất hủy tạm dừng* |

## Sounds and lamps

| English | JA | VI |
|---|---|---|
| Buzzer / buzzer off | ブザー / ブザーOFF・ブザーを停止する | buzzer / tắt buzzer |
| Notice sound / alarm sound | 通知音 / 警報音 | âm thông báo / âm cảnh báo |
| Run lamp / notice lamp / alarm lamp | 運転ランプ / 通知ランプ / 警報ランプ | đèn hoạt động / đèn thông báo / đèn cảnh báo |

## Safety and quality documents

| English | JA | VI | Rule |
|---|---|---|---|
| Safety function / safety | 安全機能 / 安全性 | chức năng an toàn / độ an toàn | |
| Safety class / software safety class | 安全性クラス / ソフトウェア安全性クラス | phân loại an toàn / cấp an toàn phần mềm* | |
| Risk management / risk control ID | リスクマネジメント / リスクコントロールID | risk management / — | |
| Verification | 検証 | xác minh thiết kế | Design verification. For checking a model result, see [core.md](core.md) |
| Validation | バリデーション | validation | The documents do not use 妥当性確認 |
| Applicable standard | 適用規格 | tiêu chuẩn áp dụng | |
| Intended purpose | 使用目的 | mục đích sử dụng | |
| Traceability matrix | トレーサビリティマトリックス | ma trận truy vết* | |
| Grey zone (a link that needs justification) | グレーゾーン | vùng xám* | |
| Trust boundary | 信頼境界 | ranh giới tin cậy* | Security (STRIDE) |

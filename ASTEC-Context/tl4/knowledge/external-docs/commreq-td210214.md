---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:COMMREQ-TD210214]
authority: customer-old-design
---
# COMMREQ-TD210214 — 《TL-4》通信要求仕様書 (Communication Requirements Specification, Modbus RS485 register map) R01

Old design (Pulstec / ASTEC customer document), information only: the delivered TL4 software wins. Differences with the software are listed in [design-vs-software](../design-vs-software.md).
## 0. Summary
- Defines the **Modbus-RTU slave interface of the TL-4 culture controller A board** (RS485, for external monitoring): fixed line settings (§2) and one address map (§3) of **addresses 1000–1115**, 16-bit "Short" registers. All registers are **R** (read) except four system registers (R/W).
- Function codes **0x04 (read only)** and **0x10 (write only)**; CRC enabled.
- Map layout: system 1000–1009; temperature 1010–1057; gas 1058–1065; flow 1066–1079; humidity 1080–1083; alarm bits 1084–1107 and notice bits 1108–1115 (16 bits per address = upper byte + lower byte, 8 bits each).
- The document is generic over a product family (humidifier, dehumidifier, gas line, 12 drawer channels …); a note on p.11 says grey text = address reserved but **not used in this model**. Only rows with a "TL-4 参照No." (SH402001–009 line settings, SH403001–SH403174 registers) apply to TL-4.
- R01 predates the HW Ver1 changes (monitor O2, CO2 / N2 pressure …); those re-use spare addresses of this map in [DS653](ds653.md) §3.1.23.8.

## 1. Overview (§1, p.3)
Defines the requirements for **Modbus communication of the TL-4 series time-lapse incubator**. Contents list: 1 概要, 2 通信仕様, 3 アドレスマップ.

## 2. Communication specification (§2, p.3)
| Item | Value | Ref |
|---|---|---|
| Standard | RS485 | SH402001 |
| Protocol | Modbus-RTU | SH402002 |
| Baud rate | 9600 bps (fixed) | SH402003 |
| Data length | 8 (fixed) | SH402004 |
| Stop bit | 1 (fixed) | SH402005 |
| Parity | Even | SH402006 |
| Flow control | none | SH402007 |
| Function codes | 0x04 (Read only), 0x10 (Write only) | SH402008 |
| CRC | enabled | SH402009 |

## 3. Address map (§3, p.3–11)
Columns: address · class · register name · attribute (R / R/W) · data type · remark · TL-4 参照No. Value encoding is "x10": e.g. 12.3 °C → 123, 12.3 % → 123, 123 ml/min → 123, 95.0 %Rh → 950, Ver.1.23 → 123.

### 3.1 System (1000–1009, p.3)
| Addr | Register | Attr | Remark | Ref |
|---|---|---|---|---|
| 1000 | 機器名 | R | **1002 (fixed) → TL-4** | SH403001 |
| 1001 | ファームウェアバージョン A (培養基板 A) | R | Ver.1.23 → 123 | SH403002 |
| 1002 | ファームウェアバージョン B (培養基板 B) | R | same | SH403003 |
| 1003 | アプリケーションバージョン (PC) | R | same | SH403004 |
| 1004 | 構成 | R/W | 1 → 1 unit connected, 2 → 2 units … | SH403005 |
| 1005 | システム状態 | R | 0 = initialising, 1 = running | SH403006 |
| 1006 | インキュベーター No. | R/W | 0–999, changeable on the device | SH403007 |
| 1007 | シリアル番号 | R/W | 00000–99999, changeable on the device | SH403008 |
| 1008 | スレーブ ID | R/W | initial value **0x10**, changeable on the device | SH403009 |
| 1009 | 予備 | R/W | reserved | — |

### 3.2 Temperature (1010–1057, p.3–4) — all R, 12.3 °C → 123
| Addresses | Register | TL-4 refs |
|---|---|---|
| 1010–1021 | CH1–CH12 ドロワー温度 | SH403010–019 (CH1–CH10 only) |
| 1022–1024 | CH1–CH3 チャンバー温度 | SH403020–022 |
| 1025 | チャンバー周囲温度 (in the CH4 slot) | SH403023 |
| 1026–1033 | CH5–CH12 チャンバー温度 | — (not used) |
| 1034–1037 | CH1–CH4 ガス調整部温度 | — |
| 1038–1041 | CH1–CH4 ガスライン温度 | — |
| 1042–1045 / 1046–1049 | 加湿部温度 / 加湿部蓋温度 CH1–CH4 | — |
| 1050–1053 / 1054–1057 | 除湿部温度 / 除湿部蓋温度 CH1–CH4 | — |

### 3.3 Gas, flow, humidity (1058–1083, p.4) — all R
| Addresses | Register | Encoding | TL-4 refs |
|---|---|---|---|
| 1058 | CH1 CO2 濃度 | 12.3 % → 123 | SH403024 |
| 1059 | CH2 **監視用** CO2 濃度 | same | SH403025 |
| 1060–1061 | CH3–CH4 CO2 濃度 | same | — |
| 1062 | CH1 O2 濃度 | same | SH403026 |
| 1063–1065 | CH2–CH4 O2 濃度 | same | — |
| 1066–1067 | CH1–CH2 流量 | 123 ml/min → 123 | SH403027–028 |
| 1068–1079 | CH3–CH14 流量 | same | — |
| 1080–1083 | CH1–CH4 湿度 | 95.0 %Rh → 950 | — |

### 3.4 Alarm bits (1084–1107, p.4–9) — all R, normal 0 / active 1
Each address holds two bytes (上位 = upper, 下位 = lower), Bit0–Bit7 each. Classes printed in the 分類 column are 警報 (alarm) or 通知 (notice).
| Addresses | Content (bit order CH1, CH2 …) | TL-4 refs (examples) |
|---|---|---|
| 1084–1086 | over-temp: drawer CH1–12, chamber CH1–3 + surroundings (Bit7 of 1084 lower), chamber CH5–12, gas unit, gas line, humidifier, dehumidifier | SH403029–042 |
| 1087–1089 | under-temp (same layout) | SH403043–056 |
| 1090–1092 | hardware over-temp (same layout) | SH403057–070 |
| 1093 | upper Bit0–5: CO2 over / under, **監視用** CO2 over / under, O2 over / under concentration; Bit6–7 (R01) CH3 / CH4 O2 濃度異常; lower: flow overflow CH1–8 | SH403071–078 |
| 1094–1095 | overflow CH9…, underflow CH1…, pump overflow / underflow CH1–4 | SH403079–083 area |
| 1096–1098 | temperature-sensor fault: drawer CH1–10, chamber CH1–3 + surroundings, others | SH403083–096 |
| 1099 | upper: CO2 sensor CH1, **監視用** CO2 sensor CH2, CO2 CH3–4, O2 sensor CH1–4 (Bit4–7); lower: flow-sensor fault CH1–8 | SH403097–101 |
| 1100 | upper Bit0–7: flow-sensor fault CH9–CH16 (R01); lower: humidity-sensor fault CH1 …, CO2 calibration error CH1–4 (Bit4–7) | SH403102 |
| 1101 | upper: O2 calibration error CH1–4 | SH403103 |
| 1102–1103 | over / under humidity | — |
| 1103 lower Bit4 – 1104 | ドロワー開放 CH1–CH10 (Bit4 of 1103 lower to Bit5 of 1104 upper); 加湿部蓋開放 | SH403104–113 |
| 1105 | カメラ照明異常 (点灯 = abnormal lighting) CH1–9; lower Bit4: カメラ照明異常 (非点灯) — printed as 通知 | SH403114–115 |
| 1106–1107 | カメラ通信異常 (通知), 培養コントローラー A / B / C 通信エラー (alarm, 1107 upper Bit4–6), タイムラプスコントローラー通信エラー (通知, 1107 lower) | SH403116–120 |

### 3.5 Notice bits (1108–1115, p.9–11) — all R, normal 0 / active 1
| Addresses | Content | TL-4 refs |
|---|---|---|
| 1108 | 加湿水交換通知 (upper); O2 センサー交換通知 CH1–4 (lower, class printed "警報"); ウェル検出異常 CH1–4 (lower Bit4–7) | SH403121–124 |
| 1109 | ウェル検出異常 CH5–CH10 (upper Bit0–5); ディッシュ位置異常 CH1–CH10 | SH403125–140 area |
| 1110 | ディッシュ位置異常 (cont.), ステージ通信異常 (Bit4), 異常終了 | SH403141–142 |
| 1111 | メモリ異常 (EEPROM), システム監視機能異常, 画像保存先異常, 画像保存先残容量低下, 画像保存先容量不足 | SH403143–147 |
| 1112 | USB メモリ通信異常, USB メモリ容量不足, 遮断回路異常, PC 温度異常 | SH403148–151 |
| 1113 | 胚確認 CH1–CH12 (upper 8 + lower Bit0–3) | SH403152–161 |
| 1113 lower Bit4 – 1114 upper | 一時停止解除提案 CH1–CH12 | SH403162–171 |
| 1114 lower | タッチパネルモニター通信異常 CH1–4; 消耗品交換; グリス交換 (SH403174) | SH403172–174 |
| 1115 | 予備 (all bits) | — |
Footnote p.11: grey text = address kept but **not used in this model**.

## Open points
- **OPEN-216** · Trạng thái: mở · No revision history or date inside the extracted text (cover page 1 has no text); "R01, 2022-06-30" comes from the file name only · Nguồn: PDF p.1.
- **OPEN-217** · Trạng thái: mở · The map is a product-family template (drawer CH1–12, gas CH1–4, flow CH1–14, humidity …). Which rows TL-4 uses is only shown by the "TL-4 参照No." column and the grey-text note (grey formatting not visible in text extraction). Rows without a ref are listed here as "not used" by that rule — `Inference (high)` · Nguồn: p.3–11.
- **OPEN-218** · Trạng thái: mở · Table extraction merged some bit rows; the bit positions in sections 3.4 / 3.5 above are summarised (first and last bits of each group), and 1109–1112 address boundaries for upper / lower bytes should be re-checked against the PDF before quoting a single bit · Nguồn: p.9–11.
- **OPEN-219** · Trạng thái: mở · Class column inconsistencies kept as printed: カメラ照明異常 (非点灯) and カメラ通信異常 = 通知 but located in the alarm range; O2 センサー交換通知 printed as 警報 · Nguồn: p.9–10.

## Policy findings
- None. The document has no patient data, credentials, host names or IP addresses.

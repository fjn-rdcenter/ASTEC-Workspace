---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:GT1PASS]
authority: vendor
---
# GT1PASS — GT-1Pass 解説資料 (Noritake GT-VP setup tool guide)

Vendor document. How TL4 uses it belongs to the code repository.
## Scope
Explains the Windows PC support tool **GT-1Pass** for the module **GT-VP** (高感度タッチ液晶モジュール, video-input type): check / change settings (touch sensitivity, backlight, communication), reset to factory settings, output setting command codes for other writers (GT1PASS p.1). Assumes the tool is already installed.

## Section map
| § | Title | Page | Content |
|---|---|---|---|
| 1 | はじめに | 1 | purpose, TOC |
| 2.1 | メイン画面 | 2–3 | port, language, BPS, touch pack, product info, parameter sliders, memory switch read/write, factory reset, touch-panel tab, I2C slave address, UART, touch package |
| 2.2 | 詳細設定画面 | 4 ||
| 3.1 | 準備・接続 | 5 | HDMI + USB cable, power on; Windows 7 needs the winUSB driver (not Windows 8+) |
| 3.2 | メモリスイッチ | 5 | values at power-on; write / factory reset; "コード" output for production writers |
| 3.3 | タッチ感度・明るさ | 6–7 | slider = temporary change, pink OK button 10-second countdown (no click = reverts); lower threshold = more sensitive (thick / acrylic cover, gloves), higher = noise-resistant; backlight bigger = brighter; advanced screen has a 試行 button (second click within 10 s fixes) |
| 3.4 | タッチ信号確認 | 7 | OFF / Single / Multi 10 |
| 3.5 | 通信設定 | 8 | I2C slave addresses (HID and command), UART speed and parity |
| 3.6 | 標準リファレンス設定 | 8 | test with allowed noise level and measurement count; success = ON, failure = OFF with initial values; panel must be clear of water / objects; stored value survives power-off but must be switched ON by command at each power-up |
| 4 | お問い合わせ先 | 8 | vendor contact (not copied) |

## Key facts
- Touch threshold: low = sensitive but noise-prone; high = noise-resistant but needs firm touch (GT1PASS p.6).
- Memory-switch targets: touch sensitivity, backlight brightness, communication settings (GT1PASS p.2).
- Touch package slots: 0 = factory, 1–4 = user (GT1PASS p.3).

## Open points
- The folder places this guide next to the PC-unit procedure but the procedure does not cite it by name (Inference: reference for the touch monitor settings).
- Screenshots (6 + 4 + 2 images, pp.5–8) not described.

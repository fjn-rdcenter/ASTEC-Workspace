---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:AAEON-EAPI]
authority: vendor
---
# AAEON-EAPI — aaeonEAPI User Guide (AAEON board EAPI, Windows DLL API for board info / hardware monitor / GPIO / I2C / smart fan / backlight / watchdog)

Vendor document. How TL4 uses it belongs to the code repository.
## 0. Summary
- 19-page API reference of  (+ , ) for AAEON boards; functions are `EApiStatus_t EAPI_CALLTYPE EApi…`. Functions return  when the library is not initialised. (p.3, p.5)
- Function groups: init / uninit (p.3), board information (p.4), hardware monitor (p.5–6), digital I/O (p.7–9), SMBus / I2C (p.10–12), smart fan (p.13–14), backlight (p.15–16), watchdog timer (p.17–19).

## 1. Document history (p.2)
| Version | Date | Description |
|---|---|---|
| 1.00 | (blank) | First Release |
| 1.06 | 2017.10.26 | Modify some typo |
| 1.07 | 2017.11.10 | Adjust some format incorrect |
| 1.08 | 2018.04.11 | Add parameter for  |
| 1.09 | 2018.05.14 | Change to `EApiSfanGetCaps` |
| 1.10 | 2018.01.25 | Add eDP backlight control function |
- Dates are not in chronological order (1.10 is dated earlier than 1.08 / 1.09) — printed as is (OPEN-227).

## 2. Initialise / uninitialise (p.3)
| Function | Rule |
|---|---|
| `EApiLibInitialize(void)` | call before any other API function |
| `EApiLibUnInitialize(void)` | call before program exit |
| `EApiVGALibInitialize(void)` | call before any video-backlight API function |
| `EApiVGALibUnInitialize(void)` | call before video-backlight program exit |

## 3. Board information (p.4)
`EApiBoardGetStringA(Id, pBuffer, pBufLen)` — Id values: , , , , .
Returns: ,  (pBufLen NULL, or pBuffer NULL with non-zero length), `UNSUPPORTED` (unknown Id),  (strlen+1 > *pBufLen), `SUCCESS`.

## 4. Hardware monitor (p.5–6)
Features: temperature, voltage, fan speed (p.5).
| Function | Parameters | Returns |
|---|---|---|
| `EApiHWMONGetCaps(Id, *pFanEnable, *pTempEnable, *pVoltEnable)` | Id (list below) | each out = 1 enable / 0 disable; , `UNSUPPORTED`, `SUCCESS` |
| `EApiBoardGetValue(Id, *pValue)` | same Id list | `*pValue` = value; ,  (pValue NULL), `UNSUPPORTED`, `SUCCESS` |

Value Ids (identical for both functions): fan  / `_FAN_CHIPSET` / `_FAN_SYSTEM`; temperature  / `_CHIPSET_TEMP` / `_SYSTEM_TEMP`; voltage  / `_2V5` / `_3V3` / `_VBAT` / `_5V` / `_5VSB` / `_12V` / `_DIMM` / `_3VSB`; plus ,  (spelling as printed).
- The guide gives **no unit or scale** for any value.

## 5. Digital I/O (p.7–9)
Id = `EAPI_GPIO_GPIO_ID(GPIO_NUM)`; `Bitmask` = affected bits (example 0xFFFFFFFF). Common returns: ,  (Bitmask==0), `UNSUPPORTED` (Id), , `SUCCESS`.
| Function | Out / in | Extra return |
|---|---|---|
| `EApiGPIOGetCaps(Id, PinCount, pDioDisable)` | PinCount; pDioDisable 1 = Disable, 0 = Enable | — |
| `EApiGPIOGetDirection(Id, Bitmask, *pDirection)` | current direction | — |
| `EApiGPIOGetLevel(Id, Bitmask, *pLevel)` | current level | — |
| `EApiGPIOSetDirection(Id, Bitmask, Direction)` | — |  |
| `EApiGPIOSetLevel(Id, Bitmask, Level)` | — | (INVALID_BITMASK not listed) |

## 6. SMBus / I2C (p.10–12)
Bus Ids: , `_I2C_LVDS_1`, `_I2C_LVDS_2`,  / `_3`,  / `_2` / `_3`. Addr = encoded 7/10-bit device address.
| Function | Purpose |
|---|---|
| `EApiI2CWriteReadRaw(Id, Addr, pWBuffer, WriteBCnt, pRBuffer, RBufLen, ReadBCnt)` | raw write / read; macros `EApiI2CWriteRaw`, `EApiI2CReadRaw` call it with NULL / 0 for the unused side |
| `EApiI2CReadTransfer(Id, Addr, Cmd, pBuffer, BufLen, ByteCnt)` | read with command / offset; Byte = 1, Word = 2 |
| `EApiI2CWriteTransfer(Id, Addr, Cmd, pBuffer, ByteCnt)` | write with command / offset (Seq & Page mode → ByteCnt) |
- Cmd encoding macros: `EAPI_I2C_ENC_STD_CMD(x)` (8-bit, `|EAPI_I2C_STD_CMD`), `EAPI_I2C_ENC_EXT_CMD(x)` (16-bit, `|EAPI_I2C_EXT_CMD`) (p.11).
- Error codes: , , `UNSUPPORTED`, ,  (bus busy / arbitration), `TIMEOUT` (clock stretching),  (address NAK),  (write only), `SUCCESS`.
- The guide's "API lib file / header file is aaeonEAPI.dll" lines repeat in the I2C, smart fan, backlight and watchdog sections (p.10, 13, 15, 17), unlike p.5 which names `.lib` /  (OPEN-228).

## 7. Smart fan (p.13–14)
Ids  / `01` / `02`.
| Function | Parameters |
|---|---|
| `EApiSfanGetCaps(Id, *pAutoModeCap)` | 1 = auto mode enabled / 0 = disabled |
| `EApiSfanGetStatus(Id, *pFanAutoMode, *pFullSpeedTemp, *pLowSpeedTemp, *pManualSpeed)` | mode 1 = Auto, 0 = Manual; full-speed temp 0–100 (full speed when above it); low-speed temp 0–100 (low speed when below it); manual speed 0–255 |
| `EApiSfanSetStatus(Id, FanAutoMode, FullSpeedTemp, LowSpeedTemp, ManualSpeed)` | same ranges |
Returns: , `UNSUPPORTED` (Id), `SUCCESS`.

## 8. Backlight (p.15–16)
Ids  … `_4`; LVDS panel brightness in voltage and PWM mode; brightness 0–255.
| Function | Notes |
|---|---|
| `EApiBKLIGHTGetCaps(*pBLCDevCount)` | number of backlight controls |
| `EApiVgaGetBacklightBrightness(Id, *pBright)` |  if pBright NULL |
| `EApiVgaSetBacklightBrightness(Id, Bright)` |  if Bright >  |
History row 1.10 calls this an "eDP backlight control function" (p.2); the section text speaks of LVDS (p.15).

## 9. Watchdog timer (p.17–19)
Purpose: auto-reboot after a system hang when the enabled board watchdog is not updated (p.17).
| Function | Parameters / meaning | Returns |
|---|---|---|
| `EApiWDogGetCap(*pMaxDelay, *pMaxEventTimeout, *pMaxResetTimeout)` | max delay, max event timeout (0 = unsupported), max reset timeout, all ms | , `UNSUPPORTED`,  (all NULL), `SUCCESS` |
| `EApiWDogGetStatus(*pwdtMinute, *pwdtCountTime, *pwdtReloadTime)` | minute / second mode, count time, reload time | , `SUCCESS` |
| `EApiWDogSetStatus(wdtMinute, wdtCountTime, wdtReloadTime)` | same | , `SUCCESS` |
| `EApiWDogReloadTimer(void)` | reload the timeout count | , `UNSUPPORTED`, `SUCCESS` |
| `EApiWDogStart(Delay, Minute, EventTimeout, ResetTimeout)` | ms values; Minute = minute or second control | adds  (over max), `RUNNING` (already running) |
| `EApiWDogStop(void)` | close the watchdog instance | , `UNSUPPORTED`, `SUCCESS` |

## Open points
- **OPEN-227** · Trạng thái: mở · Document History rows 1.08 / 1.09 are dated 2018.04.11 / 2018.05.14 but 1.10 is dated 2018.01.25; the edition cited by DS652 is "v1.10, 2018.01.25". Which date is correct is not stated. · Nguồn: AAEON-EAPI p.2

## Policy findings
- None. No class A data, credentials, host names, IPs, phone / e-mail in the document; document-history author names (p.2) deliberately not copied.

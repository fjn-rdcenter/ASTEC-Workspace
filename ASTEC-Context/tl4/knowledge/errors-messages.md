---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-kb-tl4-errors-messages]
---
# Messages, abnormalities and motor alarms on the imaging paths

Behaviour of the delivered TL4 software as read by FJS (source of December 2026), with the design documents where they agree. Differences with the old design: [design-vs-software](design-vs-software.md). Code-level detail stays in the code repository.

Scope: stage, AutoSearch, autofocus (AF), focus stacking, plus pointers for camera, light, drawer and incubator messages that touch these paths. Owner per area: AIIC (stage, image processing, AutoSearch worker) or Khối 3 (screens, devices other than the stage, incubator). Related pages: [xyz-stage-motor](xyz-stage-motor.md), [autosearch](autosearch.md), [autofocus](autofocus.md), [focus-stacking-tone-curve](focus-stacking-tone-curve.md). Terms: [alarm, notice, error glossary](../../shared/knowledge/glossary/alarm-notice-error.md).

## How messages are shown

- Message texts in the software are English. Japanese comes from the translation file. Japanese texts below are quoted from it.
- Two ways to report:
  - **Abnormality**: an event-log line on occurrence and on clear, plus dialog, notification and lamp as registered for that abnormality. Each abnormality has a level (Caution or Information; the software spells it "Infomation") and a clear rule (clears automatically, or stays until the operator closes it = manual clear).
  - **Log only**: one event-log line, nothing on screen.
- Abnormalities are shown from the main screen thread. Requests from the worker are queued.
- While the screen is in DishIn mode or ImageCheck mode, only these are deferred until the screen changes: well notifications MSG041101–041128, night restart MSG010001, manual-search switch MSG031000–031009 (not for the DishIn drawer shown). All other abnormalities, including Caution and Information ones, are shown at once.
- A clear removes deferred entries with the same code. It also removes the message from the dialog for every dialog abnormality except "no clear" ones.
- Stage move failures pass a gate: while the shooting worker retries a move, failure reports (including driver alarms) are muted and the last one is kept for ComLog. After the retry the alarm is raised if the last failure was an alarm. Only the Z interlock (MSG041007) bypasses the gate.

## Stage (owner AIIC)

Message ID = `MSG04` + axis (X `02`, Y `03`, Z `04`) + suffix. All stage abnormalities: level Information, dialog, clear automatically, content "Please contact the manufacturer." Texts below are for X; Y and Z have the same texts with their axis.

| ID (X) | Text (EN / JA) | When | Effect |
|---|---|---|---|
| MSG040201 | Unable to connect to the motor driver (X-axis) / モータードライバー(X 軸)に接続できません | COM port cannot be opened; an axis does not answer at start-up | At start-up also the notification "Device connection error" / デバイス接続エラー, and devices are stopped |
| MSG040203 | Not connected to the motor driver (X-axis) / …に接続されていません | A command while the port is closed; the driver cannot be set up at start-up. Y ZHOME reports its own Y message. | Command refused |
| MSG040204 | Failed to communicate with the motor driver (X-axis) / …との通信に失敗しました | A worker move still fails after COM reconnect and motor power cycle | Current schedule skipped. Raised for any failure cause except: last failure was a driver alarm (alarm message instead), Z interlock, origin not set (no retry) |
| MSG040205 | The motor driver (X-axis) operation failed / …の動作が失敗しました | Move, continuous move or stop does not succeed | Command fails. A driver alarm raises only its alarm message. Origin not set raises MSG040207. |
| MSG040206 | Motor driver (X-axis) not found | Driver object missing | Command fails |
| MSG040207 | Home position is not set for the motor driver (X-axis) / …の原点位置が設定されていません | ABSPEN OFF at ZHOME or before an absolute move; start-up origin check | No ZHOME, no move, no worker retry. Start-up continues; with Z not set there is no start-up Z move. |
| MSG040238 | X-axis home operation error / X軸 原点復帰運転異常 | ZHOME timeout or no HOME-END; Z ZHOME inside a Z evacuation when `EvacuateZHome` ≠ 0 | Command fails; if the Z evacuation fails, the X / Y axis does not move |
| MSG041007 | AppCtrl avoid Z-axis collision | Measured Z > 12000 step (3 mm) before an X / Y absolute move or X / Y ZHOME | Level Caution, dialog, clears automatically. Always reported. X / Y not moved. Worker: no retry; ComLog "Motor,Absolute" or "Return To Origin" with this code. |

Other stage rules:

- Start-up Z move to 200 step fails (except Z origin not set): its abnormality (or MSG040404 if none was recorded), ComLog "Motor,Absolute" and an alert with that code, "Device connection error" notification, start-up aborted.
- The "Device connection error" notification is raised on several start-up branches (USB-IO, motor, touch panel, PC board, start-up Z move). It is cleared when incubator communication becomes available. Jog ComLog uses the same code.
- Start-up origin check: ABSPEN unreadable → warning in the debug log, nothing reported. All axes preset → the three "origin not set" messages are cleared.
- Starting-speed write failure: log only; ComLog result code = the communication-failure code of that axis. The next mode change writes again.
- Z target (absolute, incremental or push) outside 0–10000 step: warning in the debug log, command fails, no abnormality. In the shooting worker this leads to retry and then MSG040404. The message name hides the real cause.
- Motor power (owner Khối 3): MSG040816 "Motor driver failed to turn on" / モータードライバーの電源オンに失敗しました and MSG040817 (power off). Level Caution, dialog, manual clear.

### Driver alarm → message

The full alarm list with meanings and suffixes is in [xyz-stage-motor](xyz-stage-motor.md#driver-alarms). Summary:

| Alarm | Suffix → MSG0402xx (X text) | Handling |
|---|---|---|
| 10h | 20 "X-axis pos deviation overestimation" | report → reset |
| 20h / 21h / 22h / 25h | 21 / 22 / 23 / 25 | report → reset |
| 26h / 28h / 2Ah | 26 / 27 / 29 | report → reset |
| 30h Overload | 2A "X-axis overload" / X軸 過負荷 | X / Y: reset → Z evacuation + Z interlock (reports muted except the interlock) → ZHOME at built-in speed (skipped if Z is not ready) → report. Z: reset → ZHOME → report. |
| 31h / 33h | 2B / 2C | report → reset |
| 41h EEPROM error | 2E | report → reset |
| 44h Encoder EEPROM error | 31 "X-axis encoder EEPROM" | report → reset |
| 66h / 67h / 6Dh | 3B / 3C / 3F | report → reset |
| 84h / 85h | 45 / 46 | report → reset |
| F0h | 4D "X-axis CPU abnormality" | report → reset (driver needs a power cycle) |
| 23h, 29h, 34h, 42h, 43h, 45h, 4Ah, 51h, 53h, 60h–64h, 68h, 6Ah, 70h–72h, 81h, 83h, 8Eh | 24, 28, 2D, 2F, 30, 32, 33, 34, 35, 36–3A, 3D, 3E, 40–44, 4C | report → reset |
| 88h, 89h, 8Ah, 8Ch, 8Dh | 47 "X-axis command undefined", 48 "…Execution unavailable because user I/F communication is in progress", 49 "…NV memory is in progress", 4A "X-axis out of range", 4B "X-axis command not allowed" | report → reset |

- 46 alarm codes are mapped, the same list on all three axes.
- Unknown or unreadable code: no message of its own; the alarm is reset on all three axes and the caller raises its "operation failed" message (MSG040205 / 040305 / 040405). See C-37.
- Inference (medium): the "connected" and "not disconnected" messages of each axis are registered, but a search found no place that raises them. Confirm with AIIC / Khối 3.

## AutoSearch (worker AIIC, screens Khối 3)

Event log only unless noted.

| ID | Text (EN / JA) | When | Owner | Effect |
|---|---|---|---|---|
| MSG03022B | Auto search dish detection fail / オートサーチ ディッシュ検知失敗 | Anchor 1 = dish-detect well, and no well found or centring failed | AIIC | Search fails → retry dialog |
| MSG041101–04110A | Abnormal well detection (Drawer-N) / ウェル検出異常通知(CH-N) | Anchor well not found; every failed well (no result or no well found), whatever `Enable_WellDetect-AS` is | AIIC | Log. ComLog "Auto Search Well Detail" of a failed well carries this code. |
| MSG04110B–041114 | Abnormal dish position detection (Drawer-N) / ディッシュ位置異常通知(CH-N) | No longer written per well by AutoSearch. Anchor failures log dish-detection failed or no well found. Time-lapse still uses this message. | AIIC | Log |
| MSG041200 | Image process no image data / 画像データがありません | Empty image for a well; re-capture after centring too dark; empty input to well location | AIIC | Well = no result / no well found |
| MSG04120A | Image process Well adjustment is disabled for both XY and Z axes / 画像処理 XY軸およびZ軸のウェル補正が無効です | `Enable_WellAdjust-XY` = 0 and `-Z` = 0 | AIIC | Written once at AutoSearch start. Each well is then only captured, ComLog "skip" lines follow, and the well is treated as having an embryo (same as the old app). |
| MSG041207 / 208 / 209 | Image process failed due to an OpenCV / Standard / Unexpected exception / 画像処理 OpenCV例外により失敗しました … | Exceptions in detection or centroid steps | AIIC | Well = no result, or search fails |
| MSG031030–031039 | Returned to the base position because it was out of the travel range (DN) / 移動範囲外のため基準位置に戻しました (ドロワーN) | X outside the drawer range (`DrawerPosLimit_X`), once per task | AIIC | Continue; dialog U6 |
| MSG04111F–041128 | Pause release proposal (Drawer-N) / 一時停止解除提案通知(CH-N) | Drawer paused and the reference well is found | AIIC | Notification |
| MSG03022C / 03022D | Auto search execution fail / オートサーチ 実行失敗; Auto search abort error / オートサーチ 中止エラー | Result codes of ComLog "Auto Search,End" | AIIC | — |
| MSG03020D | Dish-in Start error (Started from empty drawer) / ディッシュイン 開始エラー (空ドロワーからの開始) | Camera failure at search start. A re-search start failure raises MSG030210 "Dish-in Start error (Well anomaly)" instead. A drawer with a pending Home cancel is handled as a stop, no error. | Khối 3 | Level Caution, dialog. Task deleted, back to Home. The name does not match the cause. |
| MSG031010–031019 | Well detection failure to manual search (DN) | Switch to Manual search | Khối 3 | Occurrence / clear |
| MSG031020–031029 | Well detection failure to drawer open/close (DN) | Retry with drawer open | Khối 3 | Drawer-open failure → MSG030200 |
| MSG030F70–030F79 | Search process paused (DN) | Search paused | Khối 3 | Occurrence / clear |
| MSG03022A | Dish-in start reserve cancel skip / ディッシュイン 開始予約取消スキップ | Home on the AutoSearch page or the new-shooting page while the drawer has a dish-search task whose search has not started | Khối 3 | Log |
| MSG03010C | Dish-in cancel / ディッシュイン キャンセル | Cancel after the search started; cancel from the Normal screen | Khối 3 | Log |
| MSG030229 | Dish-in start reserve error / ディッシュイン 開始予約エラー | Dish-in start reservation fails (Japanese text now translated) | Khối 3 | — |

- Several wells in view during time-lapse: if another well is in view (centre ≥ 2.5 × radius from the target and enough visible circumference), the result is "no well found" and MSG041101+ is raised. No own message; the reason "Another well is in view" is only in the debug log. In AutoSearch, a second well about as visible as the first makes the target ambiguous; the result is a no-well failure (MSG03022B / MSG041101+). Inference (medium): the mapping to the message was not traced end to end.
- During time-lapse (Khối 3 flow) the same detection results raise abnormalities with notification: well detection MSG041101+, dish position MSG04110B+, embryo confirmation MSG041115+.
- AF inside AutoSearch has no dialog of its own; the well status becomes "no well found".

### AutoSearch dialogs (Khối 3)

| # | Text (EN / JA) | When |
|---|---|---|
| U1 | Auto search failed. / Retry will be executed. / オートサーチが失敗しました。リトライを行います。 | Failure, Anchor Adjust = 0, below the Manual-search threshold |
| U2 | Dish detection failed or configured dish position is incorrect. / Retry will be executed. | Same, Anchor Adjust = 1 |
| U3 | Auto search failed. / Transition to manual search. / オートサーチが失敗しました。… | 3rd failure, or `Enable_WellDetect-AS` = 0 |
| U4 | Dish detection failed or configured dish position is incorrect. / Proceed to manual search the dish. | Anchor search failed |
| U6 | 設定された座標がドロワー%1の移動範囲外です。 (title "Information" / インフォメーション) | Drawer X corrected |
| U7 | Capture the wells again using the updated coordinates and camera settings? / Excluded wells will be re-evaluated by the search result. / 更新した座標とカメラ設定でウェルを再撮影します。撮影除外の設定は解除されます。よろしいですか？ | RESEARCH on the well-position correction screen |
| — | Some wells could not be detected (D%1) / Please check the wells outlined in red. (InformationOK, no MSG ID) | After the search, for wells still failed after retry. Only the drawer number is shown; red frames show the wells. |
| — | The calculated Z position for some wells exceeds the Z-axis travel range. (InformationOK, no MSG ID) | Well-search pages, when an interpolated well is outside 0–10000 step |

Retry count: failure 1 → retry, failure 2 → retry, failure 3 → U3 Manual search. Manual search is chosen at once when `Enable_WellDetect-AS` is off. The basic design says "2nd failure → Manual search" (see C-13).

## Autofocus and image processing (owner AIIC)

Event log only (target 画像処理, content "Please contact the manufacturer.") unless noted.

| ID | Text (EN / JA) | When | Effect |
|---|---|---|---|
| MSG041206 | Image process Autofocus setting failed / 画像処理 オートフォーカス設定に失敗しました | Slices or pitch ≤ 0; AF Z speed ≤ 0; fewer than 3 slices left inside the Z axis (0–2500 µm) after slices outside are dropped (dropping is a warning only); embryo-AF pitch ≤ 0 (`AutoFocus3Peaks-Thickness`) | AF fails |
| MSG041202 | Image process processing failed | Move to the start Z failed; continuous Z run could not start; no measured Z for the scan | AF fails |
| MSG040102 | Camera not found / カメラが見つかりません | No stage or camera available for AF | AF fails |
| MSG041200 | Image process no image data | Fresh-frame timeout (2000 ms); empty frame in the scan; empty focus curve | AF fails |
| MSG041203 | Image process autofocus failed / 画像処理 オートフォーカスに失敗しました | Focus curve all ≤ 1e-12, or fitted peak outside the stack | Fail, or integer peak used |
| MSG041207 / 208 / 209 | OpenCV / Standard / Unexpected exception | Exceptions during AF; AI embryo detection; well-or-embryo detection | AF fails (search capture marked failed); AI → well only; well-or-embryo → no result. Exceptions inside the embryo-AF score functions are debug log only and fall back to Laplacian. The parallel focus-score helper logs MSG041209 for all three kinds. |
| MSG04120B | Embryo detection AI model file not found. Switched to conventional embryo detection | `DetectMethod = 2` and the model file is missing at INI load | Log only; tangential method used |
| MSG04120C | Embryo detection AI runtime (onnxruntime.dll) could not be loaded. Switched to conventional embryo detection | ONNX Runtime cannot be loaded | Same |
| MSG04120D | Embryo detection AI model could not be loaded. Switched to conventional embryo detection | Model cannot be loaded | Same |
| MSG030216 | Search reference position AF execution error / サーチ基準位置 AF 実行エラー | Any failure of the manual [AF] button, including XY / Z moves | Level Caution, dialog, clears automatically. No position or image sent to the screen. After a failed embryo AF the stage stays at the scan-window centre. |

- MSG04120B–D have no Japanese translation (see C-67).
- ComLog "Just Focus Parameter Error" is written only in dish-search tasks, module "Auto Search Well Detail". Manual AF writes no AF ComLog lines.

## Focus stacking (algorithm AIIC, worker Khối 3)

- MSG041204 "Image process depth synthesis failed" / 画像処理 深度合成に失敗しました. Registered as level Information with dialog, but raised log only, so no dialog (see C-63). The folder still moves to `_T` for NAS.
- MSG041201, 041202, 041205 (image size, processing failed, timeout) and MSG041203 are registered for stacking but never raised on this path.

## Manual control session (stage AIIC, screens Khối 3)

| Action failed | Message |
|---|---|
| Get position | MSG03021B |
| Mechanical origin | MSG03021C |
| Soft origin | MSG03021D |
| Relative move | MSG03021F |
| Camera off at reference position | MSG030206 |
| Camera / light / live / gain / exposure | MSG030220–030223 (camera power, camera communication, light power, live camera) |
| Prepare camera | Camera power-on error (MSG040810), camera communication failed (MSG040107), light power-on error |
| Light on / off outside the maintenance session | Light power-on / power-off error |

- Jog start / step / stop and absolute moves are reported by the screen, not the worker: jog on error, jog off error or execution error of that mode (with the loading indicator turned off).
- Motor preparation for manual control writes one alert per abnormality.
- Camera power-off failure raises the camera power-off error (MSG040811); it clears when power-off succeeds.
- Well-search pages (factory, maintenance, user): a drawer error raises the drawer-open error MSG030200.

## Drawer open / close (Auto Loading) error codes (Khối 3)

Drawer open / close failures carry an error code, written in the ComLog "Auto Loading" row.

| Code | Message reused | Cause |
|---|---|---|
| 0x00041001 | MSG041001 "AppCtrl memory allocation failure" | Request not accepted: bad drawer number, operation running, monitor I/O not available |
| 0x00041002 | MSG041002 "AppCtrl control busy" | Controller never becomes Ready |
| 0x00041006 | MSG041006 "AppCtrl timeout" | Busy signal change not seen in time, including the synchronous-wait limit |
| 0x00040603 | MSG040603 "USB-IO not connected" | USB-I/O never opened (start-up failure) or monitor stopped |
| 0x00040604 | MSG040604 "USB-IO com failed" | Read / write to USB-I/O failed, including disconnect while running |

- A request while not connected fails at once. Opened before → 0x00040604; never opened → 0x00040603.
- The reused message texts do not describe the cause. Mapping as in the software comments, not confirmed against the ComLog specification.

## CSV export messages (Khối 3)

- "No temperature log data to export.", "No gas log data to export.", "No event log data to export.": error dialog (title "Error"), no CSV file created. Japanese translated.
- "… CSV output failed." for temperature, gas, event and window logs.
- Coordinate CSV import: "Import failed / Unable to open the CSV file." / 「インポートに失敗しました。CSVファイルを開けませんでした。」

## Camera and light (Khối 3, pointer only)

- MSG040105 "Camera not connect": manual clear. On clear, any shown manual-clear dialog is closed.
- MSG040107 "Camera communication failed" after connect retries: level Information, dialog, manual clear (see C-120). MSG040104 "Camera not connected": manual clear; also written log only once when a snapshot is requested while the camera stream is invalid, until the next successful connect.
- Camera ComLog: "ID Failure" (MSG040102 code), "Connect Failure" MSG040106 for GigE link speed < 1000 (text "Camera different", see C-67), "Create Failure" (MSG041001 code), disconnect failure MSG040101. ComLog event text for disconnect is "Disconnect Failure" (all modules).
- Camera abnormalities: MSG040100–04010A.
- Light off after a brightness NG → per-drawer "camera not lighting" (MSG041132+) and MSG041100: clear automatically. A time-lapse shot that returns no image raises the camera error instead; only a dark image raises the light error. In takt (continuous-Z) capture: "Camera not connect" (MSG040105) when there is no image or the valid images are bright enough; "camera not lighting" only for a real dark result. A light error clears the camera error. AIIC provides only the brightness check.
- Capture with light: default timeout 1000 ms. An empty image gives MSG041200 in AutoSearch.
- Touch panel reconnect failure after power cycle: MSG03010A "Touch panel communication error", level Caution, dialog + notification, clears automatically. Touch panel handle release failure: one log-only MSG040502 ("Touch panel not disconnect").
- Notification text "Please replace consumables and grease" exists but is never shown.

## Incubator and monitor (Khối 3, pointer only)

- MSG040822 "System monitoring error (WDT)" (target 培養 A): notification only, level Information, manual clear. The main window shows its own dialog: title / content = the message, one **UPDATE** button (maintenance passcode check, then the software update page). Shown once per session at the first watchdog error; not while a software update needs the update page; deferred in DishIn / ImageCheck mode. Start-up only clears a leftover error.
- MSG04086C "Controller-A communication error" (Caution, dialog + notification, clears automatically): on the change to abnormal (CDBUS2 down or beacon stopped while Incubator A is connected), one ComLog line, then raised every check cycle until normal, then cleared. The event log is written once until it clears. A dialog closed while the error lasts comes back the next cycle.
- MSG03010B "Controller-A communication abnormality": level Information.
- MSG04086D "Controller-B communication error" (target 培養 A): Caution, dialog, manual clear; raised from the Incubator B status.
- ADC reset: gas = channel 1, temperature = channel 2. DAC reset error checked from DAC channel 1.
- Pressure (O2 sensor) read failure on the maintenance / factory monitor has its own signal; the read-error notice is allowed again on each page change.
- Chamber hardware over-temperature: MSG04089B / C / D "Chamber N Hardware over temp" (target 培養 A, Caution). The 28 hardware over-temperature and temperature-sensor abnormalities (Drawer 1–10, Chamber 1–3, stage box) are manual clear.
- O2 sensor error: blinking and the O2 concentration-alarm clear follow the error after the delay time, not the raw sensor bit. Monitor O2 blink only on HW Ver1.
- Incubator A link and power abnormalities are manual clear: MSG040802, MSG040803, MSG040810 / 811, MSG040816 / 817, MSG04086D. Inference (medium): they stay on screen until the operator closes the dialog; lamp and buzzer follow the clear.
- Buzzer on the PC: when Incubator A cannot be reached (driver not connected, CDBUS2 not communicable, beacon stopped, reset in progress) or the buzzer command fails, the PC plays `C:/ProgramData/Astec/TL-4/Sound/Alarm.wav`. Lamp and buzzer are sent again when communication returns. ComLog "PC,Set Buzzer,<1/0>,<ctrl>".
- Monitor status notification (Information) "Unable to retrieve status (Temperature / CO2 / O2)" while factory / user monitor data cannot be read.
- Board PC over-temperature: the threshold applies to the maximum of CPU, chipset and system temperature; the log names the sensor.

## ComLog notes

- ComLog values are fixed ("do not change").
- Rows include `Receive Message`, `Cancel Schedule`, `DishCheck Schedule` Start / Abort, `Timelapse Schedule,Start` on restart. AutoSearch `Start` is held until Dish Detect ends. The maintenance manual-control session logs motor preparation and camera-parameter results.

## Open points

- The stage communication-failure message (MSG040204 / 040304 / 040404) hides the real cause (out-of-range target, read error). The alarm case is solved (the alarm message is raised instead). See C-38.
- MSG041204 depth synthesis failure is log only although registered with a dialog. Confirm intent with Khối 3 (see C-63).
- MSG040106 "Camera different" is reused for low GigE link speed; MSG04120B–D have no Japanese translation (see C-67).
- Some stage abnormalities (connected, not disconnected) are registered but never raised. Confirm with AIIC / Khối 3.
- Drawer Auto Loading error codes reuse message texts that do not describe the cause. Confirm against the ComLog specification.

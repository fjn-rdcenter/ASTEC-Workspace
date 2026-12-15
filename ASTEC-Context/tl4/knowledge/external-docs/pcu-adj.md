---
type: reference
owner: quan-nm2
updated: 2026-12-15
sources: [doc:PCU-ADJ]
authority: customer-old-design
---
# PCU-ADJ — TL-4 PCユニット 調整手順書 (PC unit adjustment procedure, provisional)

Old design (Pulstec / ASTEC customer document), information only: the delivered TL4 software wins. Differences with the software are listed in [design-vs-software](../design-vs-software.md).
## Scope
Procedure for setting up a mass-produced **TL-4 PC unit** (the device PC, Windows 10 IoT-style image with UWF write filter): HDD is duplicated from a master HDD, so the listed items must be re-set per unit; results go into the checklist 『PCユニット 調整手順チェックシート』 (not in this folder). Readers = people who know normal Windows operation (PCU-ADJ - 1.1). Items marked "※設定値の確認作業のみ" are check-only; 2.3 / 2.40 (control-panel lock) "※必要なし"; 2.30 (device restart task) "不要" because the spec dropped device restart.

## Section map
| § (TOC) | Title | What it holds |
|---|---|---|
| 2.1–2.2 | Before start / ライトフィルター (UWF) 無効化 | master-copy logic; UWF must be off for all settings; batch files `Uwf_Disable.bat`, `Uwf_GetConfig.bat` (check filter state = off) |
| 2.3–2.5 | Control panel lock off, clock, power options | time zone UTC+09:00 (Osaka/Sapporo/Tokyo), time within ±5 s of JST; power plan values below |
| 2.6–2.8 | Windows activation, prefetch off, UWF batch copy | digital licence check with LAN; SysMain disabled; `EnablePrefetcher=0`, `EnableSuperfetch=0`; UWF folder copied to desktop |
| 2.9–2.10 | TEMP folder, task bar | `D:\Windows\TEMP` for TEMP/TMP; task bar auto-hide on |
| 2.11–2.12 | Overlay warning threshold, UWF settings | thresholds, exclusions (3 batch files), `Uwf_Enable.bat` |
| 2.13–2.16 | Windows updates, ports, Windows Search, RegIdleBackup | required KB `KB5046613`, `KB5045936`; inbound port block list; Windows Search disabled; RegIdleBackup task disabled |
| 2.17–2.19 | Event log location, Defender off check, password no-expiry | logs moved to `D:\Winevt\Logs\*.evtx` (Application, Security, Setup, ...) |
| 2.20–2.25 | AppLocker (none), group policy, network batch, NAS, network profile, Sticky Keys | SMB "always sign" = enabled; "insecure guest logon" = enabled (NAS); unidentified network = Private; `IPAddrChange.bat` has an admin-password prompt |
| 2.26 | Intel Arc Control | driver auto-update "never", data collection off, notifications off (admin and user account) |
| 2.27 | TL-4 app copy | `C:\Astec\TL-4` and `C:\ProgramData\Astec` from the mass-production USB set |
| 2.28–2.30 | Task Scheduler (overlay warning, watchdog start, device restart) | task table below |
| 2.31–2.33 | File dialog position, dummy NAS, program version check | dummy NAS folder; list of 17 files whose file version is recorded |
| 2.34–2.37 | Motor driver COM number, USB-IO (FT_Prog), motor driver config file send (MEXE02), driver switches | see "Device setup" |
| 2.38 | INI file check | `TL-4.ini`, `DeviceControl.ini`, `ImageProcessing.ini` values (screenshots) |
| 2.39 | Camera address | camera NIC / GigE settings |
| (after 2.39) | Windows items, touch-panel monitor | shortcuts, notifications off; dual monitor + touch calibration (headings not numbered in the TOC) |
| 2.40–2.42 | Control panel lock on, UWF enable, overlay warning check | final steps and the overlay test |

## Key facts (all old design, PCU-ADJ rev 初版, 2024)
- **Accounts**: one administrator account and one standard user account (auto sign-in on boot); names and passwords `[MASKED]`.
- **Power options** (2.5): disk off = 0; USB selective suspend = disabled; display off = never; power button = shutdown.
- **UWF** (2.2, 2.11, 2.12, 2.42): filter off during setup, on at the end; overlay warning threshold **800 MB**, critical **900 MB**; exclusions added by three batch files (TL-4 folders, Windows Defender, network-settings registry).
- **Task Scheduler** (2.28, 2.29), folder `\Astec\TL-4`:
  | Task | Trigger | Action |
  |---|---|---|
  | `OverlayWarning` | event log System, source `uwfvol`, event ID 1 | `WndMessenger.exe /APP` |
  | `OverlayReboot` | System / `uwfvol` / ID 2 | `shutdown /r /t 600` |
  | `OverlayError` | System / `uwfvol` / ID 2 | `WndMessenger.exe /WIN` |
  | `AppStartup` | at logon | `Pwatchdog.exe` |
- **Overlay test** (2.42): copy a 650 MB file (message "Windows reboot at night" appears in the TL-4 bottom bar at the 800 MB threshold), set the Windows clock to 03:00 via TL-4 MENU > Time settings (reboot happens), copy a 300 MB file (900 MB threshold → "サインアウトしようとしています" message, reboot), files on the desktop are gone after reboot.
- **Dummy NAS** (2.32): create `D:\DummyNas\CCM-CHRONOS`, then TL-4 maintenance mode (long-press MENU) > `Other settings` > `Image save folder` = `D:\DummyNas\CCM-CHRONOS\`.
- **Maintenance mode** (2.31, 2.32): MENU button long press; `Export` opens a file dialog (drag it to the right screen once).
- **Program version check** (2.33): record file versions of , `FirmwareUpdate_MD_VC141_v3_4_Sentech.dll`, `ftd2xx.dll`, `GCBase_MD_VC141_v3_4_Sentech.dll`, `GenApi_MD_VC141_v3_4_Sentech.dll`, `IncubatorA.dll`, `Log_MD_VC141_v3_4_Sentech.dll`, `log4cpp_MD_VC141_v3_4_Sentech.dll`, `MathParser_MD_VC141_v3_4_Sentech.dll`, `NodeMapData_MD_VC141_v3_4_Sentech.dll`, `NoritakeTP.dll`, `opencv_world470.dll`, `Pwatchdog.exe`, `StApi_TL_MD_VC141_v1_2.dll`, `TL-4.exe`, `WndMessenger.exe`, `XmlParser_MD_VC141_v3_4_Sentech.dll`.
- **Inbound ports to be blocked** (2.14, audit only): ftp 20/21, ssh 22, telnet 23, smtp 25, 67, 70, 79, http 80, pop3 110, 111, netbios 137–139, imap 143, https 443, 465, 512–513, 520, 587, 993, 995, 1080, nfs 2049, 4000, x11 6000–6063, 7070, 8080, 26000, 27910.

### Device setup
- **Motor driver COM** (2.34): read COM number in Device Manager, set `COM-Number=` in `C:\ProgramData\Astec\TL-4\DeviceControl.ini`.
- **USB-IO** (2.35): connect PC to board connector `CN104`; FTDI : USB Config Descriptor = Self Powered; Serial Number auto-generate off and value `TL4_IO`; Port A–D = D2XX Direct; program EEPROM.
- **Motor drivers** (2.36, 2.37): Oriental Motor `MEXE02`; three axes in order Z → Y → X; per-axis config files (`Z/Y/X_20230713.mxex`, and newer `Z/Y/X_axis.mxex` from a 2025-01-28 folder; location is a file server, host `[MASKED]`); Z axis: home-return run (bottom plate = mechanical stopper), teach "検出位置" = 200 step; X/Y: no stopper, set origin by hand (FREE:ON, move, FREE:OFF, 位置プリセット; "最小移動量" 125 for the camera-unit X origin). Driver rotary switch (unit number) Z = 3, Y = 2, X = 1; termination resistor ON for Z only; function switches left at shipping state (No.1 OFF, No.2 ON, No.3 ON, No.4 OFF).
- **Camera** (2.39): board-PC LAN connector (left, mounting direction reversed) = camera side; NIC adapter name `Intel(R) Ethernet Connection (11) I219-LM`; static IPv4 for the camera NIC and a fixed persistent IP for the camera (values `[MASKED]`, same /24 subnet); Sentech `StViewer_x64`: Visibility = Guru, GigE Version, DHCP = False, Persistent IP = True; `StNIC Config_x64`: StGigE Driver on, **Jumbo Packet 9014**, Receive Buffers 2048, Transmit Buffers 2048.
- **Touch panel / monitors**: batch "ID0098_Auto calibration OFF_ver2" run with one monitor connected at a time; left monitor = main desktop (monitor "2"), right = extended ("3"); monitor "1" disconnected; tablet-PC setup for touch on each monitor. Touch module = Noritake (see `GT1PASS.md`; Inference: same product family as `NoritakeTP.dll`).

### INI values the procedure expects (2.38, screenshots, old design)
- `TL-4.ini`: `[PARAM] ShortenTaktTime=1`; `[CAMERA] Gain=0, Exposure=5000, Sharpness=0, MarkE-Gain=0, MarkE-Exposure=5000, MarkE-Sharpness=0, FrameRate=22`.
- `DeviceControl.ini`: `[Camera] DeviceID=, DevInsPath=, EthernetAdapterName=` (empty); `[Motor] SlaveAddress-X=1, -Y=2, -Z=3, COM-Number=3, COM-DevInsPath=`.

## Open points
- ⚠️ Edition: revision table 初版 2024/1/15 vs cover 初版 2024.12.13 vs back page 2024.1.16; document number `xxxxxxx` is a placeholder (暫定版); file/folder dated 2026-05-11.
- Not read: screenshot-only content (Task Scheduler screens, Device Manager, MEXE02 and FT_Prog screens, checklist file, 『TL-4本体 初期設定手順書.xlsx』 referenced in 2.30). Only INI screenshots (2.38) were viewed.

## Conflicts listed in design-vs-software

Differences recorded in [design-vs-software.md](../design-vs-software.md) that involve this document and are not discussed above:

- C-50: `[JustFocus]BrightnessDifference`, `FittingDataSize`)
- C-51: Installer / procedure INI values vs code defaults
- C-54: OpenCV version
- C-56: Install folder

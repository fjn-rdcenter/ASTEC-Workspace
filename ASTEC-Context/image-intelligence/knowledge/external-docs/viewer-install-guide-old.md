---
type: how-to
owner: quan-nm2
updated: 2026-12-15
sources: [doc:VW-INSTALL#l.1-180, doc:DEV-PC#1]
authority: not stated
---
# VW-INSTALL: Viewer build-machine setup, old procedure (Install_guide)

❌ **Old procedure.** A plain-text note in Vietnamese with Japanese UI terms (`Install_guide.txt`, no date, version or author, received 2026-11-18). It sets up a PC to build the Viewer of the Qt 5.10.1 / OpenCV 3.4.7 / Visual Studio 2015 generation, when the Viewer was still called "LinKID image analyzer". Reference form: `(VW-INSTALL - l.<n>)`.

**What replaces it**: no newer setup guide for the Viewer build machine is known. The current tool and library list of the Viewer is [DEV-PC (1)](../../../shared/knowledge/external-docs/dev-pc-config.md), and the delivered Viewer build configuration in the Viewer code repository wins over this note. The differences are listed [below](#differences-with-the-delivered-viewer).

## Steps in the order written

| # | Step | Facts as written | Ref |
|---|---|---|---|
| 1 | Visual Studio Code | Install it to add Markdown notes | l.3-4 |
| 2 | Visual Studio Professional 2015 with Update 3 | Install the Windows SDK and CDB (Console Debugger) at install time. If missed, add them via Settings → Repair. Selected: Visual C++ (common tools for VC++ 2015; MFC "probably unused"; Windows XP support "probably unused"); Windows / Web development (Web Developer Tools "probably unused"; universal Windows app tools with Windows 10 SDK 10.0.10586 and 10.0.10240). The VS IDE itself is not used: open "VS2015 x64 Native Tools CommandPrompt" and check `cl` and `nmake -?` | l.9-27 |
| 3 | CDB | Debugger from the Windows SDK. Check that `cdb.exe` exists in `C:\Program Files(x86)\Windows Kits\10\Debuggers\x86\` and `...\x64\` | l.29-38 |
| 4 | Git for Windows | `Git-2.31.1-64-bit.exe`, default options | l.41-46 |
| 5 | TortoiseGit | 2.12.0 64-bit + Japanese language pack. User name and mail = employee number and company mail (values not copied) | l.48-54 |
| 6 | SourceTree | Atlassian account required | l.56-60 |
| 7 | Qt 5.10.1 | `qt-enterprise-windows-x86-5.10.1.exe` (release 13.02.2018). Qt account needed. The installer is also in the shared folder 「開発環境ファイル」. Items: MSVC 2015 32-bit and 64-bit, Sources, Qt Charts, Qt Data Visualization, Qt Virtual Keyboard, Qt WebEngine, Qt Network Authorization, Qt Remote Objects (TP), Qt WebGL Streaming Plugin (TP), Qt Script (Deprecated), Qt Quick Compiler. Tools: Qt Creator 4.5.1 (+ CDB Debugger), MinGW 5.3.0, Strawberry Perl 5.22.1.3 | l.63-91 |
| 8 | OpenCV 3.4.7 | `opencv-3.4.7-vc14_vc15.exe` from the GitHub release 3.4.7. Move the folder to `c:\local` and rename it `opencv3.4.7`. Libraries in `C:\local\opencv3.4.7\build\x64\vc14\lib\`. PATH `c:\local\opencv3.4.7\build\x64\vc14\bin;` and `C:\local\opencv3.4.7\build\include;` | l.94-110 |
| 9 | Library layout | Copy the folders `QtXlsxWriter-master` and `quazip-master` from the shared build folder (`public\build` on an internal server, address masked) into `c:\Qt\`. Copy `openh264-1.8.0-win64.dll` (from the video-related folder) into `c:\local\openh264` | l.114-121 |
| 10 | Clone | Repository of the fertilized-egg analysis software (受精卵解析ソフト), `LinKIDimageanalyzerv140.git`, in the shared folder `\受精卵解析\` (ask for access first) | l.123-129 |
| 11 | Qt Creator kit | New project → Qt console application "test" → kit "Desktop Qt 5.10.1 MSVC2015 64 bit" → Manage → set the auto-detected kit as default. Compiler C and C++: Microsoft Visual C++ Compiler 14.0 (amd64). Debugger: CDB, auto-detected at `C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\cdb.exe` | l.134-150 |
| 12 | PATH (for Qt) | `C:\Qt\quazip-master\quazip\x64\bin`, `C:\Qt\QtXlsxWriter-master\bin`, `c:\local\openh264`, `c:\local\opencv3.4.7\build\x64\vc14\bin`, `C:\local\opencv3.4.7\build\include` (also given as one `;`-joined line, l.165) | l.152-166 |
| 13 | Settings files | Create the folder `AppData\Roaming\LinKID\image analyzer` of the user (the user-name example is not copied). Copy 2 files from the shared folder 「開発環境ファイル\設定ファイル」 into it: **`image analyzer_global.ini`** and **`image analyzer_report.xlsx`** | l.168-176 |

The last heading, "Giải thích cơ cấu truyền tin Signal/Slot" (l.180), is empty in the file.

## Differences with the delivered Viewer

| Item | This note | Delivered Viewer (December 2026) |
|---|---|---|
| Settings folder | `AppData\Roaming\LinKID\image analyzer` | `%APPDATA%/Astec/image analyzer/`, settings files `image analyzer_<name>.ini` ([investigate-cross-system-issue.md](../../../shared/knowledge/howto/investigate-cross-system-issue.md)) |
| MFC | "probably unused" | Needed: the Viewer links MFC for its binary log readers, so install the MFC component of VS2015 |
| Other libraries | AWS SDK, PEncrypt, FFmpeg, PostgreSQL client library not mentioned | Needed by the current build. DEV-PC (1) lists AWS SDK for C++ v1.11.485 and PEncrypt.dll |
| OpenCV | 3.4.7 | 3.4.7, same folder layout. DEV-PC (1) also lists 3.1.0 (open there) |
| QtXlsxWriter / QuaZIP | `C:\Qt\QtXlsxWriter-master`, `C:\Qt\quazip-master\quazip\x64` | Same |
| Compiler | VS2015, MSVC 14.0 amd64 | Same generation (vc14) |
| Repository | `LinKIDimageanalyzerv140.git` | A later repository generation of the Viewer |

## Open points

1. The Signal/Slot section is empty (l.180).
2. The exact Qt and compiler of the release build are not confirmed by build artefacts. This note gives Qt 5.10.1 / VS2015, as does DEV-PC (1).
3. Inference (medium): "LinKID image analyzer" (l.126, l.172) is an earlier name of the Viewer now shown as "Astec Image Intelligence". Basis: the same purpose and the legacy installer target `LinKID`.

---
type: reference
owner: quan-nm2
updated: 2026-12-15
sources: [doc:ENV-SETUP]
authority: not stated
---
# ENV-SETUP — VN_TL-4_TimeLapseの環境構築手順 (development environment setup)

Author not stated. Information only: the delivered TL4 software wins.
> ❌ OLD document. Decision 2026-11-03 (user): GitHub Copilot and the "Clazy AI Tool" hook are NOT used; the environment-setup document is old. Do not set up or recommend Copilot.
- Credentials in this file are never copied: `[MASKED]` (see Policy)

## Scope
Step-by-step setup of a Windows developer PC for `TL-4_TimeLapse`: Qt 6.10.2 (online installer), Visual Studio 2022 + CDB debugger, Qt Creator kit, UTF-8 editor settings, GitHub Copilot inside Qt Creator, OpenCV / SentechSDK libraries, and running the source. Most details are in screenshots; cell text gives only the key instructions.

## Section map
| Sheet | Content | Ref |
|---|---|---|
| Qt 6.10.2 | Installer `qt-online-installer-windows-x64-4.10.0.exe` from share `T:\AST\PJ-AST-202601-0001 (Labo)\99_Others\TL-4_TimeLapse_SOFT\Qt_6.10.2_Comunity\`; Qt account required; wizard (login, license, start-menu folder) in 12 screenshots | Qt 6.10.2 A1-C2, B4, K26, K49 |
| Debugger | `VisualStudioSetup.exe` (same share) → VS2022; Qt Maintenance Tool → components; Qt Creator Debuggers / Kits; configure project | Debugger A1-N264 |
| UTF-8 | Qt Creator `Edit -> Preferences` → Text Editor > Behavior > File Encodings (screenshot only) | UTF-8 A1, img B3 |
| CopilotForQt | Node.js + Neovim + `copilot.vim`, proxy env, Qt Creator Copilot plugin (§ Copilot) | CopilotForQt B3-B607 |
| Library | OpenCV 4.12.0, SentechSDK v1.2.2 | Library A2-C8 |
| Run source | 2 screenshots only: Qt Creator project tree + Run button; app home screen "CCM-CHRONOS" (2 monitors) | Run source img B3, B32 |

## Key facts — Qt / compiler / debugger
- Register a Qt account before installing (personal mail preferred, company mail may block the verify mail) (ENV-SETUP - Qt 6.10.2 B4); enter it in the installer login step (K26) — values not in the sheet.
- If drive C has < 20 GB free install Qt to another drive (Qt 6.10.2 K49); for VS2022, if C < 40 GB change `[Installation Location]` > Product / Shared components, tools and SDKs (Debugger N11).
- VS2022 install: `Cài đặt VS2022` (Debugger B4); selected workloads shown only in screenshots (img B12, N12, Y12).
- Qt components via Qt Creator `Tool > Qt Maintenance Tool > Start Maintenance Tool` (Debugger C35): Qt 6.10.2 → **MSVC 2022 64-bit** (screenshot C77); in Additional Libraries tick **Qt Serial Port** (V80); Windows SDK license accepted in the same run (screenshot M97); install location `C:/Qt` (screenshot V117).
- Debuggers tab: add CDB at `C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\cdb.exe` (Debugger B196).
- Kit (screenshot K215): Name `MSVC 2022`; Compiler `Visual Studio Professional 2022 17.14.37012.4 (amd64)`; Debugger `CDB`; Qt version `Qt 6.10.2 MSVC2022 64bit`; CMake Tool `CMake 3.30.5 (Qt) (Default)`; generator Ninja.
- Select the kit → `Configure Project` (Debugger B232); on success the source tree appears; processing source is in `TL-4_TimeLapse` (Debugger N263-N264).
- Encoding (screenshot UTF-8 B3): Default encoding `UTF-8`, UTF-8 BOM `Keep If Already Present`, line endings `Windows (CRLF)`.

## Key facts — libraries
- OpenCV: copy the folder `opencv4.12.0` from `T:\AST\PJ-AST-202601-0001 (Labo)\99_Others\TL-4_TimeLapse_SOFT\opencv4.12.0` into `C:\local\` (ENV-SETUP - Library B3-C4). The delivered TL4 build expects OpenCV 4.12 in `C:/local/opencv4.12.0/build`.
- SentechSDK: install from `…\TL-4_TimeLapse_SOFT\STC-BCS500POE\SentechSDK(v1.2.2).zip\SentechSDK(v1.2.2)` (Library B7-C8). The camera model folder name is `STC-BCS500POE`. The TL4 source also bundles SentechSDK (StApi v1.2).
- Qt version differs between sources: this sheet 6.10.2, the DEV-PC list 6.9.3 with Qt Creator 17.0.2 ([dev-pc-config.md](../../../shared/knowledge/external-docs/dev-pc-config.md)), the build machine 6.9.1. Open: [design-vs-software.md](../design-vs-software.md) C-55.

## Copilot (sheet CopilotForQt) — ❌ NOT USED (user decision 2026-11-03, AI-Policy P8)
- Tool: **GitHub Copilot** (`copilot.vim`, `https://github.com/github/copilot.vim.git`, or the copy in share `…\TL-4_TimeLapse_SOFT\CopilotForQt`) (CopilotForQt C1, B45).
- Steps: 1 install `node-v24.5.0-x64.msi`, `nvim-win64.msi` (B3-B25); 3 `mkdir "%USERPROFILE%\AppData\Local\nvim\pack\github\start"` (B48-B49); 4 unzip, rename `copilot.vim-release` → `copilot.vim` (B68-B69); 5 copy `init.vim` to `%USERPROFILE%\AppData\Local\nvim` (B84); 5.1 put the user's own PC login into `init.vim` (proxy auth; URL-encode special chars) (B100-B109) `[MASKED]`; 5.2 set `NODE_EXTRA_CA_CERTS` to the company SSL certificate `.pem` (B134).
- 6 Qt Creator `Tool > External > Configure > Environment > System`: `HTTP_PROXY` / `HTTPS_PROXY` = company proxy with user login `[MASKED]`, `NO_PROXY=localhost,127.0.0.1`, `NODE_EXTRA_CA_CERTS=<path to company .pem>` (path contains a user name `[MASKED]`) (B215-B221).
- 7 Neovim `:Copilot setup` → sign in with a GitHub account + device code; `:Copilot status` = `ready` (B282-B434).
- 8 Qt Creator 17: `Help > About Plugin` → enable Copilot (B482-B483); `Tool -> External -> Configure -> Copilot`: Enable Copilot, Node.js path = `node.exe`, path to `language-service.js` in `\copilot-language-server\dist`, Auto request, Reject unauthorized, Apply (B534-B541).
- Use: Qt logs in to GitHub Copilot ("Sign out XXX" = OK); write a comment in a `.cpp` file (e.g. `// Function to calculate factorial`), Copilot sends it to its server and returns hint text, Tab accepts; status in `General Messages` (B603-B607).

## Parameters
| Name | Value | Ref |
|---|---|---|
| Qt | 6.10.2, MSVC 2022 64-bit, + Qt Serial Port; install `C:/Qt` | Qt 6.10.2 C1; Debugger C77, V80, V117 |
| Qt online installer | 4.10.0 | Qt 6.10.2 C2 |
| Compiler | VS Professional 2022 17.14.37012.4 (amd64) | Debugger img K215 |
| Debugger | CDB, Windows Kits 10 x64 | Debugger B196 |
| CMake / generator | 3.30.5 (Qt) / Ninja | Debugger img K215 |
| Qt Creator | 17 | CopilotForQt B482 |
| OpenCV | 4.12.0 → `C:\local\` | Library B3 |
| SentechSDK | v1.2.2 | Library C8 |
| Node.js | v24.5.0 x64 | CopilotForQt B5 |
| Free disk | Qt ≥ 20 GB, VS ≥ 40 GB on C (else other drive) | Qt 6.10.2 K49; Debugger N11 |

## Open points
- ⚠️ No step for MFC (`mfc140u`), WiX v4, Windows libs or other repo SDKs (IncubatorA, aaeonEAPI, ftd2xx, PEncrypt) — Inference: they come with the repo `Libraries/` and VS workloads (screenshots only).
- ⚠️ "Run source" has no text: run config, `C:\ProgramData\Astec\TL-4` INI files and `[Debug] Stub-*` settings for a PC without devices are not described (old procedure: `SETUP-LEGACY.md` §SETUP-OLD).

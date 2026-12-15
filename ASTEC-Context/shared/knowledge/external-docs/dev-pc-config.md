---
type: reference
owner: quan-nm2
updated: 2026-12-15
sources: [doc:DEV-PC#1-5]
authority: not stated
---
# DEV-PC: development PC configuration per product (Cấu hình máy lập trình)

One PDF with Japanese item labels, no date and no author in the text (received 2026-11-18). It lists the developer PC of five ASTEC products: OS, CPU, RAM, GPU, language, framework, IDE, installer tool, runtime and libraries, with versions exactly as written. Reference form: `(DEV-PC - (n))`, n = product 1 to 5.

Information only: where the delivered software or a newer setup document gives another version, record the difference (see [Conflicts](#conflicts)). Do not merge the versions silently.

OS of every product: **Windows 10 Pro 64bit, Japanese edition**. Developer PC of (1), (3), (4), (5): Intel Core i5-13500 (13th gen, 20 CPUs), RAM 16GB.

## (1) Astec Image Intelligence / Transfer (Viewer, Transfer)

| Item | Value |
|---|---|
| Language / framework | C++, Qt 5.10.1 |
| IDE | Qt Creator 4.5.1 Enterprise |
| Installer tool | Microsoft Visual Studio 2015 Installer Projects |
| Runtime / SDK | Microsoft Visual C++ 2015 Redistributable (x64); Windows SDK for Windows 10 (10.0.26100.1742); Windows debugger |
| Libraries | OpenCV 3.4.7 and OpenCV 3.1.0 (both listed); QtXlsxWriter; QuaZIP; OpenH264 (`openh264-1.8.0-win64.dll`); AWS SDK for C++ v1.11.485; PEncrypt.dll |
| PATH | `C:\Qt\quazip-master\quazip\x64\bin`, `C:\Qt\QtXlsxWriter-master\bin`, `C:\local\openh264`, `C:\local\opencv3.4.7\build\x64\vc14\bin`, `C:\local\opencv3.4.7\build\include` |

The old Viewer build-machine guide uses OpenCV 3.4.7 only: [viewer-install-guide-old.md](../../../image-intelligence/knowledge/external-docs/viewer-install-guide-old.md).

## (2) Astec Image Intelligence Engine

| Item | Value |
|---|---|
| Development PC | Intel Core i5-13500, RAM 16GB |
| Test PC | Intel Core i7-7700 3.60GHz, RAM 32GB, GPU NVIDIA GeForce RTX 2080 |
| IDE | Visual Studio Professional 2015 (C++); PyCharm (debugging the Python adapter) |
| Engine-side library | The native library that embeds Python in C++ |
| ASTEC RD AI (adapter) | PyTorch, onnxruntime, numpy, pandas, opencv-python, scikit-image, pillow, pycocotools, hmmlearn, sklearn-crfsuite (versions not given) |

## (3) TL-3 TimeLapse software

| Item | Value |
|---|---|
| Language / framework | C++, Qt 5.10.1 |
| IDE | Visual Studio Professional 2015 Update 3; Qt Visual Studio Tools |
| Installer tool | Microsoft Visual Studio 2015 Installer Projects |
| Runtime / SDK | FlyCapture 2.13.3.61 (x64); Spinnaker SDK 3.1.0.79 (x64); Microsoft Visual C++ 2015 Redistributable (x64); Windows SDK for Windows 10 (10.0.26100.1742); Windows debugger |
| Libraries | OpenCV 3.1.0 |
| Environment variables | none |

## (4) TL-4 TimeLapse software

| Item | Value |
|---|---|
| Language / framework | C++, **Qt 6.9.3** |
| IDE | **Qt Creator 17.0.2 Enterprise**; Qt Visual Studio Tools |
| Installer tool | Microsoft Visual Studio 2015 Installer Projects |
| Runtime / SDK | Microsoft Visual C++ Redistributable 2015–2022; Windows SDK for Windows 10 (10.0.26100.1742); Windows debugger |
| Libraries | **OpenCV 4.12.0** |
| Environment variables | none |

## (5) EMR × Viewer (Intelligence) integration API

| Item | Value |
|---|---|
| Language | Python 3.13, HTML, JavaScript, CSS |
| Framework / DB | FastAPI, PostgreSQL 14.6 |
| IDE | Visual Studio Code 1.103 |
| Installer tools | Nuitka 2.8.9; Inno Setup 6.6.1 |
| Runtime / SDK | none |
| Libraries | fastapi 0.122.0; uvicorn[standard] 0.38.0; sqlalchemy 2.0.44; aiosqlite 0.21.0; pydantic 2.12.5; python-jose[cryptography] 3.5.0; python-dotenv 1.2.1; passlib[bcrypt] 1.7.4; appdirs 1.4.4; reportlab 4.4.5; Pillow 11.2.1; opencv-python 4.11.0.86; python-multipart 0.0.20; jinja2 3.1.6; babel 2.17.0; Nuitka 2.8.9; psycopg2-binary 2.9.11 |
| Environment variables | none |

## Differences between products

- TL-4 against TL-3: TL-4 = Qt 6.9.3, OpenCV 4.12.0, Qt Creator 17.0.2. TL-3 = Qt 5.10.1, OpenCV 3.1.0, Visual Studio 2015 Update 3. TL-3 also lists the camera SDKs FlyCapture and Spinnaker. TL-4 lists none.
- Viewer / Transfer (1) stays on Qt 5.10.1 like TL-3.
- All four C++ products list "Visual Studio 2015 Installer Projects" as the installer tool. The EMR API (5) uses Nuitka + Inno Setup.

## Conflicts

| Item | DEV-PC says | Other source says | Status |
|---|---|---|---|
| TL-4 Qt version | Qt 6.9.3, Qt Creator 17.0.2 (DEV-PC - (4)) | TL4 setup sheet: Qt 6.10.2, Qt Creator 17 ([env-setup.md](../../../tl4/knowledge/external-docs/env-setup.md)). Build guide and the local Qt Creator kit of the delivered software: Qt 6.9.1 | Open. Release version not fixed: [design-vs-software.md](../../../tl4/knowledge/design-vs-software.md) C-55 |
| Viewer OpenCV | 3.4.7 and 3.1.0 both listed (DEV-PC - (1)) | Old Viewer build guide and the delivered Viewer build use 3.4.7 only | Open: why 3.1.0 is listed is not stated |

## Open points

1. Why OpenCV 3.1.0 is listed together with 3.4.7 for (1): not stated.
2. Engine adapter library versions are not given.
3. TL-4 (4) versions were not checked against the delivered TL4 build when the document was received.

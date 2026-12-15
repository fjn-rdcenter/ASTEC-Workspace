---
type: explanation
owner: quan-nm2
updated: 2026-12-15
sources: [doc:MANUAL-CHRONOS, doc:DS610, doc:DS653, doc:DE630-boards, doc:SYSREQ-250415, doc:PCU-ADJ, doc:astec-tl4#4-11, user:quan-nm2@2026-11-03, user:quan-nm2@2026-11-04, user:quan-nm2@2026-11-16]
---
# System overview

The whole ASTEC system at the level of functional blocks. Details belong to the scope folders. Where an old design document differs from the delivered software, the software is current (see [README.md](README.md)).

## TL4 (CCM Chronos)

**CCM Chronos = TL4** (CCM iBIS = TL3). In this project "TL4" means CCM Chronos unless the context says otherwise. It is a time-lapse incubator for embryo culture and embryo image acquisition: one chamber with 10 drawers, CO2 and N2 mixed gas, images stored on a NAS.

### Daily use

1. **Dish-in**: on the home screen the operator taps a free drawer, the drawer opens, the dish is placed and the drawer closed. The operator enters the shooting settings (patient information, wells) and starts. The AutoSearch result screen follows, or Manual Search.
2. **AutoSearch** (オートサーチ): the system finds the dish, the anchor wells and the XY position of every well, then focuses (AutoFocus) per well. After the third failure, the operator uses Manual Search.
3. **Time-lapse shooting**: at each scheduled time the stage moves well by well in serpentine order and captures Z slices, optionally composited by focus stacking (深度合成, "高画質撮影"). The images go to the save → composite → NAS pipeline.
4. **Image check**: the operator taps a recording or stopped drawer to review the images per well. Pause, resume and dish-out start from here.

AutoFocus: the anchor AF and the per-well embryo AF use a Z scan with a focus measure. The embryo AF method is a setting. Method names: [imaging.md](glossary/imaging.md).

### Blocks

Keep the PC software and the board firmware apart. Do not merge their behavior unless a document shows the relation.

| Block | What it is |
|---|---|
| **Imaging part (撮影部)**: the TL4 PC application | UI, task queue, time-lapse worker, image pipeline, logs, settings |
| ↳ Camera and light | Industrial GigE camera. Light on and off through the camera output. Power through board A |
| ↳ XYZ stage | Three motor drivers on a serial bus (Modbus RTU over RS-485). The driver manual HM-60262E is the main reference for the stage |
| ↳ Image processing | Well, dish and embryo detection, focus measures, AutoFocus, focus stacking, tone curve |
| ↳ USB-I/O | Drawer open and close (auto-loading), PC communication, reset, force-stop lines for valves, heater and pump |
| ↳ Touch panel, board PC, barcode reader | Panel health and backlight, CPU temperature, barcode scanner |
| **Culture part (培養部)**: culture controller boards A, B, C | A = top controller (USB to the PC, gas sensors, valves, lamps, buzzer). B = temperature and flow (14 thermistors, heater cut-off). C = power stage (heaters, pump, power for camera, light, panel and motor drivers) |
| ↳ Board A firmware | Owns all culture settings (temperature, CO2, O2, flow, alarms), the abnormality list and the firmware update |
| ↳ Gas, temperature, alarms | Board A checks abnormalities and notifies. The PC application switches the lamp and buzzer. The PC reads the monitor values every second |
| ↳ Hardware Ver0 / Ver1 | Ver1 is the revised board A: second O2 sensor monitor, CO2 and N2 pressure monitor, automatic cylinder changeover. Some functions exist only on Ver1 |
| **PC unit** | Windows with a write filter (UWF): overlay warning at 800 MB, critical at 900 MB. Scheduled tasks, power settings, firewall baseline. Images are saved to the NAS |
| **Watchdog and overlay monitor** | A watchdog program keeps the TL4 application alive (mutual heartbeat every 6 s). An overlay monitor reacts to write-filter overlay events: TL4 schedules a night restart, or Windows restarts |
| **Installer and update** | Installers for the TL4 application (English and Japanese) and the side programs, a first-install Windows baseline, and an update tool that switches the write filter and installs staged packages |
| **Settings** | Levels Default → Factory → Maintenance → User → Running |

The architecture in the old design (PC software 1 to 3, boards A to C) is in DS610. PC software 1 to 3 cover UI, control, watchdog and overlay monitoring, depending on the document.

### Flows

1. **Start-up**: USB-I/O first, then board A (up to 3 retries, boot wait up to 30 s, hardware version check), then power, motors, touch panel, board PC, the stage Z to its start position, then PC communication. The camera is not connected at start-up. When the drawers are loaded, the saved tasks start.
2. **One queue, one worker**: every stage or camera job is a task in one queue. One worker runs the tasks in priority order, from manual control (highest) to shooting (lowest).
3. **Dish-in → AutoSearch**: the UI books a search task: dish detection, anchors, grid, then per well detection, XY correction and AF. The result goes to the dish-in screens. Failures lead to a retry or Manual Search.
4. **Time-lapse shooting**: per well, Z slices with brightness recovery and one detection per well, or continuous-Z (takt) capture when takt-time shortening is on.
5. **Images → NAS**: the image folder moves through suffixes `_S` (saved), `_C` (composited by focus stacking) and `_T` (copied to the NAS). If the NAS fails, images go to a local `NAS-Error` folder and are restored later. NAS layout: `<patient ID>/<dish-in time>/<schedule>/<well>/NN_MM.jpg`, with the composite as `NN_00.jpg`.
6. **Dish information**: one `DishInfo.ini` per dish on the NAS, with a local backup. The patient ID in it is encrypted.
7. **Alarms → UI**: boards, devices and workers report abnormalities. The application writes the event log (occur and clear), shows a dialog or notification, and drives the lamp and buzzer through board A. Some well notices wait while the operator is in Dish-in or Image Check.
8. **Logs**: event, temperature and gas logs (binary, with a NAS copy), a communication log, debug and UI logs, timing rows. CSV export from the UI.

## ASTEC Image Intelligence

| Component | What it is |
|---|---|
| **Engine** | Tray application. Watches the incubator image folders of iBIS (TL3) and TL4, runs the AI embryo analysis, writes a local database and result files |
| **Viewer** | Crawls the same folders, shows the images and the Engine results, exports, handles the licence |
| **Transfer** | Uploads and synchronizes data |
| **EMR API** | Web service for results and reports towards the electronic medical record |
| **Installer** | Installs the components and the AI packages |
| **Feedback** | ⚠️ Not covered by the old KB |

- There is **no API between TL4 and the Engine**. The Engine polls the TL4 NAS folders: the folder layout, `DishInfo.ini` and the image names are the whole contract. Contracts: [interfaces](interfaces/README.md).
- Terms of the ecosystem kept unchanged: Viewer, Engine, Transfer, Timelapse, Annotation, Polygon, Frame, Slice, Stabilization, Genetics, Viability, LifeWhisperer score, Pipeline.

## AI models

The Engine runs the AI models. Known functions:

| ID | Function | Note |
|---|---|---|
| AI01 | PN detection and classification | Typical classes: 0PN, 1PN, 2PN, 3PN, MultiPN |
| AI02 | MicroPN detection | |
| AI03 | Direct Cleavage (DC) detection | Subtypes DC1, DC2. The difference is not documented |
| AI04 | Reverse Cleavage (RC) detection | Subtypes RC1, RC2. The difference is not documented |
| AI05 | Cell count | Japanese task name 割卵数の特定 |
| AI06–AI12 | Later models (segmentation, stage classification, ICM and TE grades, ASTEC Score as AI12) | From the 2026-12 technical report deck |

Do not assume the exact output of a model from its number. Check the document of that model version.

## LifeWhisperer

Web LifeWhisperer and the LifeWhisperer score. The Engine has an ASTEC-side wrapper for LifeWhisperer, and the Viewer shows the score.

## Storage

- The TL systems may use a NAS, SSDs, S3, local storage and network storage.
- The NAS in this project is normally SSD-based, unless a document says otherwise.
- Do not assume the network architecture, the upload method or retention rules unless a document states them.

## Product versions in delivery

As recorded in the old KB on 2026-12-08:

| Product | Version |
|---|---|
| TL4 software | The delivery of 2026-11-14 for ASTEC review was the base of the Phase 3 test at ASD.LC. A newer source was received on 2026-12-01. The application version string is still 0.1.0 |
| TL4 AIIC design documents | Basic design + 4 detail designs rev 0.04, rebuilt 2026-11-26 (`*_20261126.xlsx`). Internal only, not sent to ASTEC ([aiic-basic-design.md](../../tl4/knowledge/aiic-basic-design.md)) |
| Image Intelligence Engine | 1.0.80 (2026-11-12). Previous: 1.0.79 |
| Image Intelligence Viewer | 1.0.80 (2026-11-12) |

Version history per delivery belongs to the code repositories.

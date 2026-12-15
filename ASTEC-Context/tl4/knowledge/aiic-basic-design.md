---
type: reference
owner: AIIC
updated: 2026-12-15
sources: [doc:astec-kb-tl4-aiic-basic-design, doc:astec-kb-tl4-index#design-documents, user:quan-nm2@2026-11-04, user:quan-nm2@2026-11-19]
---
# AIIC basic design (BD) of the TL4 modules

This page digests the finished Basic Design (BD) that AIIC wrote for its own TL4 (CCM Chronos) modules: stage control, image processing and capture while Z moves continuously. It keeps the design content: scope, ownership, system facts, functions, module decomposition, interfaces at behaviour level, error handling and open items. Where the delivered software later differs, the page points to the topic page or to [design-vs-software.md](design-vs-software.md); it does not track code changes.

## Document facts

| Item | Value |
|---|---|
| Document | Basic Design of the AIIC modules of TL4, one combined BD for all AIIC modules |
| Revision | **0.04** (current set `*_20261126.xlsx`, rebuilt 2026-11-26). History below |
| Size | 9 sheets (introduction … open items), plus a Reading Guide sheet after Contents |
| Template | FJS-QMS-FRM-2016-0030 |
| Project ID | PJ-AST-202511-0001 |
| Language | Vietnamese master; Japanese and English editions built from it (Japanese only on request) |
| Editions | internal (with code references, developer notes, open items) and customer (without them) |
| Related detail designs | DD TL4-STG (stage), DD TL4-ASR (AutoSearch), DD TL4-AF (AutoFocus), DD TL4-FST (focus stacking / tone curve) |
| Readers | new members, Khối 3, QA and ASTEC (hand-over) |

### Revisions and status

| Rev | Date | Set | TL4 source version | Status |
|---|---|---|---|---|
| 0.01 | 2026-11-03 | BD | AIIC software of 2026-11-03 | Superseded |
| 0.02 / 0.03 | 2026-11-04 | BD rev 0.02, DD-STG / ASR / AF / FST rev 0.03 (= rev 0.02 + figures), `*_20261104.xlsx` | AIIC software of early November 2026 | Superseded |
| 0.03 | 2026-11-16 | BD only, `VN_TL4_AIIC_BasicDesign[_NoiBo]_20261116.xlsx` | — | Intermediate edition, superseded by rev 0.04 |
| 0.04 | 2026-11-18 | BD + DD-STG / ASR / AF / FST, `*_20261118.xlsx`, 10 files | 8e7f3a0545 (the TL4 delivery version) | First build of rev 0.04, superseded by the rebuild |
| **0.04** | **2026-11-26** | **BD + DD-STG / ASR / AF / FST, `*_20261126.xlsx`, 10 files** | TL4 source of 2026-11-26 (newer than the delivery version) | **Current** (task TASK-20261126-04) |

- The current set has **10 files**: 5 documents (BD, DD-STG, DD-ASR, DD-AF, DD-FST), each as an internal edition (`_NoiBo`: code references and open items) and a customer edition. The customer editions contain no code references.
- **Internal only**: the set is kept inside FJS and is **not sent to ASTEC** (user, 2026-11-19: "bd dd chỉ giữ nội bộ, chưa gửi khách hàng"). The customer editions exist but are not delivered. No full QA run.
- The rebuild of 2026-11-26 took in the impact of the newer TL4 sources (impact items B-1 … B-7 for BD / DD; B-6 only in the KB).
- Baseline history: on 2026-11-04 the PL-BrSE decided to keep the rev 0.02 / 0.03 documents on the software of early November 2026 and not move them to each newer source ("tạm thời chờ, đợi update nhiều mới update" = wait, update once many changes have piled up). This note no longer applies to rev 0.04, which was rebuilt on the newer sources.
- File naming, sheet layout and the Reading Guide sheet: [document-production.md](../../shared/rules/document-production.md). Language: Vietnamese; Japanese only on request; English not built.
- The content digest below is from rev 0.02. Where rev 0.04 changed it, the delivered software and the topic pages win.
- BD ↔ DD rule (2026-11-03): when a DD is added, update the BD at the same time or list the DD first in BD §1.4 (note "Dự kiến" = planned). Each DD summary ends with "Thiết kế cơ bản liên quan" (related basic design): STG → BD 4.2, 4.3; ASR / AF / FST → BD 4.4.

## Scope (BD §1)

- AIIC (former RD Center) owns, and the BD designs:
  - Stage control: XYZ stage with 3 Oriental Motor AZ drivers.
  - Image processing: AutoSearch, AutoFocus, focus stacking (深度合成), tone curve.
  - Capture while Z moves continuously during time-lapse ("continuous Z", takt capture).
- Culture control (temperature, gas) is 培養A / 培養B board firmware and out of scope. Image check (イメージチェック) calls no AIIC module.

### Source priority used by the BD (§1.4)

1. The AIIC software of early November 2026 (the baseline).
2. AIIC's old Excel designs: [VN-MotorXYZ](external-docs/vn-motorxyz.md), [VN-ImageProc](external-docs/vn-imageproc.md).
3. Pulstec designs, reference only: [DS610](external-docs/ds610.md), [DS651](external-docs/ds651.md), [DS652](external-docs/ds652.md), [GCRS](external-docs/gcrs.md).
4. Oriental Motor manuals: [HM-60262E](external-docs/hm-60262e.md) (main manual), [HM-60423J](external-docs/hm-60423j.md).
5. Khối 3 documents in the repository.

### Embryo AF method names (the PL-BrSE, 2026-11-16)

| `EmbryoFocusMethod` | Name | Owner |
|---|---|---|
| 0 (default) | membrane mới (new membrane) | AIIC, modified from ASTEC's membrane method |
| 1 | membrane cũ (old membrane), 膜エッジ法 | ASTEC |
| — | Envelope (Center Slice 法) | AIIC; not called by the app in the delivered software |

- The software delivered for ASTEC review (2026-11-14) runs membrane mới.
- The earlier labels of 2026-11-09 ("0 = Center Slice 法 = AIIC, 1 = 膜エッジ法 = ASTEC") are superseded; the design documents need the new names. Details: [autofocus.md](autofocus.md).

### Units (§1.5)

| Quantity | Unit |
|---|---|
| Position | driver step: X 4 µm, Y 1 µm, Z 0.25 µm per step |
| Driver speed | Hz |
| Speed settings | µm/s |
| Time | ms |

## AIIC vs Khối 3 boundary (§1.2, §3.1)

Ownership is by function, not by file.

| Owner | Covers | BD depth |
|---|---|---|
| AIIC | stage controller, AZ driver, Modbus RTU packets, unit conversion; the whole image-processing module; inside the time-lapse worker: AutoSearch flow, AF scan, well-centre correction, Z planning of continuous-Z capture | designed |
| Khối 3 | UI, task queue, general time-lapse flow, other devices (camera, 培養A board, USB-IO …), save / composite / NAS workers, abnormality manager, settings | context only |

- The image-processing module holds algorithms only. Device control during AutoSearch and AF sits in the time-lapse worker.

## System facts used by the BD (§2)

| Item | Value |
|---|---|
| Drawers / dishes | 10 drawers; dish A 25 wells (A1–E5), dish B 15 wells (01–15) |
| Time-lapse interval | 15 / 20 / 30 / 40 / 45 / 60 min |
| Axes | X 0–111000 step (444 mm), Y 0–31600 step (31.6 mm), Z 0–10000 step (2.5 mm); max 10000 Hz per axis |
| Drawer pitch (X) | 11750 step = 47 mm; also the threshold between Drive and Capture speed |
| Camera | STC-BxS500POE/GE, Mono8, ≤ 21.95 fps ([DS652](external-docs/ds652.md)) |
| Drivers / motors | 3 × AZD-KR2D; AZM26AK (X), AZM24AK (Y, Z ⚠️) |
| Stage | ATC-9-2A; Z stage ZA05A-W2C01-1Q ⚠️ |

The ⚠️ items came from the old AIIC design §8 and were open in the BD (see Open items).

### Business flow (§2.3)

1. Dish-in → AutoSearch (dish search task).
2. Time-lapse (shooting task, "Recording").
3. Paused drawer → short AutoSearch; resume → AutoSearch again.
4. Dish-out (dish-out task).

## Functional list (§2.4, §4)

Function IDs are the DD process IDs.

| Function | DD process IDs | Runs when | Behaviour |
|---|---|---|---|
| Stage connect / start-up | TL4-STG P1 | app start | motor power ON; connect up to 8 × 3 s; power cycle; 8 more tries; alarm recovery; Origin speed mode; ABSPEN check; **no homing at start** |
| Speed modes Drive / Capture / Jog / Origin | STG P2 | every mode change | µm/s converted to Hz, ms to rate; Starting speed written (Jog = top speed) |
| Absolute / incremental / continuous move, stop, ZHOME, read position, alarms, simulator | STG P4, P5, P7, P8, P10, P11 | all moves | blocking moves through the AZ drivers |
| Worker move retry | STG P13 | time-lapse moves | reconnect and power-cycle retry (see Error handling) |
| Continuous-Z capture (takt) | STG Q1–Q9 (sheet "Continuous Z") | time-lapse with `ShortenTaktTime` = 1 | plan Z and speed per well, shoot while Z moves |
| AutoSearch | TL4-ASR P1–P18 | after dish-in; paused drawer | anchors, dish fit, per-well search |
| Well-centre correction | ASR (P13) | per well, when `Enable_WellAdjust-XY` = 1 | XY correction to the detected well centre |
| Dish / well / embryo detection | ASR | AutoSearch; time-lapse | locate dish and well, check the well in view, detect the embryo |
| AutoFocus scan | TL4-AF P1–P12 | anchors, per well, manual [AF] | Z scan with focus scoring |
| Embryo AF (membrane mới / membrane cũ) | AF P7–P9 | per well in AutoSearch | centre slice of the embryo |
| Focus stacking / tone curve | TL4-FST | after all focus images of a slice | composite image, tone curve from INI |

### AF call sites (§4.4)

| Call site | Scan | Score |
|---|---|---|
| Anchor wells | 11 images × 5 µm, ±25 µm | Laplacian |
| Per-well embryo AF (AutoSearch) | pitch 10 µm, window from Z − `AF-Padding`: dish A 120 µm / 13 images, dish B 160 µm / 17 images | membrane mới (value 0) by default, Laplacian fallback |
| Manual [AF] | 21 images × 5 µm, ±50 µm | Laplacian |
| Time-lapse | no AF | — |

- Scan speed 40 µm/s; at most 4 scoring threads.
- The delivered software reads a different default embryo-AF pitch; see [design-vs-software.md](design-vs-software.md) (C-03) and [autofocus.md](autofocus.md).

### Continuous Z capture (§4.3)

- Z speed `v = floor(min Z gap [step] × FrameRate × U)`, utilisation U = 1, capped at 10000 Hz.
- Each shot is taken at `t = (Z − Z_low) / v`; the recorded Z is the planned Z.
- 1Cell example: 880 Hz without stacking, 176 Hz with 3 focus images at 2 µm.
- Later software changed U for the no-focus case, the approach margin and the scan direction. Current behaviour: [continuous-z-capture.md](continuous-z-capture.md).

## Module decomposition and dependencies (§3.2, §5.1)

| Caller | Callee | Link |
|---|---|---|
| time-lapse worker | stage controller | direct call, blocking |
| time-lapse worker | image processor | single shared instance, synchronous |
| composite worker (Khối 3) | image processor | own instance; reports success / failure of each composite |
| stage controller | 3 AZ drivers → Modbus RTU packets | owns the 3 drivers, synchronous Modbus |
| image processor | focus-stacking tasks | global thread pool, at most 4 tasks |

### Threads and task priority

- Threads: GUI; one task worker (the time-lapse worker); one thread per device (stage, camera, Incubator A, USB-IO); save / composite / transfer workers.
- The stage controller has no lock. Every public call is moved onto the stage thread.
- One queue and one worker: AIIC modules never run in parallel with themselves.
- Task priority: 1 manual control session, 2 dish search, 3–5 OS / app tasks, 6 dish-out, 7 shooting.

### Data flow

- Settings: 4 setting levels are combined into the running setting.
- Images: camera → `_S` folder → `_C` folder plus `focusstacking.meta` → composite → `_T` folder → NAS. On a NAS error the data goes to `D:/NAS-Error`.

## External interfaces (§6)

### RS-485 / Modbus RTU

- One COM port, 230400 bps, 8E1, slave IDs 1 / 2 / 3.
- Function codes FC03 / FC06 / FC10, CRC-16; retry 3 × 5 ms.
- Direct Data operation types 1, 2, 17, 21.

| Register | Use |
|---|---|
| 0058h–0067h | Direct data |
| 0079h | ZHOME / STOP |
| 0080h | alarm |
| 00CCh | feedback position |
| 0178h–0179h | IO status 5 |
| 017Dh | DCMD-RDY |
| 0180h | alarm reset |
| 0284h | Starting speed |
| 02B0h–02B5h | ZHOME parameters |

Register source: [HM-60262E](external-docs/hm-60262e.md) p.337–390.

### Camera (Khối 3 device; AIIC uses the images)

| Use | Mode |
|---|---|
| AF | free-run, latest frame |
| Takt capture | software trigger, default timeout 1500 ms |
| AutoSearch | light on → shot → light off; default timeout 200 ms in the BD baseline (later 1000 ms) |

### AIIC ↔ Khối 3 functions (behaviour level)

- Stage: connect, set speed mode, absolute / incremental / continuous moves, stop, ZHOME, read current X / Y / Z.
- Image processing: brightness check, locate dish / well, detect well, detect embryo, well centroid analysis, Laplacian just-focus, embryo centre slice, start composite, load the image-processing configuration.
- Worker: full AutoSearch, AutoSearch of a paused drawer, AF to a Z position, takt capture of a well.

### Files and screens

- Files: TL-4.ini, DeviceControl.ini, ImageProcessing.ini, ToneCurve_A/B/C.ini, Setting_Default.ini, `*.fcpm` / `*.mtpm` / `*.uspm`, DishInfo.ini. Details: [settings-ini.md](settings-ini.md).
- Screens touching AIIC (§6.5): モータースピード設定 (Factory only in the software), 座標位置設定, タイムラプス設定, 深度合成設定, オートサーチ / オートサーチ手動補正, マニュアルサーチ.

## Error-handling policy (§7)

Message IDs and texts: [errors-messages.md](errors-messages.md).

1. AIIC detects the fault (driver alarm, RS-485 error, timeout), maps it to an axis abnormality and reports it to the abnormality manager. The alarm is reset right after reporting.
2. The move returns failure.
3. During time-lapse (Khối 3 worker): reconnect COM → retry; then motor power cycle through the 培養A board → reconnect → retry. Move abnormalities are muted meanwhile.
4. Still failing: the communication-failure abnormality of that axis (MSG040204 / MSG040304 / MSG040404) is raised and the shot is skipped.

- AutoSearch failure: retry dialog, then Manual search. ⚠️ The BD says "2nd failure → Manual"; the software switches on the **3rd** failure.
- Stacking failure (MSG041204) is log only; the folder still goes to `_T`.
- Camera and light errors belong to Khối 3.

### Known issues listed in the internal BD

- The communication-failure abnormality hides the real cause.
- Driver alarm 41h was mapped to the encoder EEPROM abnormality and 44h was unknown (fixed in later software: 41h → EEPROM, 44h → encoder EEPROM).
- The Y return-to-home reports the X "not connected" abnormality (MSG040203).
- A Z plan outside 0–10000 step skips the well silently.
- The composite JPEG write result is not checked, but slice images are deleted when `DeleteSliceImage` = 1 (fixed later, see [openproject-docs-qa.md](openproject-docs-qa.md)).
- The stage communication-error signal is never emitted.

## Open items (§9)

- Open: authors and reviewers of the BD.
- Z-axis hardware model (ZA05A-W2C01-1Q vs ZA07A-W2C02, AZM24AK vs PK544PMB, 2.5 vs 1.25 mm/s): answered by the ASTEC Q&A as ZA05A-W2C01-1Q / AZM24AK / 2.5 mm/s, with a "(?)" in the answer ([design-vs-software.md](design-vs-software.md), C-31).
- Open: Qt version for release (6.10.2 in the setup sheet, 6.9.3 in the DEV-PC list, 6.9.1 on the build machine). See [design-vs-software.md](design-vs-software.md) C-55.
- Open: PC model and OS ([PC spec](external-docs/pc-spec.md)).
- Open: parameter folder "Param-dev" renamed to "Param" at release?
- Open: is U = 1 measured on a real unit?
- Open: should the known-issues list go into the customer edition?
- Closed (2026-11-03): the primary source of the BD is the AIIC software of 2026-11-03 (rev 0.01).

### Software observations recorded as open items

- Starting-speed write failure is log only.
- Trapezoid / rectangle (台形 / 矩形) profile is not sent to the driver.
- No inter-frame gap on Modbus; the manual asks ≥ 3.0 ms (later software adds a 3 ms gap).
- `EvacuateZHome` had no effect (later software uses it for the Z evacuation before XY moves).
- Takt timing is time-based. Inference: the real Z may lead the nominal Z by a few µm; frames may drift at 22 vs 21.95 fps.
- AF records the nominal Z (later software records the measured Z).
- The stacking worker ignores ImageProcessing.ini; the Sharpness UI is not wired to stacking.
- Tone curve: read in line order, a bad value becomes 0, reload only at restart.
- AutoSearch of several wells ignores `Enable_WellDetect-AS` at the anchors.
- The Khối 3 takt document still says U = 0.4 / 0.6. The PL-BrSE ruled on 2026-11-09 that the software values win and the document is outdated.

## Differences found when checking the BD (not in the BD)

| Point | BD says | Software |
|---|---|---|
| AutoSearch → Manual search | after the 2nd failure | after the 3rd failure |
| DishInfo.ini section | `[TIMELAPSE]` (§4.3) | `[TIME_LAPSE]` |
| TL-4.ini at exit | — | fully rewritten with known keys only; edits made while running, comments and unknown keys are lost |

Further differences between design documents and the software: [design-vs-software.md](design-vs-software.md).

## Related pages

- Stage: [xyz-stage-motor.md](xyz-stage-motor.md), [continuous-z-capture.md](continuous-z-capture.md)
- Image processing: [autosearch.md](autosearch.md), [autofocus.md](autofocus.md), [focus-stacking-tone-curve.md](focus-stacking-tone-curve.md), [image-scale-pixel-mm.md](image-scale-pixel-mm.md)
- Settings and errors: [settings-ini.md](settings-ini.md), [errors-messages.md](errors-messages.md)
- Overview: [system-overview.md](system-overview.md), [decisions.md](decisions.md)

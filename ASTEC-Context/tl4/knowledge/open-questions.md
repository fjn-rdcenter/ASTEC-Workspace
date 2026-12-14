---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-kb-conflicts]
---
# Open questions (tl4)

The 80 items of [design-vs-software](design-vs-software.md) that are still open, grouped by who must answer. The full row (what the document says, what the software does) is in that page under the same ID. Open points of a single topic stay on the topic page. Cross-scope questions: [shared open questions](../../shared/registers/open-questions.md) (TL4 → Image Intelligence contract: Q-SH-005; owners of firmware, side programs and installer: Q-SH-002).

## ASTEC

| ID | Topic | Status |
|---|---|---|
| C-20 | Machine INI keys renamed / removed | open: tuned values silently fall back to defaults |
| C-26 | No-focus utilisation U = 0.8 | open |
| C-35 | Z direction vs optics | open question |
| C-46 | Sharpness default OFF | open: decision |
| C-49 | Focus stacking OFF vs Engine input | open (Inference: V1 finds no image) |
| C-76 | PARAM-DB open items | open question |
| C-164 | ImageProcessing.ini values | software wins as default; shipping value open |
| C-168 | Gas value units | unit difference only (to confirm) |
| C-169 | Detection flags at shipping | shipping line to confirm |

## AIIC

| ID | Topic | Status |
|---|---|---|
| C-02 | FJS Phase 2 report "AF uses the FJS method as main" | owners answered (the PL-BrSE 2026-11-16: Envelope = AIIC, membrane cũ = ASTEC, membrane mới = AIIC modified from ASTEC; delivery d160 runs membrane mới); open question: is dropping Envelope from the app final? |
| C-03 | `AutoFocus3Peaks-Thickness` default | open question: intended? change machines? |
| C-07 | `AfCalibSlice` unit and sign | open question |
| C-18 | Multi-well view → "no well" in time-lapse | open (Inference (medium): error rate not measured) |
| C-23 | Phase 2 report detection order; owner of the tangential detector | open: owner of `TangentialEmbryoDetector` not in the KB |
| C-24 | judges the AF slice at its nominal Z | open (Inference (medium)) |
| C-27 | Backlash with margin 0 and alternating scans | open (Inference (medium)) |
| C-36 | Z evacuation / interlock values | open |
| C-37 | Unknown alarm code | open |
| C-171 | Embryo-AF names in code comments (inside code) | code comments only (no behaviour claim) |

## Khối 3

| ID | Topic | Status |
|---|---|---|
| C-13 | AutoSearch → Manual search after how many failures | software wins in the KB; intent open |
| C-50 | `[JustFocus]BrightnessDifference`, `FittingDataSize`) | open: which INI files the installer payload ships |
| C-51 | Installer / procedure INI values vs code defaults | open; KB page wording to fix |
| C-63 | `CvsFcFail` (MSG041204) | open: intended? |
| C-77 | PARAM-DB ASTEC requests and red cells | open (pending) |

## PL-BrSE

| ID | Topic | Status |
|---|---|---|
| C-19 | OP-4: iterative well-centre search | open (not closed): does "removed" mean "not used / not tested"? |
| C-90 | SD830 document in the TL-4 folder | **closed 2026-11-14**: the PL-BrSE in 1.2_UpdateDocs "Bỏ khỏi KB" → not in the KB (same as the 2026-11-03 SD830 precedent) |
| C-92 | BD / DD baseline | open: when to update the design docs |

## To decide (no owner named)

| ID | Topic | Status |
|---|---|---|
| C-08 | AF offset keys | software wins (names); open: remove or use the unused keys |
| C-09 | No embryo → well-bottom Z (FixSpec F104-5) | open (not implemented) |
| C-10 | AF failure / range items (X18, F104-3, F104-2) | open (❌ / ◐) |
| C-11 | Center Slice end-of-stack bias, sparse / dark reference slices | open; not checked whether the 47ff value-0 moving average has the same bias |
| C-12 | Acceptance threshold membrane mới vs membrane cũ (code names "Center Slice 法" / 膜エッジ法) | open question |
| C-14 | AutoSearch flow vs old design | software wins; open: anchors ignoring the flag intended? (DD-ASR Open Items 2) |
| C-28 | Frame rate and unused takt clamp | open: intended? |
| C-29 | Real Z vs nominal Z of takt shots | open |
| C-32 | 028Eh accel / decel unit; comm parameters 1386h / 1388h / 138Ah | open question (verify on the real drivers) |
| C-38 | Motor power check / worker retry | open |
| C-39 | ID share on the AZ mini drivers | open |
| C-41 | `[FocusComposite][Sharpness_*]` INI values (AST-73 F73-4) | ◐ open (decision Q6: describe as code) |
| C-44 | `BrightnessDifference` meaning | to decide (wording) |
| C-47 | AST-73 F73-8, F73-11, F73-10 | open (❌) |
| C-48 | Tone curve template C changed | open |
| C-52 | TL-4.ini rewrite at exit | open (Inference: re-check would report keys missing) |
| C-53 | Installer check list incomplete | open (Inference (medium)) |
| C-55 | Qt version | open (release version) |
| C-58 | NAS folder name | open |
| C-60 | — | open (release check) |
| C-61 | meaning | open |
| C-67 | MSG040106 reused | open |
| C-71 | DSD0011 / DS653 internal differences | open (doc vs doc) |
| C-73 | UART channel numbers | open (doc vs doc) |
| C-74 | USB-IO CDBUS0 / DDBUS0 handshake | open: confirm with HW / firmware spec |
| C-80 | Gas purity | open (doc vs doc; manual is later and more specific) |
| C-81 | Screen baseline GCRS vs DS651 | open question |
| C-82 | System requirement revision cited | open (doc) |
| C-84 | Installer / uninstaller files | open (Inference: WndMessenger not stopped) |
| C-86 | PWatchDog started twice | open: by design or accident? |
| C-87 | Provisional values in code | open |
| C-88 | Trace document meaning | open question |
| C-89 | ASTEC procedure vs workspace flow | open: map to QF forms only when a deliverable for ASTEC asks for it |
| C-91 | Replacement PC | open question |
| C-93 | DD-FST source sheets (KB-internal) | open: KB pages disagree; check the task folder |
| C-103 | Culture board memory-error channels | software wins; meaning of Ch3 open |
| C-104 | Firmware update memory sizes | document vs document |
| C-105 | Concentration check start (inside DS653) | inside the document |
| C-107 | Automatic slice-interval adjustment | not in code (open) |
| C-108 | Firmware update order | software wins; reason for the order open |
| C-111 | Empty wells in time-lapse | software wins; open: intended? |
| C-115 | Overlay monitor flow | /WIN`; night-time restart rule 23:00–06:00 |
| C-118 | Encryption | open |
| C-121 | Notices 10.3–10.6 display | software wins; isolation folder open |
| C-124 | Alarm lamp | open |
| C-127 | Network setting / sampling mode screens | not in code; open: intended removal? |
| C-128 | Drawer tile colours | not traced |
| C-130 | Log screen constants | not verified |
| C-132 | Forbidden characters in 患者ID | also `\` and |
| C-133 | Camera-correction Sharpness | effect not traced |
| C-150 | Event-log status list (inside DS651) | inside the document |
| C-159 | Alarm list (inside DS651) | inside the document |
| C-160 | Stage step comments (inside code) | code comments only (no behaviour claim) |

---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-kb-system-overview, doc:astec-kb-readme#tl4, user:quan-nm2@2026-11-02, user:quan-nm2@2026-11-04]
---
# tl4: overview

TL4 = CCM Chronos, ASTEC's time-lapse incubator for embryo culture and embryo image acquisition (TL3 = CCM iBIS). FJS develops and maintains the PC software of its imaging part. The blocks (imaging part, culture part with boards A / B / C, PC unit, watchdog, installer) and the main flows (start-up, task queue, dish-in → AutoSearch, time-lapse shooting, images → NAS, alarms, logs) are described once in the [shared system overview](../../shared/knowledge/system-overview.md). This page points to the TL4 details.

## Main functions

| Function | What it does | Page |
|---|---|---|
| AutoSearch | After dish-in: finds the dish, the anchor wells and every well, corrects XY, runs AutoFocus per well; Manual Search after the third failure | [autosearch](autosearch.md) |
| AutoFocus | Anchor AF, per-well embryo AF (Membrane new by default), manual AF; focus measures and peak estimation | [autofocus](autofocus.md) |
| Time-lapse capture | Shoots each well with embryo at each schedule; standard Z slices, or continuous-Z capture in takt mode | [continuous-z-capture](continuous-z-capture.md) |
| Focus stacking and tone curve | Composites the Z slices into one image (`NN_00.jpg`) and applies the tone curve | [focus-stacking-tone-curve](focus-stacking-tone-curve.md) |
| XYZ stage | Three motor drivers on Modbus RTU; move modes, speeds, Z evacuation, alarms and retry | [xyz-stage-motor](xyz-stage-motor.md) |
| Messages and abnormalities | Message IDs, levels (alarm, notice, log only), motor alarms on the imaging paths | [errors-messages](errors-messages.md) |
| Settings | INI keys of the imaging and shooting flow, defaults, levels | [settings-ini](settings-ini.md) |
| Image geometry | µm per pixel, image size, slice spacing | [image-scale-pixel-mm](image-scale-pixel-mm.md) |

## Ownership by function

Decided 2026-11-02 by the PL-BrSE: AIIC owns XYZ stage motor control, image processing (detection, AutoFocus methods, focus stacking, tone curve), and inside the time-lapse worker the AutoSearch flow, the AF scan, the well-centre XY correction and the continuous-Z planning. Khối 3 owns the UI, the task queue and loop, the general shooting flow, the other devices, image save / composite / NAS transfer, logs and settings. Details: [project overview](../../shared/knowledge/project-overview.md).

## Sources and how far to trust them

- The delivered software wins. Then AIIC's old Excel designs ([VN-ImageProc](external-docs/vn-imageproc.md), [VN-MotorXYZ](external-docs/vn-motorxyz.md)). Then the Pulstec / ASTEC customer designs (DS610, DS651, DS652, DS653 …), which describe the earlier processing and are background only. HM-60262E is the main manual for the stage. Differences: [design-vs-software](design-vs-software.md).
- AIIC design documents: [basic design](aiic-basic-design.md) (rev 0.02) and detail designs per module (rev 0.03), on a source of early November 2026; not moved to newer sources for now (PL-BrSE, 2026-11-04).
- Decisions and checked facts: [decisions](decisions.md). Ticket facts: [OpenProject Docs / QA](openproject-docs-qa.md).

## Dependencies on other scopes

| Scope | Contract |
|---|---|
| `image-intelligence` | [tl4-to-image-intelligence.md](../../shared/knowledge/interfaces/tl4-to-image-intelligence.md): NAS folders, `DishInfo.ini`, image names. No API. A TL4 change to folder names, image names, the slice count or `DishInfo.ini` keys breaks the Engine and the Viewer |
| `astec-ai` | Indirect: the AI models read the TL4 composite images; an embryo detection model (YOLOX-type, light AI) also runs inside TL4 AutoSearch, with an OpenCV fallback |

## Version in delivery

- The delivery of 2026-11-14 for ASTEC review was the base of the Phase 3 test at ASD.LC. Newer sources followed (2026-11-18 delivery version, 2026-12-01, 2026-12-04). Which one is in delivery now: [Q-SH-004](../../shared/registers/open-questions.md).
- The application version string is still 0.1.0.
- Test phases at ASD.LC: Phase 1 and Phase 2 (AutoFocus evaluation, 2026-09 → 2026-11), Phase 3 (from 2026-11). Only the embryo images of the TL4 test Phase 1 and Phase 2 may be used in AI tools ([ai-policy.md](../../shared/rules/ai-policy.md)).

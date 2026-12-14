---
owner: quan-nm2
updated: 2026-12-10
---
# Meeting notes in OpenProject

Summaries of the eight documents of the OpenProject Documents module (7 in AST_TL4, 1 in ASF), from the read-only export of 2026-12-03, re-checked on 2026-12-08. "Stated" = written in the document. "Inference" = not. Links, meeting IDs, passwords, hosts and person names are left out on purpose.

Also in OpenProject:

- **ASTEC-54** (created 2026-12-08, child of ASTEC-3) holds the summary of the ASTEC–FJS meeting of 2026-12-03 in its description. Not summarised here.
- **News #3** (AST-TL4, 2026-06-04): a notice about the GitHub Copilot configuration for the TL4 project. Copilot is not used ([ai-policy.md](../../rules/ai-policy.md)).
- Tickets whose title names a meeting: ASTEC-2, -3, -7, -15, -23, -24, -26, -31, -36, -43 · AST_AI-4, AST_AI-34 · AST_TL4-59, AST_TL4-60.

## DOC-2 · ASD.LC meeting summary · 2026-03-18

- Stated: version 4 adds data, relabelling and retraining / retesting for AI01 to AI04. Expected usable at the end of April or the beginning of May.
- Stated: the test machine has an SSD failure, so little time is left for deep testing of version 3. ASTEC and ASD.LC agreed not to invest further in version 3, to focus on version 4, and to keep the version 3 results for comparison only.
- Stated: TL4 is harder to read at a glance than TL3/iBIS (no emphasis, important parts not prominent, needs a more visual layout). Keep the old software's feel, especially for the timeline.
- Stated: AutoSearch / AutoFocus is seen as hard, with only slight improvement, and tends to need a proper redo.
- Stated: dish registration screen: the patient name field should prefer full-width katakana, the patient ID field should default to half-width alphanumeric, and the user can still change it.
- Stated: pause / resume / dish handling gets the most user feedback. Separating the buttons more clearly is under consideration.
- Stated: AI model details will be documented later. The customer's PC SSD is under data recovery. The older issue on the analysis PC / Image Intelligence is still under investigation.

## DOC-1 · ASD.LC meeting summary · 2026-06-05

- Stated: purpose: review the new AI results, mainly PN, MicroPN, misrecognition cases, hard-to-judge embryos, and the next evaluation of DC and RC. ASD.LC shared Excel results and opened the Viewer for each deviating case.
- Stated: ASD.LC evaluated about 150 PN cases, comparing AI version 4, the previous version and NEXT AI.
- Stated: PN detection accuracy: 2PN 94.9 % (version 4) versus 91.5 % (previous); 3PN or more 71.4 % versus 42.9 %; 1PN almost unchanged. The accuracy document is to be requested from ASD.LC.
- Stated: prediction reliability: 2PN 97.4 % versus 98.2 % (one more misrecognised case). 1PN and 3PN or more slightly up. Some classes have few cases, so a few errors swing the rate.
- Stated: MicroPN almost unchanged. The ASD.LC MicroPN set is small, so no conclusion. Some false positives dropped.
- Stated: main error causes: 1PN: vesicle, vacuole or abnormal cytoplasm taken for PN, and cases hard to judge from time-lapse alone. 2PN: vacuole taken for PN, and multi-PN read as 2PN (small PN missed). 3PN or more: polar body or vacuole taken for PN. MicroPN: cytoplasm structures, light areas, polar body.
- Stated: proposed improvements: add negative samples (abnormal cytoplasm, polar body), separate abnormal-cytoplasm cases, use multi-slice focus information (ASTEC hypothesis: vacuoles show on more focus layers than PN; ASD.LC agreed it may be a future direction).
- Stated: ASTEC asked about a "要確認 / Cần xác nhận" output for hard-to-judge embryos. ASD.LC found it reasonable. Label criteria and display still to be discussed. Cases are to be split into clear AI error, hard for humans too, and needing confirmation.
- Stated: DC/RC: ASD.LC feels fewer RC are detected than before, without enough basis. Detailed DC/RC evaluation waits for the FJS update.

## DOC-9 · TL4 progress meeting · 2026-06-18

- Stated: after trying AutoSearch on all wells on the customer's TL4 machine, the images were not as expected. The dish generation algorithm and parameters are being adjusted and retested.
- Stated: push the schedule to finish within July.
- Stated: proposal to test whether the doctor can decide the confidence level, for example a suggest mode.

## DOC-10 · Untitled note · created 2026-06-22

- Stated: an internal chat note asks whether the 2-point and 3-point dish coordinate calculation has been confirmed or still needs verification.
- Stated: the counterpart expects screen and instruction changes. Open question: is the optional screen (third point) included? If changed, wait for the instruction; if not, a UI mockup will be sent for confirmation. Inference: the counterpart is the customer-side contact.

## DOC-11 · ASD.LC meeting summary · 2026-06-24

- Stated (A-1): the AI sometimes still detects PN on embryos already in cleavage, possibly taking a blastomere structure for PN and labelling it 1PN or 2PN. FJS / ASTEC will investigate and reply.
- Stated (A-2): new feedback function in the Chronos Viewer: edit polygons and annotations on loaded data, send to the cloud, the receiver confirms directly. Nearly finished. A user guide follows after the environment set-up.
- Stated (B-1): the new monitor shows full screen with the same embryo size as NEXT, so no layout change. Some delivered sites still show a grey area at the bottom. ASTEC updates the display configuration of all sites during periodic maintenance, tracked by a list.
- Stated (B-2): Mock Oocyte, fifth prototype: clearly better (more uniform size, closer shape and colour, handling close to a real oocyte, freezing and ICSI results look good). To improve: slightly light, slight sticking, lifetime, durability, storage solution, colour fading, storage and usage guide, mass-production stability. ASD.LC suggests criteria such as mass, sinking behaviour, size uniformity, roundness, colour, pipette feel, durability, stickiness, solution and colour stability.
- Stated (B-2-2): ASD.LC sees the EVOCOM product (non-uniform size, feel far from a real oocyte, very low price) and Mock Oocyte (near-real size, high uniformity, realistic feel, training and ethical value) as two different directions. The core value is not low price.
- Stated (B-3): before commercialisation, define quality and acceptance standards, per-lot evaluation, durability, shelf life, storage conditions and guides. Evaluation depends on experienced people today; quantitative criteria are needed. ASD.LC can support per-lot checks.
- Stated (B-4): ASTEC meets the manufacturer and material supplier, with ASD.LC wanting the ASTEC representative to join. Points: material, storage solution history, colouring method, fading, elasticity, durability, storage conditions, shelf life.
- Stated (B-5): if Windows Update reboots the Viewer PC at night, it stops at the login screen and Image Intelligence / Viewer does not restart, which affects monitoring. ASTEC: the password policy has a security reason. Options: limit automatic restarts, control update timing, automatic login, automatic start of the Viewer, balance of security and continuous operation.

## DOC-12 · Meeting with the ASTEC contact · 2026-07-17

The same meeting as M2 in [2026-astec-fjs-asdlc.md](2026-astec-fjs-asdlc.md). Points stated here that add to it:

- Stated: the transcript was recorded with errors and checked against handwritten notes.
- Stated: KIDScore is not a high priority. iDAScore-like automatic scoring is the priority to study. Bovine and mouse trials: ASTEC supplies sample data, FJS runs the current model, then decides to reuse, fine-tune, build per-species models or adjust the UI.
- Stated: ASTEC expects TL4 data gradually from a partner facility.
- Stated: two work streams: new development (AI, roadmap, UI/UX, cloud, score, next-phase estimates and contract) and current operation and maintenance. TL5 is a concept only. The action table covers FJS AIIC, the FJS application team and ASTEC items.
- Inference (noted in the source): the garbled terms most likely mean ICM and TE. No model named "TPE" is confirmed.

## DOC-8 · TL4 weekly report · entries 2026-06-16 to 2026-11-19

- Stated (06-16 to 07-02): AutoSearch for single wells and snake search for multiple wells coded. AutoSearch on all wells tested on the TL4 machine and merged with Khối 3. Focus stacking investigated and coded. Error responses of image processing standardised. Motor initial speed and speed read / write fixed. A new AutoFocus type (3 peaks: well bottom, embryo, well edge) on trial.
- Stated (07-16 to 09-09): AutoSearch refactored. Image quality metrics coded and reported to ASTEC. Tone curve coded. Event log for AutoSearch and AutoFocus added. Motor alarm reset implemented after investigation on the customer machine. Automatic motor move mode by distance. XYZ motor technical document in progress. Joint test and bug fixing with Khối 3.
- Stated (09-24): TL4 application deployed on the ASD.LC machine. Well detection, embryo detection and well position update continue and log on error instead of stopping. AutoSearch: temporary handling so it does not fail midway; to investigate automatic retry of failed wells, a coordinate reliability check, and a redesign of the inherited flow. AutoFocus: ASD.LC center-slice evaluation used. Few cases far off (focus on the well edge). Most off by 1–2 slices (test spacing 2 µm, real use 5–10 µm). Offsets of 4–5 slices to be adjusted.
- Stated (10-01): test round 1: about 67 % off by 1–2 slices (acceptable for ASD.LC). 3 slices or more to be adjusted. Khối 3 reported unit test in early December and CT in February 2027. An instruction change expected in October, possibly to the year end. New AutoSearch flow: a wrong search well is skipped and AutoSearch continues. New AutoFocus merged with AutoSearch on 14/10 for test round 2 on the ASD.LC machine.
- Stated (10-08, 11-05): new AutoSearch flow coding, new embryo detection proposal. AutoFocus adjusted to ASTEC's sample code, then Membrane (ASTEC) versus a new OpenCV algorithm (FJS). Waiting for the Phase 2 evaluation from ASD.LC.
- Stated (11-19): AutoSearch uses a new embryo detection with a light AI model (YOLOX), falling back to the new AIIC OpenCV algorithm when the model does not work. AutoFocus uses a new AIIC algorithm based on ASTEC's earlier membrane approach. Bug fixes for test phase 3 at ASD.LC.
- Stated (06-24, undated notes): ask whether embryo imaging can be tested at ASD.LC. Split into 2 test cases and collect and classify test cases.

## DOC-14 · Feedback quotation · created 2026-10-27

- Stated: holds only a link to a shared spreadsheet (omitted). No other content.

---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-kb-tl4-autofocus]
---
# AutoFocus

Behaviour of the delivered TL4 software as read by FJS (source of December 2026), with the design documents where they agree. Differences with the old design: [design-vs-software](design-vs-software.md). Code-level detail stays in the code repository.

This page covers the anchor AF, the embryo AF and the manual [AF] buttons. Related pages: [autosearch](autosearch.md), [continuous-z-capture](continuous-z-capture.md), [settings-ini](settings-ini.md), [errors-messages](errors-messages.md), [xyz-stage-motor](xyz-stage-motor.md). Terms: [imaging glossary](../../shared/knowledge/glossary/imaging.md), [stage and motor glossary](../../shared/knowledge/glossary/stage-and-motor.md).

## Owners and method names

- AF scan and embryo AF: **AIIC**. UI [AF] buttons and the manual-control session: **Khối 3**.
- Source priority: latest software > old AIIC Excel ([vn-imageproc](external-docs/vn-imageproc.md)) > Pulstec documents ([ds610](external-docs/ds610.md), [ds652](external-docs/ds652.md), reference only).
- Embryo-AF methods and owners (decision of the PL-BrSE, 2026-11-16):

| Method | Original term | Setting value `[JustFocus] EmbryoFocusMethod` | Owner | State |
|---|---|---|---|---|
| Membrane (new) | membrane mới | 0 (default) | AIIC, modified from ASTEC's membrane method | runs by default |
| Membrane-edge (old) | membrane cũ, 膜エッジ法 | 1 | ASTEC | runs only when the value is 1 |
| Envelope | Center Slice 法 | — | AIIC | no longer called by the application (since mid-November 2026) |
| Laplacian | — | — | AIIC / common | anchor AF, manual AF, embryo-AF fallback |

- This replaces the labels of 2026-11-09 ("0 = Center Slice 法 = AIIC, 1 = 膜エッジ法 = ASTEC"). Old names still appear inside the software comments (see C-01, C-02 and C-171 in [design-vs-software](design-vs-software.md)).
- Inference (high): Envelope is the same method as Center Slice 法.
- The value of `EmbryoFocusMethod` on the machines is not known. Inference (high): when the key is absent the software uses 0 = Membrane (new).

## Terms (keep distinct)

- **Just focus**: the generic best-focus index found on a focus curve.
- **Center slice**: the embryo centre slice found from the embryo outline (membrane). The embryo AF adopts it as the AF Z. The log calls it "Best Focus" in one line only.
- Focus measures are different calculations: Laplacian variance; adjacent-pixel difference (隣接画素差); Center Slice 法 normal sharpness; membrane-edge contour sharpness and region line strength.

## Where AF runs

Z speed for all scans: 40 µm/s (`AF-ContinuousZSpeedUmS`).

| # | Caller | Method | Slices × pitch (default) | Window | Frame period |
|---|---|---|---|---|---|
| 1 | AutoSearch anchor 1 and anchor 2 | standard AF, Laplacian (`DishCheck-Slice`, `DishCheck-Thickness`) | 11 × 5 µm | Z ± 25 µm | 125 ms |
| 2 | AutoSearch per well, when `Enable_WellAdjust-Z` = 1; runs **after** well detection and centre correction, at the corrected XY | embryo AF (fallback Laplacian) | pitch `AutoFocus3Peaks-Thickness` 2 µm → dish A 61, dish B 85 slices | A: Z − 20 … Z + 100 µm; B: Z − 20 … Z + 148 µm | 50 ms |
| 3 | [AF] on the AutoSearch anchor screen (AT FOCUS), the Image Check screen and the Factory / Maintenance / User well-search screens | standard AF, Laplacian, INI defaults (`AutoFocus-Slice` 20 → 21) | 21 × 5 µm | Z ± 50 µm around the current position | 125 ms |
| 3b | [AF] on the AutoSearch position screen and Manual Search ① / ② | embryo AF, as row 2 | as row 2 | as row 2, around the registered Z (see below) | as row 2 |
| 4 | Time-lapse, pause search | none — the Z per well comes from AutoSearch | — | — | — |

- Takt-time time-lapse ([continuous-z-capture](continuous-z-capture.md)): the adjacent-pixel difference only picks the image used for well / embryo detection. Z is not changed.
- With a 10 µm pitch (machines whose `TL-4.ini` still holds 10, see below) the embryo AF uses 13 / 17 slices, window up to Z + 140 µm for dish B, period 250 ms.
- Base position of row 3b: XY = current, Z = the registered Z of the view if > 0, else the current Z. The Manual Search ① / ② screens set the registered Z (the user well position). The AutoSearch position screen no longer sets it (source of 2026-12-01), so its [AF] bases on the current Z unless a registered Z was set elsewhere.
- The Factory / Maintenance / User well-search [AF] scanned around the registered Z of the page from 2026-11-04; since the source of 2026-11-18 it scans around the current position.

### AF image output

- AutoSearch can ask the AF to keep every slice frame. It does so when `TL-4.ini [PARAM] Enable_AS-UseAfImage` = 1 (default), for the anchors and for each well.
- Frames are kept only when slices × frame size ≤ 1 GiB (checked on the first frame).
- The returned image is the frame of the best slice, shot at its nominal Z (without the `AfCalibSlice` correction).
- Manual and UI AF do not ask for it.
- AF slice images are never saved or stacked. Debug images are switched off in every delivered build.

### Use of the result

**Anchor 1**
- Success → Z := just focus → the AF image is used directly (flag = 1; the Z move is deferred to a later re-capture), or Z move + capture → dish and well location.
- Failure, anchor 1 is the dish-detect well → AutoSearch stops (except the dish-detect fallback search).
- Failure, anchor 1 is not the dish-detect well and `Enable_AnchorAdjust-AS` = 1 → anchor 1 NG, error image, no detection or centre correction, the theoretical Z is kept for the adjust screen, the search goes on to anchor 2. The AF failure is also written as an anchor event.

**Anchor 2**
- Failure with `Enable_AnchorAdjust-AS` = 0 → stop.
- Failure with `Enable_AnchorAdjust-AS` = 1 → one retry from the theoretical position; if it fails again the anchor is failed and the theoretical Z is kept. Details: [autosearch](autosearch.md).

**Per well**
- The well Z is overwritten with the AF result **before** the success check.
- Failure → well status "no well found".
- After a failure the Z is the scan-window centre, not the input Z: well Z + 40 µm (dish A) / + 64 µm (dish B) at the default 2 µm pitch. With Anchor Adjust = 1 this Z is stored for the failed well (see C-10 in [design-vs-software](design-vs-software.md)).
- Calculation with the defaults: bottom = Z − `AF-Padding` 20 µm; slices = (`AF-BottomToWell` 80 / 130 + 2 × 20) ÷ 2 = 60 → 61 / 85; centre = bottom + 2 × ⌊slices / 2⌋ µm. The embryo AF moves the reference Z to this centre before the scan, and a failed result starts from it. Only `AutoFocus3Peaks-Thickness` ≤ 0 keeps the input Z.

**Manual / UI [AF]**
- XY move first. If the XY move fails: no AF, stage unchanged.
- Then AF → Z := result → capture, also when the AF failed.
- Z after a failure: the input Z for the standard AF; the scan-window centre for the embryo AF.
- Live view is started only if it is not already running, and stopped after the capture under the same condition. If the Z move to the focus Z fails: result false, no capture.
- Position and image go to the UI only on success. Failure → dialog MSG030216 "Search reference position AF execution error" (Caution, auto-clear), also for XY / Z move failures.
- The manual-search end screen updates the Z spin box and the well position after AF. The Factory screen writes the Z into its spin box.
- Image Check: one well, the slider well, or the "all wells" checkbox → AF on each selected well in turn at its current position. Inference (medium): "all wells" stops at the first failed well.
- The manual XY move lowers Z to 200 steps before an XY move > 22 mm and puts it back, and refuses XY when Z > 3 mm ([xyz-stage-motor](xyz-stage-motor.md)).

## Continuous-Z scan (standard and embryo AF)

1. **Init.** Result = fail, Z = input Z. Slices / pitch not given → `AutoFocus-Slice` / `AutoFocus-Thickness`. An even slice count gets + 1.
2. **Check.** Slices or pitch ≤ 0, or `AF-ContinuousZSpeedUmS` ≤ 0 → MSG041206 (+ ComLog "Just Focus Parameter Error" in a dish search). No stage or camera → MSG040102.
3. **Window.** Start Z = Z − (N − 1) × pitch / 2. Z axis range = 0 … 10000 steps × 0.25 µm = 0 … 2500 µm.
   - Slices below the axis are dropped (the start moves up by whole pitches); slices above it are cut.
   - A warning "Autofocus range is limited to the Z axis range" gives the requested and the real window.
   - Only when fewer than 3 slices remain → MSG041206 and AF fails.
   - So the real window can be shorter and off-centre. Before the source of 2026-12-01 any overflow failed the AF.
4. **Camera.** Free-run starts if not running; capture mode; Z → start; light on; wait ≤ 2000 ms for a fresh frame, timeout → MSG041200.
5. **Speed.** Z acceleration / deceleration = jog values (≤ 0 → defaults); speed 40 µm/s = 160 Hz, start speed = top speed → constant speed. A failure to set acceleration is only logged. Frame period = round(pitch ÷ speed × 1000) ms: 2 µm → 50 ms, 5 µm → 125 ms, 10 µm → 250 ms.
6. **Scan.** Continuous Z move forward. For each slice:
   - copy of the **latest free-run frame** (no trigger); empty → MSG041200, stop;
   - the actual Z is read right after the copy and stored (the measured Z is used for the result); a read failure → MSG041202 and AF fails;
   - when the measured Z reaches the axis upper limit, the remaining slices are not shot (the continuous move does not stop by itself), so fewer slices than requested can be used;
   - the focus score is computed in the background (≤ 4 threads, ≤ 8 pending);
   - the embryo AF also keeps the grey image when size × slices ≤ 1 GiB.
7. **Stop.** Z stops, acquisition is restored, light off, scores collected.
8. **Estimate** (see below) → Z [step] = linear interpolation between the **measured** Z of the 2 slices around the best index, + `AfCalibSlice` [steps]. The sign follows the scan direction; the scan is always forward, so it is always "+". Index not finite or outside the stack → fail. The result Z is clamped to the Z axis (warning "Best focus Z … is out of the Z axis range"); before the source of 2026-12-01 it was not clamped.
9. **Exception** → MSG041207 / MSG041208 / MSG041209 + clean-up (stop Z, restore camera, light off).

- Example (manual AF): Z 5000 steps (1250 µm), 21 × 5 µm → 1200 … 1300 µm, about 2.5 s; best index 10.4 → 1252 µm = 5008 steps.
- A fresh-frame timeout, an empty frame or an exception also marks the search capture as failed, so the camera is not kept.
- MSG041202 "Image process processing failed" is written when the Z move to the scan start fails, the continuous Z start fails, or a measured Z is missing.

## Z upper limit warning on the well-search setting screens

- The software computes the largest base Z for which the embryo-AF scan of the dish type (same window formula, inputs `AF-BottomToWell-A/B`, `AF-Padding-A/B`, `AutoFocus3Peaks-Thickness`) still ends inside the Z axis.
- Only the Factory / Maintenance / User well-search screens use it, with the dish type from the settings:
  - Z ≥ 9900 steps → "Z position has reached %1 (Z-axis limit: %2). Auto focus will fail during dish-in."
  - Z above the computed limit → "… Auto focus may fail during dish-in."
- Each level is shown once until Z drops below it. The Z can still be saved.

## Embryo AF window

- Dish type = the task value, else the setting. 25-well dish (dish A) → `AF-BottomToWell-A` / `AF-Padding-A`; otherwise the -B keys.
- Pitch = `TL-4.ini [PARAM] AutoFocus3Peaks-Thickness`, default **2 µm** (10 µm in builds of 2026-11-04 … 2026-11-13). ≤ 0 → MSG041206 + ComLog, Z kept.
- Slices = (BottomToWell + 2 × Padding) ÷ pitch (integer, even → + 1): 2 µm → A 120 / 2 = 60 → 61, B 170 / 2 = 85. At 10 µm: A 13, B 17.
- Bottom = max(Z − Padding, 0). The scan runs upward from the bottom: A bottom … + 120 µm, B … + 168 µm at 2 µm (+ 160 µm at 10 µm).
- Scan time at 40 µm/s: A about 3 s, B about 4.3 s, whatever the pitch. The frame period drops from 250 to 50 ms at 2 µm.
- This window replaces the old design "well-edge just focus − 120 µm" (see C-04).
- Inference (high): `TL-4.ini` is fully rewritten at application exit with every known key. A machine that ran a build of 2026-11-04 … 2026-11-13 has `AutoFocus3Peaks-Thickness=10` in its file and keeps 10 µm. The 2 µm default applies only to a new file or one without the key (see C-03).
- Inference (medium): Laplacian scoring takes about 95–99 ms per 2048² slice. At 50 ms per slice the capture loop may wait for pending scores while Z keeps moving, so slice spacing is less even (the result uses the measured Z). Retained grey frames: 61 / 85 × about 4 MiB → about 250 / 340 MiB, below the 1 GiB limit. Resource and stability test item; not measured.

## Focus measures and peak estimation

| Measure | Calculation | Used by | Peak estimation |
|---|---|---|---|
| Laplacian | grey → Gaussian blur σ 1.0 → Laplacian, kernel size 3 → variance over the whole image | anchors, manual AF, embryo-AF fallback | moving average ± 1 → first maximum; peak ≤ 1e-12 → MSG041203, fail; parabola fit over ± `FittingDataSize`; fit outside the stack → MSG041203, integer peak, **still success** |
| Adjacent-pixel difference | (Σ\|ΔX\| + Σ\|ΔY\|) / pixels; differences ≤ `BrightnessDifference` count 0 (only when the threshold is > 0) | takt-time detect image | local peak search (index 3 … N − 4, score > 0.01, above 3 neighbours on each side, ≥ 2 % over the lower neighbour; none → global maximum; ≥ 3 peaks → first / last dropped); parabola; result outside 0 … 2N → MSG041203, integer peak, **fail** |

- Parabola fit: window [peak − n, peak + n], clipped to the stack. Fewer than 3 points, a flat or upward parabola, or a vertex shift > n → integer peak; else peak + shift.
- Half-window n: Laplacian and adjacent difference = `FittingDataSize`; Center Slice 法 = 2; membrane-edge contour = 1.
- The AF score is the raw Laplacian variance (empty image → −1, clamped to 0 in the estimate).

## Embryo AF methods

Embryo AF tries the selected method on the retained grey slices. The result is adopted only if the method succeeds and the centre slice is finite and inside the stack. Otherwise the Laplacian curve is used: when the images were not retained (over 1 GiB), the method failed, or the centre is out of range. The log then writes one warning "Embryo center slice is not available. Fall back to Laplacian: reason=…" and the Laplacian result.

| Method | Idea | How the embryo outline is found | Score per slice |
|---|---|---|---|
| Laplacian | sharpness of the whole image | none | Laplacian variance |
| Membrane-edge (old) | focus on the membrane edge, embryo assumed to be a circle | circle by edge voting on **one reference slice** (radius 220–400 px) | contour sharpness (median over 720 angles of the edge strength in a ring 0.88–1.12 R); fallback: line strength in a 450 px disc |
| Membrane (new) | same circle and scoring, made robust for large or blurred embryos | circle searched on **all slices** (coarse every 3rd slice → fine); the well rim removes or down-weights edges near the well wall; circles without the embryo mass are penalised; the reference-slice circle is kept when good enough (coverage ≥ 0.60); large circles (radius ≥ 500 px) get looser curve gates | as the old method |
| Envelope | no circle assumption: follows the real outline (zona / envelope) | zona outer / inner = closed loop in polar coordinates (360 angles, dynamic programming) + ellipse fit; embryo envelope = 720-angle loop used as is | sharpness along the normal at 128 points on that outline |

### Locating the embryo (both membrane methods)

- Detail energy at 1/8 scale, blurred σ 1.5. Dark areas (background < 0.5 × median) set to 0, values capped at the 0.97 quantile.
- The position map uses only every 3rd slice.
- Reference slice = the maximum of a ± 1 moving average of the detail amount in a radius-45 disc over all slices.

### Membrane-edge (old), value 1

1. Locate the embryo.
2. Find the cytoplasm circle by edge voting on the reference slice: 1/4 scale, top 6 % Sobel edges, radius 220–400 px, prior 330 ± 80 px. No circle → region measure only.
3. For each slice (slices with mean grey < 10 are dropped):
   - **contour** = median over 720 angles of the maximum \|second derivative\| in [0.88 R, 1.12 R];
   - **region** = mean Hessian line strength in a 450 px disc.
4. Contour curve: moving average ± 1 (± 3 when pitch < 1.5 µm) → parabola ± 1 → − 1.55 µm offset.
5. Region curve: half-window max(1, round(4.0 µm ÷ pitch)) → centre of the 70 % width + 4.0 µm (no parabola).
6. The contour result is used when a circle was found and the curve is reliable: prominence (peak ÷ median of the smoothed curve) ≥ 2.5, FWHM 8–24 µm, second peak < 0.5 of the main peak at ≥ 10 µm distance. Otherwise the region result is used.
- A contour score of −1 counts as 0 and the slice is kept. Only a negative region score excludes the slice.
- All parameters are fixed in the software (not read from an INI).

### Membrane (new), value 0 (default)

1. **Well circle** by a Hough transform on the middle slice (grey at 1/8 scale, Gaussian σ 2, radius 700–1150 px, first circle; none → no well used).
2. **Locate the embryo** with that well: energy outside the well-wall band is dropped and the centre is kept at least 60 px inside the well rim.
3. **Well circle again** on the reference slice; it replaces the first one only when valid.
4. **Embryo circle**:
   - (a) circle on the reference slice with the old parameters, but with the well: edges < 60 px inside the rim are dropped, 60–240 px down-weighted, the circle must lie ≥ 60 px inside the well, centre search ≤ 0.55 R from the well centre. Edge coverage ≥ 0.60 → adopted. So the result is not identical to the old method, which uses no well.
   - (b) otherwise a coarse search on every 3rd slice + the reference slice (1/8 scale, dark slices skipped): radius 220–700 px, centre ≤ 180 px from the located centre and near the well centre (≤ 0.55 R) or, without a well, near the image centre (≤ 500 px). Candidates are ranked by votes × texture × coverage² × size prior × share of the texture blob inside the circle (power 3), weighted by the distance to the reference slice (exp(−(Δslice / 0.40 N)²)).
   - (c) fine search on the best slice: 1/4 scale, radius ± 15 %, centre ± 48 px.
   - (d) the new circle is adopted only if its quality (coverage × blob overlap) is at least 0.05 above the circle from (a); otherwise the circle from (a) is kept.
   - No valid coarse or fine circle → the circle from (a) is used even with coverage < 0.60; no circle from (a) either → the best coarse candidate.
5. **Curves** as in the old method. The contour result is also accepted for a "large circle": radius ≥ 500 px, prominence ≥ 2.5, FWHM 8–50 µm, second peak < 0.7.
- Fails when pitch ≤ 0, fewer than 3 images, the embryo is not located, or fewer than 3 valid curve points. Exceptions inside the method give no message, only the Laplacian fallback.
- All parameters are fixed in the software (not read from an INI).

### Envelope (Center Slice 法), not called

- Kept in the software and used only by tests. It was the AIIC port of an evaluation notebook.
- Steps: locate the embryo → outline on the reference slice only (crop half-size 872 px; zona outer radius 360–760 px; zona inner 0.68–0.94 × outer; envelope 0.25–1.0 × inner, 720 angles, the loop itself is the envelope) → normal sharpness at 128 points, slice score = mean → dark slices (mean < 10) dropped, fewer than 3 valid → fail → moving average ± 3 → parabola ± 2 → + 0.17 µm offset. Curve quality is logged only, there is no quality gate. Since mid-November it also tracks the contour per slice and re-selects the reference slice near the focus peak up to 2 times.
- Its `ImageProcessing.ini [CenterSlice]` section (87 keys, out-of-range values reset to defaults) has **no effect on AF**. The section is written when `ImageProcessing.ini` is missing and is not written to ComLog.
- Inference (medium): its defaults were tuned for a 2 µm pitch ("~14 µm window at 2 µm"), while the embryo AF scanned at 10 µm when they were set.

### Accuracy figures (Phase 2)

Figures kept as the KB values by decision of the PL-BrSE (2026-11-19: "keep the 17/11 figures"). FJS report 2026-11-17, 1,111 cases, share of cases within ± n slices:

| Method | ± 1 slice | ± 2 slices | ± 5 slices | MAE |
|---|---|---|---|---|
| Envelope | 21.4 % | 58.8 % | 87.9 % | 2.69 |
| Membrane-edge (old) (ASTEC) | 77.7 % | 79.0 % | 83.3 % | 2.26 |
| Membrane (new) (AIIC, final 16/11) | 87.3 % | 92.1 % | 95.2 % | 1.09 |

- Membrane (new) time: 3.8 s per well vs target < 3.6 s. Inference (medium): the 3.6 s target (ASTEC, 2026-11-04) is for the time-lapse capture cycle, while embryo AF runs in AutoSearch, so the comparison may not apply.
- Per embryo stage (≤ 2 µm): expanded blastocyst Membrane (new) 60.4 %, Membrane-edge (old) 17.5 %; other stages ≥ 92 %. Phase 2 stage labels are a provisional AI classification allowed by ASTEC.
- Earlier FJS report (2026-11-11, exact / ± 2 slices): Membrane 75.3 / 79.0 %, Envelope 21.4 / 74.3 %. FJS noted the ground truth is biased toward Membrane. Which membrane value that report ran is not stated.
- ASTEC asked (2026-11-25, "Just Idea") about an AutoFocus AI that covers a 10 µm pitch.

## AI embryo detection and AF

**Short answer: the AF calculation does not use AI.** The AI detector (YOLOX-Nano, ONNX; `[EmbryoDetection] DetectMethod` = 2, default) only decides "embryo / no embryo" on an image. AF never reads the AI result. In one place, AutoSearch, the AI reads the image that AF produced.

| Flow | AF | AI | Link |
|---|---|---|---|
| AutoSearch per well (`Enable_WellAdjust-Z` = 1): capture at the grid Z → well location + centre correction → AF → embryo detection | embryo AF at the corrected XY → Z := result; no AF when no well was found | on the AF best-slice image (`Enable_AS-UseAfImage` = 1, no Z move, no capture); else a capture at the AF Z; detection on the whole image | AF → AI, one-way. AI sets only the well status (with / without embryos) and the ComLog "Embryo Detection" line. Z is not changed, no AF retry. |
| Embryo AF itself | membrane method on the slices | none | embryo position comes from the structure-based locator |
| Anchor AF, manual [AF] | standard / embryo AF | none | — |
| Time-lapse | no AF | an in-focus check (Laplacian ÷ mean brightness ≥ `[WellDetectionEx] MinFocusScoreDishA` 0.066 / `MinFocusScoreDishB` 0.074, not AI) picks the detect image; then well check and embryo detection | result → error / skip handling, not Z |
| Takt-time time-lapse | adjacent-difference just focus picks one image | detection on the centring image first; on the just-focus image only when the first is not "well and embryo" | result → error / skip handling |

- AI load failure → MSG04120B / MSG04120C / MSG04120D, detection falls back to the tangential method. This does not affect AF.
- The time-lapse flows always run the well check first (one well, no other well in view, ≥ 0.70 of the circumference visible), then embryo detection.
- Detection benchmark (FJS, 2026-11-03, 23,597 Phase 2 images): AI F1 1.000, new OpenCV 0.875, FindContour 0.694.
- AI embryo detection is enabled on the machine (user, 2026-11-06). Which machines and their INI value: not confirmed.

## Parameters (AF only)

Full table: [settings-ini](settings-ini.md). No AF key is range-checked on read; limits come from run-time checks. The INI is read once at start.

| Key | Default | Effect |
|---|---|---|
| `TL-4.ini [PARAM] AfCalibSlice` | 0 | added in **steps** (0.25 µm) after the interpolation, always "+"; not clamped. The documents give µm ([ds651](external-docs/ds651.md) 7.13, [vn-imageproc](external-docs/vn-imageproc.md) §9.1): a value of 5 now corrects 1.25 µm (see C-07) |
| `AF-ContinuousZSpeedUmS` | 40 µm/s | Z speed (× 4 → Hz) and frame period; ≤ 0 → MSG041206; > 2500 is rejected by the stage, the result is not checked |
| `AF-BottomToWell-A` / `-B`, `AF-Padding-A` / `-B` | 80 / 130, 20 / 20 µm | embryo-AF window (A = 25-well dish) |
| `AF-BottomToWell-C`, `AF-Padding-C`, `AF-WellToEmbryo-A/B/C` | 0, 0, 120 / 120 / 0 | read, logged and saved only — no effect (see C-08) |
| `AutoFocus-Slice` / `AutoFocus-Thickness` | 20 / 5 µm | manual AF |
| `AutoFocus3Peaks-Thickness` | 2 µm | embryo-AF pitch; ≤ 0 → MSG041206, Z kept (see C-03) |
| `DishCheck-Slice` / `DishCheck-Thickness` | 11 / 5 µm | anchor AF |
| `Enable_WellAdjust-Z` | 1 | per-well embryo AF on / off |
| `Enable_AS-UseAfImage` | 1 | AutoSearch uses the AF best-slice image for detection |
| `ImageProcessing.ini [JustFocus] BrightnessDifference` | key missing → 0 (no threshold); out of range → 5 | adjacent-difference threshold |
| `[JustFocus] FittingDataSize` | key missing → 1; out of range → 3 | Laplacian / adjacent-difference parabola half-window. The installer baseline expects 3, so a machine whose INI matches the baseline uses 3 (see C-50) |
| `[JustFocus] EmbryoFocusMethod` | 0; other values → 0 | 0 = Membrane (new), 1 = Membrane-edge (old) |

- ComLog writes the `[JustFocus]` values (focus differential, fitting size, embryo focus method).

## Errors and logs

Messages: [errors-messages](errors-messages.md).

- **Event log only**:
  - MSG041206 — parameter error, or fewer than 3 slices inside the Z axis;
  - MSG041202 — Z move / continuous Z start / measured Z failure;
  - MSG040102 — no camera or stage;
  - MSG041200 — no fresh frame, empty frame, empty curve;
  - MSG041203 — Laplacian curve all about 0, fit out of range;
  - MSG041207 / MSG041208 / MSG041209 — exceptions.
- **Dialog**: MSG030216 "Search reference position AF execution error" (Caution, auto-clear) for a manual AF failure, including XY / Z move failures. AutoSearch AF has no dialog of its own; the well gets "no well found" or an error image.
- **ComLog**:
  - anchor AF (dish-detect anchor only): "Detect Well Edge" Step1 / Slice / Calculate Focus Composition / Just Focus;
  - embryo AF: "Auto Search Well Detail" Slice / Well-r:c / Focus / Just Position Z. Just Position Z = the interpolated measured Z + `AfCalibSlice`, clamped to the Z axis;
  - scan lines: the slice list with the measured Z of each slice, `SliceNominal` (nominal Z = lowest scan Z + step × index) and `SliceRange`;
  - the well-detect / centre lines (done before AF) are written after the scan-range line.
- Inference (medium): manual AF writes no ComLog.

## Open points

- The AutoSearch position screen no longer sets the registered Z, so its [AF] bases on the current Z. Is this intended? Inference (medium): the software itself warns that a current-Z base makes the window drift on repeated runs. Confirm: AIIC.
- The well-search warning at Z ≥ 9900 says "Auto focus will fail during dish-in", while the AF now cuts the window and fails only below 3 slices in range. Which text is meant? Confirm: AIIC.
- Per-well AF failure leaves Z at the scan-window centre (+ 40 / + 64 µm), not the input Z; with Anchor Adjust = 1 this Z is stored (see C-10).
- The AF Z is decided before and without AI. When AI says "no embryo" the AF Z is still stored for that well. The fix "no embryo → well-bottom Z" is not implemented (see C-09). Whether the AI result should change Z is not decided.
- With `Enable_AS-UseAfImage` = 1 embryo detection judges the AF slice shot at its nominal Z, not an image at the AF result Z (which includes interpolation and `AfCalibSlice`). For AIIC.
- `AfCalibSlice`: unit is steps in the software, µm in the documents; the sign follows the scan direction, which is always forward; not clamped. Confirm with AIIC (see C-07).
- `AutoFocus3Peaks-Thickness` default 2 µm (61 / 85 slices) vs 10 µm in the design: intended? Change the machines (see C-03)? Confirm: AIIC.
- `AF-WellToEmbryo-*` and the -C keys are read but unused: remove or use (see C-08)?
- Acceptance threshold Membrane (new) vs Membrane-edge (old) is not defined. Is dropping Envelope from the application final? Design names and software comments need the new names (C-02, C-171). Confirm: AIIC.
- Inference (medium), from the processing path only: the well filter and centre limit of Membrane (new) may explain its slightly higher MAE than Membrane-edge (old) on early stages (e.g. zygote 0.31 vs 0.00 µm). Confirm: AIIC.
- Direction (PL-BrSE, 2026-11-25, plan only): re-run AF during time-lapse after some time, with the method chosen per embryo stage / hour range (ranges not set). First step: classify all existing images by stage.
- Centre-slice end-of-stack bias: a ± 1 moving average uses only 2 points at the stack ends, so a peak one slice from an end moves to the end slice. Found on Envelope (no longer used by AF). Not checked whether the moving average of the membrane curves has the same effect (see C-11).
- The embryo locator builds its position map only from every 3rd slice: if those slices are dark it fails even when other slices are bright. A dark slice can also become the reference slice when bright slices are isolated (see C-11).
- The real slice period is the wait time + grab / queue / Z read, so nominal Z drifts with the index. Since 2026-11-04 the result uses the measured Z; the remaining read delay depends on direction and is what `AfCalibSlice` corrects.
- Results of the Z speed setting, light-on and Z stop are not checked. The > 1 GiB fallback logs the same way as an embryo-AF failure.
- Out-of-range rule is inconsistent: Laplacian still reports success, adjacent difference fails (with a 2N limit).

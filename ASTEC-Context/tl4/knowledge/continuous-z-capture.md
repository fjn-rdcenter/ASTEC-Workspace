---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-kb-tl4-continuous-z-capture]
---
# Time-lapse capture with continuous Z (takt mode)

Behaviour of the delivered TL4 software as read by FJS (source of December 2026), with the design documents where they agree. Differences with the old design: [design-vs-software](design-vs-software.md). Code-level detail stays in the code repository.

In takt mode the Z axis moves continuously through the slice range of a well and the camera takes each image at a computed time, instead of stopping Z at every slice. This shortens the time per well.

## Owners and sources

| Part | Owner |
|---|---|
| Z plan, scan speed, motor preparation, continuous Z, shot timing, stop Z (DD-STG Q1–Q7) | AIIC |
| Move to well, save-queue wait, camera setting, light, brightness check, just focus, detection, save queue | Khối 3 (context only on this page) |

- Design document: DD-STG sheets Continuous Z (1) Q1–Q4 and (2) Q5–Q9. Pulstec [ds652](external-docs/ds652.md) is reference only. The old AIIC Excel has no such topic.
- Priority: delivered software > old Excel > Pulstec. Decision of the PL-BrSE, 2026-11-09: "everything follows the latest code; documents may be old".
- Related pages: [xyz-stage-motor](xyz-stage-motor.md), [focus-stacking-tone-curve](focus-stacking-tone-curve.md), [autofocus](autofocus.md), [settings-ini](settings-ini.md), [errors-messages](errors-messages.md).

## When takt mode runs

- `TL-4.ini [PARAM] ShortenTaktTime` = 1 (default) → takt capture. 0 → normal capture, Z stops at each slice.
- Variant by `TL-4.ini [PARAM] Enable_WellAdjust-XY` (default 1):
  - 1 → **V1**: well centring before the scan, always scans upward.
  - 0 → **V2**: alternating scan direction, no centring.
- The key is read once when the time-lapse worker starts.
- Only wells "with embryo" are shot.
- Continuous scan is used when:
  - with focus images (focus stacking on and F > 0): the plan is not empty, top Z > bottom Z and a positive minimum gap exists;
  - without focus images: N > 1 slices and T > 0.
- Otherwise Z moves to an absolute position for each shot (same as the fallback, Q7).

## Sequence for one well

V2 is the same except the scan direction and no centring.

| # | Step | Owner |
|---|---|---|
| 1 | Q1 Z plan and scan range first. Then move X, Y and **Z** to absolute positions with retry. Z = scan start = bottom (margin 0) when a scan is planned and the range is inside 0–10000 step, else the well-centre Z. Failure → schedule skipped. Then the move delay (`[OTHER] ShootingDelayMove`, default 0 ms). Z moves before the light is switched on. V1 with centring: first to the registered Z, move delay, well centring, then Z to the scan start + move delay (2 Z stops). | Khối 3 (move) / AIIC (Z plan, scan start) |
| 2 | Save queue: wait until < 96 images and ≤ 2 GiB for the planned count → well camera setting → light on → LED delay → LED timer | Khối 3 |
| 3 | Q1 range check (0–10000 step) | AIIC |
| 4 | Q3 no separate approach move (Z already at the scan start). Stage mode Jog; Q2 speed v; if v differs from the Jog speed, the Z driver speed register 0284h is set to v | AIIC |
| 5 | Q4 start continuous Z forward → the driver polls MOVE every 20 ms (up to 1000 ms) → **then** the scan timer starts | AIIC |
| 6 | Q5–Q6 per shot: busy-wait (200 µs steps) until t_k; top shot: **stop Z first**; capture by software trigger; image Z = planned Z | AIIC |
| 7 | Stop Z if still running, light off → mean brightness (NG → error, well images deleted, schedule skipped) → just focus from the focus curve → well detection then embryo detection → save queue | Khối 3 (algorithms AIIC) |

## Z planning (Q1)

Units: steps, Z = 0.25 µm/step.

- Inputs per embryo stage (1Cell … blastocyst): N slices, T µm, F focus images, D µm. P = well-centre Z [step]. Ts, Ds = round(µm ÷ 0.25). c = (N − 1) / 2.
- **Without focus images**: Z_z = round(P + (z − c) · Ts), z = 0 … N−1. Bottom / top = round(P ∓ c · Ts). Files `NN_01.jpg`.
- **With focus images**: S_z = P + (z − c) · Ts. Centre index: F odd → (F+1)/2; F even → F/2 if z < c, else F/2 + 1. Image Z = round(S_z + (b − centre) · Ds), b = 1 … F. Files `NN_BB.jpg`.
- Shots are sorted by Z, then slice, then focus index. Adjacent plans with the same Z are shot **once** and the image is queued for each plan.
- Range: bottom < 0 or top > 10000 step → log "Skip well because continuous Z scan range is out of limit", LED timer stopped, light off, well skipped. No abnormality; the schedule continues.

## Scan speed (Q2) and shot timing (Q5)

- gap = Ts (no focus images) or the smallest positive gap between sorted Z values (with focus images).
- v = max(1, floor(gap × FrameRate × U)) [Hz], limited to 10000 Hz (2.5 mm/s).
  - U = 1 with focus images; U = 0.8 without focus images.
  - FrameRate = `TL-4.ini [CAMERA] FrameRate` (integer, default 22). The INI is read once at start-up; each well uses the value in memory.
- FrameRate ≤ 0 → v = Jog speed of Z from settings (default 10 µm/s = 40 Hz; ≤ 0 → built-in 30 Hz).
- Jog speed is otherwise not used: the "slow down only if Jog is faster than the camera" rule never applies, because speed optimisation is on for both cases.
- Shot time t_k [ms]:
  - with focus images: round((Z_k − Z_start) ÷ (v / 1000));
  - without focus images: round(offset + k × Ts ÷ v × 1000); offset = (bottom − start) ÷ v × 1000 = 0 with margin 0.
- A late shot is taken at once; lateness is not logged.
- **Capture**: snapshot with time-out 400 ms + exposure (twice the longest capture time measured on the machine, about 200 ms, so a late frame is not a failure). Time-out → empty image; trigger acquisition is restarted.
- **Q6 top shot**: Z is stopped first (STOP, wait for MOVE off up to 1000 ms), then the image is taken with Z standing. Stop failure → Z movement failure (MSG040405), the shot is still taken, and one more unchecked stop is sent after the loop.
- **Q7 fallback** (continuous start fails): log "Failed to start Z continuous scan, fallback to per-shot … absolute move". Each shot = absolute Z move with retry, then capture. Move failure → light off, incomplete slices discarded, well images deleted, schedule skipped.
- **Q9 after the scan**: Z stays in Jog mode with the scan speed, stopped just above the top. The next well's absolute move selects Drive / Capture mode again and rewrites the speed register.

## Alternating scan direction (V2)

- Used when `Enable_WellAdjust-XY` = 0. No well centring. Otherwise the same as V1.
- Direction: up when the previous well's scan end Z is nearer the bottom than the top (or equally near), else down. Unknown end Z → up.
- Down: shot plan in descending Z; last image of a slice = focus index 1; last slice = slice 0; scan start = top (+ margin, limited to 10000).
- Without focus images: first-shot offset = |Z of the first slice (bottom when up, top when down) − scan start Z| ÷ v × 1000 ms.
- The end Z is stored when the shot loop of a planned scan finishes, before the brightness check, so it stays valid even if the images are later deleted for a light error. A well without embryo leaves it unchanged. It is cleared at the start of each shooting cycle → the first well of a cycle scans up.
- Stop: Z is stopped at the last plan (top when up, bottom when down). Inference (medium): after a downward scan Z stops slightly below the bottom (deceleration), mirror of the upward case.
- After a downward scan the focus curve, images and Z list are put back in ascending order before the just-focus pick. The timing log records the scan direction (1 = up, −1 = down).
- Discarding incomplete slices uses the last focus index of the scan direction.

## Well centring before the scan (V1)

- Runs when `Enable_WellAdjust-XY` = 1 and the schedule's standard-well dish detection did not end with no result.
- V1 starts from the stored centred XY of the previous centring if still valid, else the registered XY. The Z range of the scan is still computed from the registered Z.
- Order: move X, Y and the **registered Z** → move delay → well camera setting → centring (1–2 shots, at most one XY correction) → Z to the scan start + move delay (skipped if the scan start equals the registered Z) → save-queue wait, light on, LED timer, continuous scan as above.
- Centring shots or detection fail → shoot at the start XY. A stage-move failure (centring move, move back, move to the scan start) → schedule skipped.
- Result: **2 Z stops per well** instead of 1. The scan itself (speed, plan, timing, stop at the top shot) is unchanged. The centring light time counts in the well's LED time; centring images are not saved.
- Timing log (TLTIMING) row `center` per well: duration covers centring and the move to the scan start; `n` = centring shots; `ok` = 1 when centred and the scan-start move succeeded.
- Without centring (key 0, or dish detection with no result) V1 moves straight to the scan start.

## Detection image in takt capture

- V1: detection first on the centring image. If it is empty or the result is not "well with embryo", detection on the just-focus image (log "Detect on the just focus image"). The timing event `Detect` covers both.
- V2: the "centre slice" = captured slice nearest to the registered Z (equal distance → smaller Z; released images skipped). Detection first on it, then on the just-focus image if needed.
- When the fallback runs, error judgement and notification use the just-focus result.

## Camera error vs light error

- Light-on failure before the scan: empty image → camera error (camera not connected); else light error.
- Brightness NG after the scan: 0 valid images → camera error. Otherwise the average of the valid (non-empty) images is checked again: OK → camera error (frames missing); NG → light error. The schedule is skipped in both cases. (Earlier: always light error.)
- An all-empty scan therefore ends as a camera error, not a light error.

## Camera frame rate and exposure

- The camera has a special takt setting (exposure ≤ 40000 µs, frame rate 21.95 fps), but no part of the software uses it. Takt capture uses the normal per-well camera setting.
- Effective camera frame rate = min(INI FrameRate, 21.95), set once when the camera settings are applied. Exposure = per-well value, not limited.
- The Z plan still uses the INI value 22 fps. See C-28 in [design-vs-software](design-vs-software.md).

## Constants

| Item | Value | Note |
|---|---|---|
| U, with focus images | 1 | earlier versions 0.6; the in-repo Khối 3 doc still says 0.6 (C-25) |
| U, without focus images | 0.8 | reason not stated (C-26) |
| Speed optimisation | on, both cases | Jog only when FrameRate ≤ 0 |
| Approach margin | 0 step | earlier 40 step (10 µm); comment still asks for "larger than the backlash", 暫定値 (C-27) |
| Max Z speed | 10000 Hz = 2.5 mm/s | |

- U = 1 and margin 0 are the delivery values (PL-BrSE, 2026-11-09). An earlier AIIC development branch used U 0.4 / 0.6 and kept Jog speed without focus images.

## Example: default 1Cell

N = 11, T = 10 µm; focus F = 3, D = 2 µm; FrameRate 22. Ts = 40, Ds = 8 step; P = 5000 step (DD-STG Q2).

| Case | Delivered software | DD-STG Q2 / BD §4.3 (U = 1 everywhere) |
|---|---|---|
| No focus images: 11 shots, 4800–5200 step, gap 40 | v = 704 Hz = 176 µm/s; shots 0, 57, 114, …, 568 ms → ≈ 0.57 s | 880 Hz = 220 µm/s, ≈ 0.45 s (outdated, C-26) |
| Focus images: 33 shots, 4792–5208 step, gaps 8 / 8 / 24, min 8 | v = 176 Hz = 44 µm/s; ≈ 45 ms inside a slice, ≈ 136 ms between slices → ≈ 2.36 s | same |

- For comparison: FrameRate 11 → about twice the time; FrameRate 0 → Jog 40 Hz = 10 µm/s → about 10 s for the no-focus case.
- Default settings: 1Cell 11 slices × 10 µm; 2Cell … blastocyst 1 slice × 1 µm; focus stacking (深度合成) 3 × 2 µm.
- 深度合成 OFF and N = 1 → no continuous scan. 深度合成 ON (default 3 × 2 µm) → the focus-image plan still has top Z > bottom Z with a positive gap, so the scan runs over the 3 focus images even with 1 slice.

## Errors (Q8)

| Event | Handling | Message |
|---|---|---|
| Z range outside 0–10000 step | well skipped | log only |
| Well move (X, Y, Z to the scan start) fails | schedule skipped | Z communication failure MSG040404 after retries; driver alarm abnormality if the last failure was an alarm; origin-not-preset without retry ([xyz-stage-motor](xyz-stage-motor.md)) |
| Continuous start fails | fallback Q7 | Z movement failure MSG040405 / Z not connected / Z not found |
| Stop Z fails | one more stop after the loop | Z movement failure MSG040405 |
| Capture time-out (empty image) | queued with camera-error flag, counts as brightness 0; timing continues; the slice is stacked with fewer images | camera log |
| Save queue ≥ 4 GiB during the scan | wait while Z keeps running; stop / skip → stop Z, light off | none |

## Move to the well and Z moves

- Long XY move (|ΔX| > 5500 or |ΔY| > 22000 step) or position read failure → Z is evacuated first, then X / Y / Z targets. Long move without a Z target → Z back to its old value.
- Absolute Z move: distance 0 → done, mode unchanged; < 5 step → incremental move. Drive mode cannot be reached for Z (the 0–10000 range is checked first).
- Snapshot: in trigger mode acquisition is stopped and restarted after a time-out (not in freerun); each time-out or trigger-start failure is recorded.
- The captured count includes empty images (focus case: the empty image counts as brightness 0; no-focus case: no brightness, count still + 1).

## Pulstec design vs software

| Topic | Software | Pulstec ([ds652](external-docs/ds652.md), reference) |
|---|---|---|
| Concept | continuous Z, frames at computed times | shoot while Z moves, motor speed matched to frame rate (3.1.4, 3.1.7) |
| Camera rate | plan 22 fps; camera ≤ 21.95 fps | max 21.95 fps with shutter ≤ 40 ms (3.1.9) |
| Speed limit | 10000 Hz = 2.5 mm/s | Z 2500 µm/s (3.1.8) |

## Known risks

- Timing is **open-loop**: no position feedback; late shots are neither detected nor corrected; the real Z is not stored (only the planned Z via the file name). See C-29.
- Inference (medium): t = 0 starts after MOVE is seen (20 ms poll) while the motor already runs at v → the real Z leads by up to ≈ v × 20 ms (≈ 14 step ≈ 3.5 µm at 704 Hz).
- Inference (medium): plan at 22 fps vs camera ≤ 21.95 fps; if capture + processing is longer than the shot interval, later shots are late (higher Z). With U = 1 the focus-image scan has no margin of the frame period; the no-focus scan has ≈ 20 % (U = 0.8).
- Inference (medium): motion blur during exposure ≈ v × exposure (INI default exposure 4500 µs).
- The last shot is taken after a decelerated stop → slightly above the planned top, still labelled top Z.
- The results of setting Jog mode and the speed register are not checked; a failed write is only logged. Inference (medium): the ramp then starts from an old start speed and shots shift.
- Capture failures count as brightness 0. Inference (medium): a few camera time-outs can flag an error and delete the well images.
- A stop-Z failure is not handled further. Inference (medium): the next well move may hit "motor busy" and enter the move-retry chain.
- With V1 centring the well move goes first to the registered Z, then to the scan start (2 Z stops); V2 and schedules without centring go straight to the scan start.
- Inference (medium): with margin 0 and reverse scans in V2, backlash is no longer taken up before the scan → the real Z of the first shots may lag the plan; with U = 1 there is no timing margin. Confirm: AIIC (measurement). See C-27.
- AF uses another mechanism (freerun, `AF-ContinuousZSpeedUmS` 40 µm/s) → [autofocus](autofocus.md).

## Open points

- With focus images, plans with the same Z are grouped and the same image is added to the focus curve once per plan (no de-duplication) → the curve has repeated points. Effect on the just-focus extrapolation not analysed. Confirm: AIIC.
- Real Z vs nominal Z; FrameRate 22 vs 21.95 (DD-STG Open Items 6–7; C-28, C-29). U = 1 is intended (PL-BrSE, 2026-11-09).
- No-focus U = 0.8: the DD-STG Q2 / BD §4.3 figures (880 Hz) need an update; reason for 0.8 not stated (C-26).
- Approach margin 0 while the comment asks for "larger than the backlash" (暫定値); no backlash value known (C-27).
- DD-STG Open Item 12: an out-of-range Z plan only skips the well, with no message to the user. Keep?
- Inference (medium): with the default INI (`Enable_WellAdjust-XY` = 1) takt time-lapse uses V1 + centring (always upward, 2 Z stops, centring shots and delays per well) instead of the alternating V2 of the delivery version, so the time per well grows and the shorter Z travel between wells is lost. Not measured. Confirm: AIIC.
- The special takt camera setting (exposure ≤ 40 ms, 21.95 fps) is never used. Intended? (C-28)

---
type: explanation
owner: quan-nm2
updated: 2026-12-17
sources: [doc:astec-kb-tl4-autosearch]
---
# AutoSearch after dish-in

Behaviour of the delivered TL4 software as read by FJS (source of December 2026), with the design documents where they agree. Differences with the old design: [design-vs-software](design-vs-software.md). Code-level detail stays in the code repository.

AutoSearch (オートサーチ) runs after a dish is put into a drawer. It finds the dish, locates each well, centres it, focuses on the embryo and decides "with embryo" / "without embryo" per well. The result feeds the dish-in screens and the time-lapse schedule.

## Owners and sources

| Part | Owner |
|---|---|
| Search flow, anchors, grid, per-well detection, AF, centre correction | AIIC |
| Dish-in screens, task queue, result handling, failure retry, Manual search | Khối 3 (context only on this page) |

- Split by function, decided 2026-11-02: [project-overview.md](../../shared/knowledge/project-overview.md#tl4-by-function). Khối 3 owns all screens, including Dish-in and the retry that leads to Manual search.
- Per-well flow: Detect Well → Correct Well Center → AutoFocus → Detect Embryo (old flow: AutoFocus first). A failed well is logged, its image saved, and the search continues; one retry after the dish re-fit. ASTEC agreed on 29/09 and 03/11 ([openproject-docs-qa.md](openproject-docs-qa.md)).

- Priority of sources: delivered software > old AIIC Excel ([vn-imageproc](external-docs/vn-imageproc.md)) > Pulstec documents ([ds651](external-docs/ds651.md), [ds652](external-docs/ds652.md), reference only). Decision of the PL-BrSE, 2026-11-09: "everything follows the latest code; documents may be old".
- Design document: DD-ASR (sheets P1–P18, Data Spec, Error Table).
- Related pages: [autofocus](autofocus.md), [settings-ini](settings-ini.md), [errors-messages](errors-messages.md), [xyz-stage-motor](xyz-stage-motor.md), [image-scale-pixel-mm](image-scale-pixel-mm.md).

## 1. Modes at dish-in (Khối 3 screens)

| Setting | Mode |
|---|---|
| AutoSearch on, `Enable_EmbryoDetect` = 1 | Automatic, all wells. Button START or NEXT depends on `Enable_WellConfirmView`. |
| AutoSearch on, `Enable_EmbryoDetect` = 0 | Manual / editable. `Enable_WellConfirmView` = 1: the user selects wells, then AutoSearch runs on them. `= 0`: START, target is Manual search. |
| AutoSearch off | Manual search. After position correction a capture-only search runs (section 10). No task is queued before that. |

- Coming back from the "Manual search ready" state sets Manual / editable / Manual search / NEXT.
- A retry search with AutoSearch on and embryo detection off goes read-only and starts without waiting for NEXT.
- If the search task cannot be booked, the loading overlay closes and the dish-in start booking error is raised (alarm flag set). A failed start of a re-search raises its own warning abnormality instead of the normal dish-in start error. Texts: [errors-messages](errors-messages.md).
- Result to the dish model: drawer not stopped and not a re-search → new dish well information is created; otherwise the existing one is updated.

## 2. What a search task carries

| Item | Set when | Effect in the search |
|---|---|---|
| Capture only | Manual search NEXT / RESEARCH | capture, no detection (section 10) |
| Anchors confirmed | re-search from the anchor-adjust screen | dish detection and anchor search skipped; anchors taken from the task positions; optional 3rd anchor |
| Dish-detect fallback to anchor | `Enable_AnchorAdjust-AS` = 1, no anchor positions, at least one earlier failure on this drawer | a dish-detection failure at anchor 1 becomes an anchor failure instead of an abort |
| Search well positions | optional | empty → user search base position (ユーザー設定「サーチ基準位置」) |
| Dish type | optional | −1 → value from settings |
| Per-well camera settings | optional | gain, exposure, sharpness per well |

- Search camera settings: gain and exposure are always applied; sharpness only when the camera type is not "A".

## 3. Search kinds, dish layout, positions

- "All wells" = 25 wells selected (dish A) or 15 (dish B). Dish type comes from the task if valid, else from settings. The dish type is passed to well detection before any detection, on every path.

| Case | Behaviour |
|---|---|
| Capture only | every well captured and reported "with embryo" (section 10) |
| 1 well | no anchors, per-well flow only |
| Several wells | 2 anchors chosen for the largest row / column spread, grid from anchors |
| All wells | anchors E5 / 01 (anchor 1) and A1 / 15 (anchor 2), grid from anchors |

- **Dish B layout** (PL-BrSE, 2026-11-06): 3 columns × 5 rows = 15 wells, serpentine starting left → right. Time-lapse order: rows A, C, E left → right; rows B, D right → left (A1→A3, B1←B3, C1→C3, D1←D3, E1→E3). Well names 01…15. AutoSearch visits dish B in the same serpentine order. On the AutoSearch screen well 01 is top-left, numbered row by row.
- **Search position of a well**: task position first, else the user search base position. If the X of the setting is outside the drawer X range, the default X is used, the screen is told once per task and an event is logged (MSG031030–031039, dialog "returned to the base position").
- **Stop (cancel)**: checked at camera connection, before each grid well (also in the retry pass) and before each capture-only well. Not checked inside the anchor search or inside the per-well detection / AF.
- With no stage, no camera or no wells the search ends at once with empty data and no ComLog end line.

## 4. Anchors

- **Which wells.** All wells: anchor 1 = E5 (dish A) / 01 (dish B), which is also the dish-detect well; anchor 2 = A1 / 15. Several wells: the pair that maximises min(X span, Y span) normalised by the other axis' maximum span; ties by sum of spans, then smaller IDs. If the dish-detect well is in the pair it becomes anchor 1. Dish detection runs only if the pair contains E5 / 01. Fewer than 2 valid wells → failure.
- **Skipped** when `[Debug] ForceExistWell` = 1, when anchors are already confirmed, or (all wells only) when `Enable_WellDetect-AS` = 0. The several-wells search does not check `Enable_WellDetect-AS` (open point).
- **Anchor 1 steps.**
  1. XY move in Drive mode.
  2. AF at the anchor (`DishCheck-Slice` 11 slices, `DishCheck-Thickness` 5 µm, Laplacian). See [autofocus](autofocus.md).
  3. Image: with `Enable_AS-UseAfImage` = 1 (default) the AF best-focus slice image is used, no Z move and no capture. The Z move to the focus Z is done once, only before a re-capture in the centre correction. With the flag 0 or no kept image: Z move in Capture mode, then capture (no brightness recovery).
  4. Dish detection and well detection, then centre correction (section 8).
- **AF failure at anchor 1.**
  - Anchor 1 is the dish-detect well → the search stops (error image, camera released). Exception: in the dish-detect fallback search (needs `Enable_AnchorAdjust-AS` = 1) it continues as NG.
  - Anchor 1 is another well and `Enable_AnchorAdjust-AS` = 1 → anchor 1 is NG, error image, no detection or centre correction, Z stays at the theoretical Z for the adjust screen; the search goes on to anchor 2.
  - In both cases an anchor event is logged: dish-detection failure for the dish-detect well, else "no well found".
  - The ComLog Focus / Just Focus / Best Position lines of the dish-detect anchor are written only on AF success.
- **Iterative well search** (`[WellDetectionEx] EnableIterativeWellSearch` = 1, default 0; key was `EnableWellSearch` earlier): a failed first detection is treated as found and the centre search decides.
- **Anchor 2.** XY move, AF, AF image (or Z move + capture), well detection, centre correction. With `Enable_AnchorAdjust-AS` = 1 a failed anchor 2 (AF, detection or centre correction) is retried once from its theoretical position (log `[AS-Retry] <anchor> attempt 2/2`). No retry after a camera failure. A stage move or Z move failure still stops at once. Each failure logs "no well found", so a failed retry leaves 2 entries. Anchor-2 time can double.
- **Result.** Corrected XY and just-focus Z of both anchors. Any anchor failed (an anchor-1 AF failure counts) → anchor failure; the camera stays powered and connected for the adjust screen.

## 5. Anchor Adjust (`Enable_AnchorAdjust-AS`, default 1)

| Failure | AA = 0 | AA = 1 |
|---|---|---|
| Stage move to anchor 1 / 2; Z move after AF | abort | abort (also inside the anchor-2 retry) |
| AF at anchor 1 | abort | dish-detect well → abort, except in the fallback search → anchor failure; other well → anchor failure, continue |
| Dish detection at anchor 1 | abort | abort, except in the fallback search → anchor failure |
| Anchor well detection / centre correction | abort | anchor failure, continue. Anchor 2 is retried once first. Anchor-1 centre failure continues only where AF failure would continue (dish-detect well: only in the fallback search). |
| Grid well fails | error image, abort | well kept with no result, search continues; retried once at the end (section 7) |

- On an anchor failure the search writes ComLog End (fail), sends the anchor images, positions and failed IDs to the screen, and the task ends. The search does not wait for the user.
- Screen (Khối 3): confirmation dialog, failure counter reset, anchor-adjust screen 基準ウェル位置調整. The dialog and anchor images are shown only for the active drawer in dish-in mode; on well-search screens the notice is ignored.
- **Third anchor.** Offered only if a well exists that is not collinear with the two anchors (only exactly collinear sets are refused). With `Enable_AnchorThirdAdjust-AS` = 0 the screen does not offer it (checkbox disabled) and the re-search uses 2 anchors. The search picks the 3rd anchor with the same rule as the screen and uses it only when its position is in the task and the flag is 1; other extra positions → warning, ignored.
- CONTINUE ends the shared session, leaves anchor adjust, clears the anchor images and books a new search with "anchors confirmed".

## 6. Grid and visiting order

- **Several wells**: grid from the anchors. 3 anchors → plane per axis. 2 anchors in different rows and columns → similarity (rotation + uniform scale, in µm). Same row or column → axis-parallel. Z linear along the anchor axis. 3 collinear anchors → logged, falls back to the 2-anchor model. Anchor coordinates are kept as measured.
- **All wells, 2 anchors**: `Enable_AS-GridRotation` = 1 (default) → similarity transform, log `[AS-Grid] rotation=… deg, scale=…`. `= 0` → old axis-parallel grid from A1 / E5 (dish A) or 01 / 15 (dish B), with Z linear in the well index (Z = Z0 + ΔZ · idx / (N−1)), not by row / column. ComLog "Calculate Position From 2 Points" after either. With a 3rd anchor → plane model.
- Theoretical pitch constants used for the rotation estimate and the axis-parallel fallback: dish A X 99 / Y 399, dish B X 2253 / Y 5256 (units not checked).
- **Order**: serpentine (rows ascending; even rows columns ascending, odd rows descending). Several wells: lowest ID, highest ID (the anchors), then serpentine. All wells: A1 / 15 first, then the rest (incl. E5 / 01) serpentine.
- **Anchors converged** = every anchor succeeded with at most one correction (also true when the anchor search was skipped). Grid-well mode Auto → VerifyOnly when converged, else Full.
- The lattice hint is removed (PL-BrSE, 2026-11-09: "the Lattice Hint logic — used to find the right well when more than 2 wells are in the frame — is removed"). The iterative well-centre search (default off) is still present; see C-19 in [design-vs-software](design-vs-software.md).

## 7. Per-well flow

Order: **capture at the grid Z → well detection + centre correction → AF at the corrected XY → embryo detection**. (Earlier software: AF → Z move → capture → detection → correction → embryo.)

1. ComLog "Auto Search Well Detail(NormalMode|HighSpeedMode),Start" — label only from `ShortenTaktTime`. Well-detect and centre lines are held and written after the AF scan-range line, so the line order is fixed (scan range → well detect → centre). A held "Auto Search,Start" line is written first.
2. Capture mode, XY move, Z move to the grid Z. Failure → "no well found".
3. `Enable_WellAdjust-XY` = 0 **and** `Enable_WellAdjust-Z` = 0 → capture only (section 19).
4. Capture at the grid Z with brightness check: dark → light-power recovery and re-shot (up to 2); still dark → warning, detection continues. Empty image → MSG041200, no result. The position and image before correction are kept.
5. Well detection and correction:
   - Default (iterative search off): well detection; not found → no result (no AF). Found → one-shot XY correction (section 8).
   - Iterative search on: grid mode Trust → detection only; other modes → centre search with the grid capture budget, then Full with the anchors' leftover budget.
   - Correction fails → back to the pre-correction XY and image (only if the stage moved), "no well found".
6. `Enable_WellAdjust-Z` = 1 → embryo AF at the corrected XY (see [autofocus](autofocus.md)). The well Z is set to the AF result **before** the success check. AF failure → no result, "no well found". With `Enable_AS-UseAfImage` = 1 and kept slice images (all slices ≤ 1 GiB) the best-focus slice is the embryo-detection image (no Z move, no re-capture); else Z move to the AF Z and capture (empty → MSG041200).
7. `Enable_EmbryoDetect` = 1 → embryo detection on that image: embryo found → "with embryo", else "without embryo". `Enable_EmbryoDetect` = 0 → "with embryo", raw image marked O (earlier: "without embryo" while ComLog said "Embryo,Found"). Exceptions → MSG041207 / 208 / 209, no result.

- After each well: event log, raw image (`AS_Well_r_c_Err` or `AS_Embryo_r_c_X|O`), result to the screen. "No result" and "no well found" both log a well-detection error (MSG041101–04110A), whatever `Enable_WellDetect-AS`. (Earlier: "no result" logged the dish-position error MSG04110B–041114.)
- Debug flags in `DeviceControl.ini [Debug]`: `ForceExistWell` disables the search flow and skips the per-well centre correction; `ForceExecTimelapse` skips embryo detection and treats the well as "with embryo".

### Retry of failed wells (`Enable_AS-RetryFailedWells`, default 1)

- Several / all wells only. After the serpentine pass, each well that failed in the first pass is processed once more.
- Retry position: least-squares affine refit (column, row → X, Y) of the corrected positions of the wells that succeeded. Points more than 50 µm from the fit are dropped and the fit is redone. Fewer than 3 points or collinear points → initial grid position.
- Retry Z = initial grid Z (a succeeded well's Z is the embryo focus, not the well bottom).
- No retry when `Enable_WellAdjust-XY` = 0, or after a capture failure (stops at the first).
- The retry result replaces position, image and status, and is sent to the screen again. A successful retry leaves the first-pass event log entry.
- Afterwards, wells still failed (incl. not retried) → warning `[AS-Retry] N well(s) still failed after search: …` and a notice to the screen (also with an empty list); not when the task was stopped. No screen reacts to this notice yet.
- There is no refit during the pass: later wells keep their anchor-grid position.

## 8. XY centre correction

- **One-shot (default)**: centroid analysis (5 %, 9 areas) → pixels × 0.1725 µm/px → steps (X 4.0 µm/step, Y 1.0 µm/step). If the corrected X is outside the drawer range, X is not corrected (Y still is). Move: X then Y, each with a wait; with `Enable_SimultaneousXY` = 1 (default) both axes at once with one wait (sequential fallback, see [xyz-stage-motor](xyz-stage-motor.md)). Then a pending anchor focus-Z move, re-capture with brightness recovery (up to 2), well detection. **Done once; the offset is not re-checked.**
- Example (DD-ASR P6): offset (+400, −200) px → X 69 µm → 17 step; Y −34.5 µm → −35 step (rounded half away from zero). See [image-scale-pixel-mm](image-scale-pixel-mm.md).
- Small moves (|step| < 5) use push mode in Jog with one retry; moves block until complete.
- **Iterative search** (`[WellDetectionEx] EnableRobustDetect` = 1 and `EnableIterativeWellSearch` = 1, default 0): estimate the well centre → accept = whole well visible; centred (|d| ≤ 5 % of the image width / height) preferred, required only if "accept not centred" is off (default on) → move by at most 1.0 × radius → stop below 8 px dead-band or when the capture budget is used (4 for an anchor, 2 for a grid well); at the end go back to the best fully visible XY.
- Anchors use the one-shot correction when the iterative search is off, else the Full centre search. Anchors are not moved back on failure.
- Grid-well modes: Full · VerifyOnly (fully visible = OK, no move) · Trust (detection only) · Auto.

## 9. Detection summary

- "Dish present" = the standard well (E5 / 01) is found. No Mark E.
- AutoSearch well detection allows a best-effort result and accepts a partly visible well. With other wells in view the most visible well is the target, or detection fails ("multiple wells in view, target ambiguous").
- Time-lapse well detection (pause search, time-lapse): no best effort; fails if another well is visible enough; else at least 0.67 of the circumference must be in view (`MinVisibleArcRatio`).
- Robust detection (default): CLAHE + Otsu → fixed-radius circle (dish A 800 / dish B 841 px ±15 %) → gates → polarity → retry → gradient vote → best effort. Every accepted circle must have edge support ≥ `[WellDetectionEx] EdgeSupportLo` 0.15. The vote uses a stricter edge threshold (to avoid false wells on images with no dish). "Another well in view": time-lapse `TLOtherWellVisibleLo` 0.25, AutoSearch `OtherWellVisibleLo` 0.15. Stage times are logged per detection.
- Embryo detection, `[EmbryoDetection] DetectMethod`: 0 = threshold (legacy), 1 = tangential-gradient method, **2 = AI model** (YOLOX-Nano ONNX, `[AiEmbryoDetection]` keys, `ScoreThreshold` default 0.6). Missing / invalid → 2. Model or runtime unavailable → tangential method, event MSG04120B / 04120C / 04120D at INI load. AI embryo detection is enabled on the machine (PL-BrSE, 2026-11-06).
- AF does not use AI. AI runs after AF, on the AF best-focus slice (default) or on a capture at the AF Z. See [autofocus](autofocus.md).
- Time-lapse detection (Khối 3 flow, context): always well detection first, then embryo detection. With `ShortenTaktTime` = 0, detection runs once per well after all slices, on the in-focus image with the highest focus score, else on the image nearest to the registered Z; none if shooting was aborted. Takt capture: [continuous-z-capture](continuous-z-capture.md).
- Detail: [vn-imageproc](external-docs/vn-imageproc.md), [aiic-basic-design](aiic-basic-design.md), interface to the AI engine: [tl4-to-image-intelligence](../../shared/knowledge/interfaces/tl4-to-image-intelligence.md).

## 10. Pause-shooting search and capture-only search

- **Pause search** (shooting task of a paused drawer): camera (standard-well camera settings) → E5 / 01 → move with retry → capture with brightness recovery → time-lapse well detection → found (success, drawer stopped, non-empty image) → "well found while paused" event and resume proposal with the image (MSG04111F–041128). The next shooting is always booked. No AF, no XY correction, no embryo detection, no ComLog.
- **Capture-only search** (after Manual search): serpentine order, Origin mode for the 1st well then Capture mode, capture, each well reported "with embryo". No detection, AF or XY correction; an empty image is not checked. The camera stays powered and connected at the end (avoids the reconnect wait).

## 11. Camera after a search

- Several / all wells and a successful single-well search: camera disconnected, power kept up to 600 s.
- After a search failure the camera is held for a fixed time, unless it was a capture failure or the task stopped.
- Anchor failure: camera kept powered and connected for the adjust screen.

## 12. Notifications to the screen

Search started · start failed (camera) · drawer X corrected · well finished (per well) · well error image · stopped · anchor failed · completed (empty image list = failure) · dish detection completed. Also "well processing", "well result" and "failed wells remained" (before / after each well, after the retry); no screen reacts to these three yet.

## 13. ComLog, logs, timing

- ComLog lines: "Auto Search,Start" (held until dish detection ends when dish detection is planned; written at once for single well, capture-only, `ForceExistWell`, anchors confirmed) · "Dish Detect,Start/End" + "Detect Well Edge" (Step1, Slice, Calculate Focus Composition, Well Detection) · "Auto Search,0-D,…" / "1-W,…" (anchors) · "Auto Search Well Detail(…)" per well, end code success or the well-detection code · "Auto Search,End,<code>": success / MSG03022C fail (incl. camera, anchor) / MSG03022D stop; dish-detection failure MSG03022B.
- The dish-in start line is written after the LED delay, only for a dish-in search task still running. The applied camera parameters are reported after the first anchor move (dish-detect anchor only) and after dish detection; failure = warning.
- UI log: target coordinates (task / setting) and detected deltas. Raw images `RawImages/…_AS_*.jpg` only if `[Debug] OutputRawImageToD` ≠ 0.
- Timing logs: `[AS-Time] <anchor> move / af / focus move+capture / detect / center`; per well `[AS-Time] Well-r:c move / capture / search(captures=N) / detect / center(moved=0|1) / af(slices=N) / focus move+capture / embryo (well total N ms)`; total `[AS-Time] Auto search completed: N wells, X s`. Also `[AS-Config] Enable_SimultaneousXY`, `[AS-Grid]`, `[AS-Retry]`, `[LightDiag]`.

## 14. Failure → retry → Manual search (Khối 3)

- Failure = search completed with no images and an error image received.
- Failure counter per drawer, start 0, compared **before** it is increased:
  - counter = 2, or `Enable_WellDetect-AS` = 0 → dialog "Auto search failed. Transition to manual search.", event MSG031010–031019, counter = 0, OK → Manual search.
  - else counter + 1 → dialog "Auto search failed. Retry will be executed." (AA = 0) or "Dish detection failed or configured dish position is incorrect." (AA = 1), event MSG031020–031029; OK → drawer opens, user re-sets the dish, retry; Cancel → back to Home.
- Sequence: failure 1 → retry · failure 2 → retry · **failure 3 → Manual search** (2 retries). Reset to 0 only on success, on the anchor dialog and on cancel. See C-13 in [design-vs-software](design-vs-software.md) (documents say "2nd failure").
- Inference (medium): with AA = 1 the 2nd attempt carries the dish-detect fallback, so a repeated dish-detection failure becomes an anchor failure → Anchor Adjust screen and counter reset. The 3rd-failure → Manual path is then reached only by failures that are not converted (stage move, anchor-1 AF …).
- Dialog texts: [errors-messages](errors-messages.md).

## 15. Settings (`TL-4.ini [PARAM]`; full table [settings-ini](settings-ini.md))

| Key | Default | Effect on AutoSearch |
|---|---|---|
| `DishCheck-Slice` / `DishCheck-Thickness` | 11 / 5 µm | anchor AF |
| `Enable_WellConfirmView` | 1 | screen: NEXT (confirm wells) vs START |
| `Enable_WellDetect-AS` | 1 | all wells: anchors only if 1; Manual at the 1st failure if 0; not checked by several wells; per-well event log independent |
| `Enable_AnchorAdjust-AS` | 1 | anchor failure → adjust screen; grid-well failure does not abort |
| `Enable_AnchorThirdAdjust-AS` | 1 | 0 → no 3rd anchor offered; re-search with 2 anchors |
| `Enable_AS-UseAfImage` | 1 | anchors and embryo detection use the AF best-focus slice |
| `Enable_AS-GridRotation` | 1 | all wells, 2 anchors: similarity grid; 0 = old axis-parallel grid |
| `Enable_AS-RetryFailedWells` | 1 | retry failed wells once at refitted positions |
| `Enable_SimultaneousXY` | 1 | centre-correction X and Y moved together |
| `Enable_EmbryoDetect` | 1 | embryo detection per well; dish-in mode |
| `Enable_WellAdjust-XY` / `-Z` | 1 / 1 | per-well XY correction / embryo AF; both 0 → capture only |
| `Disable_TLStartBtn_UntilAS` | 0 | 1 = START locked until the search ends |

- `Enable_WellDetect-TL` is time-lapse only. `Enable_WellAdjust-XY` also drives well centring before time-lapse shooting ([continuous-z-capture](continuous-z-capture.md)).
- Any non-zero value of an `Enable_*` flag means on; an enabled flag is written back as 1 on exit. An existing `TL-4.ini` without the newer keys gets the defaults (new flow) and the keys are written on exit.
- `[WellDetectionEx]` and `[EmbryoDetection]` keys are in `ImageProcessing.ini`.

## 16. Old design vs software (follow the software)

- AutoSearch on resume, order of steps, `Enable_WellDetect-AS`: C-14. Back button: C-15 (Back stops the countdown; HOME cancels). Failure count: C-13. Mark E: C-16. All in [design-vs-software](design-vs-software.md).
- Z: the old design used "well-edge just focus −120 µm"; the software uses the embryo AF window from `AF-BottomToWell` + `AF-Padding` ([autofocus](autofocus.md)).
- Added beyond the old design: Anchor Adjust, 3rd anchor, iterative search, retry with refit.
- AST-102 fix requests (rollback flags, 4-level detection, refit, parallel XY, retry, timing log): see C-21. Done: AF image instead of re-capture, parallel XY, retry, rollback flags, timing log. Not done: 4-level detection. Partly: refit only for the retry.

## 17. Capture only when `Enable_WellAdjust-XY` = 0 and `-Z` = 0

- Per well, after the move to the grid position: capture with brightness check → empty image: capture failure, MSG041200, no result. Otherwise ComLog lines in this order: `Skip Well Detection,1`, `Skip Center Alignment`, `Skip Embryo Detection,1`, `Embryo,Found`, `Skip Just Focus`; the well is "with embryo".
- `Enable_EmbryoDetect` is not read on this path. Every well is offered for shooting; no detection runs at all. (Earlier: each well ended with no result and MSG04120A.)
- Retry is skipped (`Enable_WellAdjust-XY` = 0). The only failure left is the capture failure.
- MSG04120A is no longer logged per well, but is still logged once per all-wells search (open point).
- Single-well search takes this path too; the capture-only search after Manual search is unchanged.

## 18. Manual search shooting coordinates (Khối 3 + AIIC helper)

- Manual search NEXT / START: 1 corrected well → threshold check only. 2 or more → anchor pair (same rule as section 4), threshold check of each anchor and the 3rd anchor, then the user search base positions of the selected wells are **shifted by the anchor corrections** (plane / similarity / translation; see [xyz-stage-motor](xyz-stage-motor.md)). No theoretical pitch, no rows / columns.
- A 3rd anchor that is not a shooting well is only a reference and is removed from the result. 3rd anchor corrected then SKIP → 2-anchor model, corrected coordinates only for that well. Drawer-X check afterwards.
- Manual search ②: start position of the 3rd well = the 2 corrected anchors applied to the base positions of the 3 wells, then drawer-X limit.
- Earlier, both places rebuilt a 5 × 5 / 5 × 3 grid from the pitch.
- AutoSearch and the anchor-adjust 3rd-anchor preview still build the grid from the pitch (open point).

## Open points

- Manual search shifts the base positions, AutoSearch builds the grid from the pitch: the two flows compute well coordinates differently. Intended? Confirm: AIIC.
- Inference (medium): the edge-support check and the stricter vote may give "no well" more often on images with a weak or blurred well edge. Not measured. Confirm: AIIC.
- Embryo detection order of the Phase 2 report (lightweight AI → FJS new OpenCV → old OpenCV) matches `DetectMethod` 2 → 1 → 0; owner of the tangential detector not known (C-23). Confirm: AIIC.
- Several-wells search ignores `Enable_WellDetect-AS` for anchors, all-wells search does not (DD-ASR Open Items 2, C-14). Intended?
- Two grid models (DD-ASR Open Items 3): several wells = similarity, Z along the anchor axis; all wells with `Enable_AS-GridRotation` = 0 = axis-parallel, Z linear in the well index.
- First-image brightness (DD-ASR Open Items 4): grid-well first captures are checked and recovered; anchor captures and AF slice images are not.
- Time-lapse "no well" when a neighbour well is visible (C-18). Inference (medium): error rate not measured. Confirm: AIIC.
- `Enable_AnchorAdjust-AS` also stops grid-well failures from aborting; the key name says anchors only.
- A stop with AA = 1 in a several / all-wells search is reported as success (ComLog End, search completed).
- Capture-only search: a stage-move error still ends as success. Single well: the per-well result is sent twice.
- AF failure overwrites the well Z with the centre of the scan window.
- MSG04120A is still logged once per all-wells search with XY = Z = 0, although the per-well log is removed; single / several-wells searches never log it. Confirm: AIIC.
- Inference (medium): with both well-adjust flags 0 a search that finds no well still offers every well for time-lapse. Said to match the old app; not checked against it. Confirm: AIIC.
- A well without embryo keeps the AF Z; there is no well-bottom Z (FixSpec F104-5). See [autofocus](autofocus.md).
- `EnableWellSearch` → `EnableIterativeWellSearch` rename: a machine INI with the old key silently gets 0; values of the removed tuning keys are no longer used (C-20). For the PL-BrSE / AIIC.
- All new AutoSearch flags default to 1 (new flow); the FixSpec proposed 0 = old flow (C-21).
- Inference (medium): with `Enable_AS-UseAfImage` = 1 embryo detection judges the AF slice at its nominal Z, not an image at the interpolated AF result Z (C-24). For AIIC.
- Embryo detection off → "with embryo" (well offered for shooting, image marked O). Intended? No requirement cited. Confirm: AIIC before it goes into BD / DD.
- Iterative well-centre search: still present though "removed" was said (C-19).
- Inference (high): the event-log branches for "embryos found" / "no embryos found" in the per-well result handling can never be reached. Confirm: AIIC.
- How the screen shows grid wells left with no result under AA = 1 is not checked (Khối 3).

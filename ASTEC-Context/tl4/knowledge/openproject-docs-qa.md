---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-kb-tl4-openproject-docs-qa]
---
# Facts and decisions from the AST-TL4 Docs and QA tickets

This page holds the facts and decisions found in the Docs and QA tickets of the OpenProject project AST-TL4 (export of 2026-12-01: 19 Docs tickets, 31 QA tickets). Each row names the ticket by its display key (AST_TL4-nn) and the part of the ticket it comes from (description or a dated comment). Ticket status is as of 2026-12-01. Many numbers also come from the software or the design documents; there the ticket is a second source, and the delivered software wins on behaviour. The customer facility is written ASD.LC; its people are named by role only.

## 1. Image files and dish

| Fact | Ticket |
|---|---|
| TL4 image names are `XX_YY.jpg`. XX = slice 01 (bottom) … 06 (centre) … 11 (top). YY = 00 composite (合成画像), 01–10 slice images (スライス画像). `XX_00` is made from `XX_01` … `XX_10` by the TL4 software with OpenCV and is excluded from focus statistics. TL3 (CCM-iBIS) has only `00001`–`00011.jpg` | AST_TL4-19 description; AST_TL4-74 description 21/07 |
| Dish orientation: the small well numbers face the inside of the TL4; the Pod notch (ツメ) is on the machine side (far side seen from the user) | AST_TL4-1 description 2026-05 |
| Pod = 15 wells, Grid = 25 wells. Specified wells: Dish A = E5, Dish B = 01 | AST_TL4-56 description; AST_TL4-6 description |

## 2. Capture and depth combine

| Fact | Ticket |
|---|---|
| Total images = slices × depth-combine count (a product, not a sum). Current setting: 11 slices × 3 images, interval 2 µm, slice pitch 10 µm fixed (needed by the Intelligence AI analysis). Pre-combine files are deleted; the 11 slice images remain. Slices ≠ 11 or pitch ≠ 10 µm → Viewer only, no AI analysis. The TL4 setting screen needs no input check (research use) | AST_TL4-24, ASTEC 26/05, 29/05, 10/06, confirmed 15/06 |
| Capture order: normal mode starts at the lowest slice and shoots bottom → top. Takt-time mode collects all coordinates, sorts them and shoots bottom → top | AST_TL4-63 description (closed 06/07/2026) |

Related: [continuous-z-capture.md](continuous-z-capture.md), [focus-stacking-tone-curve.md](focus-stacking-tone-curve.md).

## 3. Spec and screens

| Fact | Ticket |
|---|---|
| Spec change from ASTEC: during pause the drawer does not open / close automatically; the drawer-open icon is active only in pause; manual focus goes to a screen like 3.24 Manual Search (X / Y / Z, "Back", no "Next"); auto focus = the AF part of Auto Search at dish-in (Z only) | AST_TL4-50 description 17/06/2026 |
| The 3rd Auto Search point is optional, with a skip icon on the point-2 screen. Flow: point 1 → point 2 → (skip or point 3) → recompute all well positions (3 points include tilt). FJS added a separate test screen; the official screen waits for ASTEC's screen spec | AST_TL4-42 description 18/06–26/06/2026 |
| **Decision 2026-11-30**: ASTEC accepts FJS's dish-in AutoSearch display: status line "Searching [well]", a failed well with a red border, "Retrying [well]" during the automatic retry, and a message when failed wells remain. Open: the message text | AST_TL4-147 comment 2026-11-30 |

Related: [autosearch.md](autosearch.md).

## 4. AutoSearch and AutoFocus decisions

| Fact | Ticket |
|---|---|
| New per-well AutoSearch flow: Detect Well → Correct Well Center → AutoFocus → Detect Embryo (old flow: AutoFocus first). A failed well → log, save the image, continue; one retry after the dish re-fit. ASTEC agreed on 29/09 and 03/11. Phase 2 results: Well Detect failed 1 / 2,988 wells, Dish Detect failed 5 / 305. The second Khối 3 time-lapse test was on 2026-11-09 (FJS's comment of 30/10 writes "11/9"; the PL-BrSE confirmed on 2026-12-01 that it means 9 November). Ticket In Progress | AST_TL4-102, FJS 25/09, ASTEC 29/09, ASTEC 03/11, FJS 04/11 |
| **Decision 2026-11-04**: the well-search page and Manual Focus (from Image Check) keep the [AF] local search around the current Z (`AutoFocus-Slice` 21 × `AutoFocus-Thickness` 5 µm = −50 … +50 µm). The AF result position uses the measured Z of each slice with linear interpolation. Open: the correction sign and the calibration-slice check | AST_TL4-104, ASTEC comments 04/11, 05/11 |
| **Decision 2026-11-04**: ASTEC agrees to use the AI model (YOLOX) for embryo detection in Phase 3, with AIIC's OpenCV method kept as fallback. The AI is not trained on Phase 1 / 2 data. ASTEC time target: 15 min for 10 drawers × 25 wells = 250 wells, i.e. < 3.6 s per well including move, capture, focus stacking and detection | AST_TL4-130 description, ASTEC 04/11, FJS 04/11 |
| Centre-slice criterion of the ASD.LC embryologist: the slice where the cell membrane is in focus over a wide area; the point where focus starts to drift up or down is the centre; ±1–2 slices is within tolerance. Test slice pitch 2 µm vs 10 µm in operation (5 test slices ≈ 1 operating slice) | AST_TL4-101 comments 24/09, 29/09 |
| Phase 2 centre slice (1,111 cases): Membrane exact / ±1 / ±2 = 75.3 / 77.7 / 79.0 %, Envelope 21.4 / 58.8 / 74.3 %. GT = 101 in 837 cases (75 %) → possible anchoring bias. Final version of 17/11: ≤ 4 µm 92.1 %, 3.81 s per case | AST_TL4-132 comment 11/11; AST_TL4-130 description, FJS 17/11 |
| AutoSearch no longer builds the Lattice Hint; the Lattice test cases were dropped from the unit tests | AST_TL4-139 comment 09/11/2026 |

Related: [autofocus.md](autofocus.md), [autosearch.md](autosearch.md), [decisions.md](decisions.md) (Phase 2 reports and customer feedback).

## 5. Machines, quality, process

| Fact | Ticket |
|---|---|
| ASTEC machine (the first unit returned from Pulstec): the LED does not turn OFF and the hardware shuts it down after about 300 s (Phase 2). ASD.LC runs normally with ON/OFF Light and fails to switch on again with Power ON/OFF Light. Open: root cause; the question to ASTEC is unanswered | AST_TL4-140 description 2026-11-10 |
| Test case FST-A-032 (JPEG write failure): a failed composite JPEG save was treated as success and the slice originals were deleted. Fixed: atomic save with a byte-count check; slices are deleted only after a successful save. Resource test 20 / 20 pass; CPU peak 89.95 °C (threshold 70 °C); 8 GB RAM machine | AST_TL4-142, FJS 16/11, 25/11 |
| Coding rule: MISRA C++:2008 as reference only (Pulstec has no official copy); FJS's coding convention needs no change; plan document ソフトウェア設計開発計画書 QF075-R02 TL-4 | AST_TL4-88 description (closed 07/09/2026) |
| ASTEC 2026-11-20: Phase 3 = time-lapse evaluation close to real operation (processing time, new Membrane method). Phase 4 = final check after AutoFocus AI and the new spec, only with a clear purpose (embryo ethics, ASRM 2020). AutoFocus AI estimate: method study 1–2 weeks, training 3–4 weeks, evaluation 1 week. ASTEC asks for a CPU-load test once an AI prototype exists. Open: FJS reply | AST_TL4-146 description (New) |

Related: [errors-messages.md](errors-messages.md), [focus-stacking-tone-curve.md](focus-stacking-tone-curve.md).

## 6. Not taken and open

- Closed: the second Khối 3 time-lapse test date in AST_TL4-102 is 2026-11-09 (the PL-BrSE, 2026-12-01).
- Not taken over:

| Ticket | Reason |
|---|---|
| AST_TL4-14 | ASTEC's answer is not in the ticket |
| AST_TL4-56, AST_TL4-143 | data only in images |
| AST_TL4-110, AST_TL4-133, AST_TL4-134 | empty |
| AST_TL4-52 | no ASTEC reply |

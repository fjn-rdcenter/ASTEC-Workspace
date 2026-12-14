---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:SLICE-IMAGING]
authority: not stated
---
# SLICE-IMG — Slice imaging with / without focus stacking, ShotPattern, AutoSearch (old design worksheets)

Author not stated. Information only: the delivered TL4 software wins.
- Scope: planned capture flow per well (with / without 深度合成), Z-slice and Z-stack tables with file names, stage hours (ShotPattern), AutoSearch flow with the STEP offset table, XYZ stage layout. Several sheets are working drafts with open questions ("Cần confirm" in the source).

## Sheet map and duplicates
| File : sheet | Content | Relation |
|---|---|---|
| A:XYZ_Stage | Well grids Dish A (A1–E5) and Dish B (01–15) in two layouts + 1 picture (axis diagram) | — |
| A:SliceImagingWithFocusStacking | Flow (1)–(4.6): per well SLICE loop × STACK loop | base flow |
| A:SliceImagingNoFocusStacking | Same flow without the STACK loop and the stacking step; steps (1)–(3), (4.1), (4.2), brightness / WellStatus text and DishInfo update are the same text | near-duplicate of the sheet above; step 4.3.9 still says "after depth synthesis" (copy leftover) |
| A:SliceImaging① | 11 slices × 10 µm, 110 images (10-image stack, **2 µm** step), Z-motor 9270–9388, files `NN_MM.jpg` | example for the flow with stacking |
| A:SliceImaging② | 11 slices × 10 µm, 11 images `NN_00.jpg`, Z-motor 9270–9370 | example for the flow without stacking |
| A:ShotPattern | Two tables of stage hours (cumulative / per stage) | — |
| A:AutoSearch | Auto search flow (1)–(6.1.1.4) with STEP X-Y offset table | — |
| B:SliceImaging① | 11 × 10 µm, 110 images; header says stack interval 5 µm but rows step **1 µm** (10 images per slice: +4 … −5 µm around slice Z) | differs from A:① (2 µm, stack starts at slice Z and goes up) |
| B:SliceImaging② | Same as B:① with the 10 images at +5 … −4 µm | duplicate of B:① shifted by 1 µm (the two "even count" alternatives noted in B:① R63–S65: 4 above + 5 below, or 5 above + 4 below) |
| B:SliceImaging① (2) | Copy of B:① plus two scale columns beside the centre rows: 0.5 µm step (+2 … −2.5 µm, F56–F65) and 5 µm step (+10, +5, 0, −5, −10 µm, H58–H62) | duplicate of B:① + side notes |
| B:SliceImaging③ | 11 × 10 µm, **3 images**, stack interval 2 µm (`NN_03` +2 µm, `NN_02` 0, `NN_01` −2 µm) | new case |
- Across the files: A:① and B:① / ② / ① (2) show the same 11 × 10 µm slice grid with a different stack step; no sheet is identical across the two files.

## Flow (A:SliceImagingWithFocusStacking / A:SliceImagingNoFocusStacking)
- (1) camera power on, delay ~1 min; (2) stage to origin (fail → error "stage move", end; note N6: check whether the origin settings of the axes equal TL3_Timelapse); (3) camera connection retry loop (power off / on; retries used up → error "camera connection").
- (4) per target well (non-target wells skipped). Order: Dish A A1…A5, B5…B1, C1…E5 (serpentine); Dish B 01,02,03,06,05,04,07,08,09,12,11,10,13,14,15 (A:…WithFocusStacking D20–D21).
  - XY from `DishInfo.ini [POS]Well(**)-X/-Y` (result of auto / manual search); Gain / Exposure / Sharpness from `[CAMERA]…(**)` per well.
  - SLICE loop over `[TIME_LAPSE]*Cell-Slice` (from 0, pattern per ShotPattern): `ZSlice = ZFocus + ((N − ZCenter) × ZSlice_Thickness)`; ZFocus = `[POS]Well(**)-Z`; **ZCenter = total slices / 2**; thickness = `[TIME_LAPSE]*Cell-Thickness` in µm ("needs confirm whether a conversion is needed") (A:…WithFocusStacking F36).
  - STACK loop over `[FOCUS]*Cell-Slice`: `ZStack = ZSlice + (K × ZStack_Thickness)`, K from 0, thickness `[FOCUS]*Cell-Thickness` in µm (G47). Per shot: Z move (Mode Capture) → light on → vibration delay ("needs confirm how long") → grab to memory → light off → brightness check (dark → error "light") → well / embryo detection; change of well state reported (WellStatus 0 None, 1 well without embryo, 2 well with embryo, 3 excluded from time-lapse), update of `[DISH]WellStatus(**)` requested. After the stack: focus stacking, then tone curve from `[TIME_LAPSE]*Cell-ToneCurve`, save.
  - Without stacking: one shot per slice with the same checks, then tone curve.
- (4.5) update `[DISH]ShotSchedule-*` and `[DISH]NextShotCount`; (4.6) next schedule > 2 min away or none → camera power off.

## Slice / stack tables
- Slice: 11 slices, 10 µm, centre = 6th slice (label JUST-FOCUS-Z, 0 µm), range −50 … +50 µm; Z-motor "Down to Up"; Z value 9320 at 0 µm, **1 unit per µm** (A:① E73, E5, E123).
- With stacking, A:①: 10 images per slice at 2 µm step, from the slice Z upward (slice 11: `11_01` at 50 µm … `11_10` at 68 µm); files `NN_MM.jpg` (NN slice 01–11, MM image 01–10). Slip in the table: `11_08.jpg` appears at both 66 and 64 µm (same pattern in every slice column); the lower one should be `_09`.
- With stacking, B:① / ②: 10 images at 1 µm step with the slice Z inside the stack (note B:① R60–S65: "10 stacked images around each slice, +5 µm up / −5 µm down; even count: 4 above + 5 below or 5 above + 4 below"); header "stack interval 5 µm" contradicts the 1 µm rows.
- B:③: 3 images at 2 µm: index 01 lowest, rising; centre image `_02` at slice Z.
- Without stacking, A:②: 11 images `NN_00.jpg` (`01_00` at −50 µm … `11_00` at +50 µm).
- The name of the stacked result is not given in the stacking sheets; `NN_00` appears only in the no-stacking sheet.

## ShotPattern (A:ShotPattern)
| Stage | Table 1: end hour from insemination (媒精開始) | Table 2: hours after previous stage ended |
|---|---|---|
| 1Cell | 18 | 18 |
| 2Cell | 27 | 9 |
| 4Cell | 44 | 17 |
| 8Cell | 72 | 28 |
| Morula | 96 | 24 |
| Blast | 168 | 72 |
- Both tables carry the same boundaries (cumulative 18, 27, 44, 72, 96, 168).

## AutoSearch (A:AutoSearch)
- Preamble as in the capture flow; camera settings from `TL-4.ini [CAMERA]` Gain, Exposure, Sharpness, FrameRate.
- Standard well E5 (Dish A) / 01 (Dish B). STEP table 0–11 is marked "reference of TL-3_Timelapse (standard well E3)". Offsets (X, Y), unit not stated: 0 (0, 0); 1 (−200, −200); 2 (200, −200); 3 (200, 200); 4 (−200, 200); 5 (−400, 0); 6 (400, 0); 7 (0, −400); 8 (0, 400); 9 (−200, −600); 10 (200, −600); 11 (0, −800) (D26–AC28).
- Target = factory default coordinates + offset (Z = default Z). Move, grab, centre the well in frame, light on, **AutoFocus loop over 20 slices**: `ZAutoFocus = Zsearch + ((N − Ntotal/2) × ZThickness)`, Ntotal fixed 20, ZThickness fixed 5 µm (F48); take the slice with the highest focus value, re-centre XY; return just-focus XYZ with `Z + AfCalibSlice` (TL4.ini); check a well is in the image (note W78: "from TL3, review whether steps 5.2.10–5.2.13 are needed"). Failure → repeat from (5.1); success → (6).
- (6) other wells, Dish A: loop 4 times upward from E5: `Yanchor = YJustFocus − (K × WellSpace)`, X and Z unchanged, K = 0…3, WellSpace = fixed real well pitch (F93). The sheet ends at (6.1.1.4); Dish B and later steps are not described.
- The sheet refers to a sheet  that is not in the file.

## XYZ_Stage (A:XYZ_Stage)
- Picture (axis diagram, no patient or embryo data; opened after the PL-BrSE's confirmation): +Z up; +X left → right seen from the machine front; +Y away from the machine body (direction the drawer is pulled out); origin X = Y = Z = 0 at the back-left top; drawer is pushed into the machine opposite to +Y. Dish A 5 × 5 (A1–A5 back row … E1–E5 front row); Dish B 3 × 5 (15 14 13 back row … 03 02 01 front row); standard wells E5 and 01 shaded (front right).
- Slips in the grid cells: Dish A row B shows "B5" twice (E11, F11; first should be B4); second Dish A layout shows "D4" twice (L28, M28; second should be D5).

## Matches with the KB

## Open points
- Questions in the source, unanswered: vibration delay time; unit conversion of Cell-Thickness / stack thickness; whether the origin settings equal TL3_Timelapse; whether AutoSearch steps 5.2.10–5.2.13 are needed.
- Inference (high): A:ShotPattern tables 1 and 2 are the same data (cumulative vs duration); basis: 18 + 9 = 27, 27 + 17 = 44, 44 + 28 = 72, 72 + 24 = 96, 96 + 72 = 168.

---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-kb-tl4-image-scale-pixel-mm]
---
# Image scale (µm per pixel) and image geometry

Behaviour of the delivered TL4 software as read by FJS (source of December 2026), with the design documents where they agree. Differences with the old design: [design-vs-software](design-vs-software.md). Code-level detail stays in the code repository.

This page answers a question of the PL-BrSE (2026-11-25): is there a document for the TL4 pixel / mm setting, and is pixel / mm fixed while the slices of one well are captured? It also covers image size, slice capture and stacking alignment. Related pages: [xyz-stage-motor](xyz-stage-motor.md), [focus-stacking-tone-curve](focus-stacking-tone-curve.md), [settings-ini](settings-ini.md), [settings-file-20251127](external-docs/settings-file-20251127.md). Terms: [imaging glossary](../../shared/knowledge/glossary/imaging.md), [stage and motor glossary](../../shared/knowledge/glossary/stage-and-motor.md).

## 1. The scale value

| Item | Value |
|---|---|
| µm per pixel used for stage moves | **0.1725**, fixed in the software; there is no INI key for it |
| Used for | converting a pixel offset in the image into stage steps (pixel → µm → steps; X 4.0 µm per step, Y 1.0 µm per step). Callers: well centring (before shooting and in the other centring steps) and double-click on the well view to move the stage. |
| Same value everywhere | 0.1725 in every source tree FJS holds (including the main and AIIC branches) |
| Second, independent copy | `ImageProcessing.ini [TangentialEmbryoDetection] UmPerPx` = 0.1725 (pixel pitch of the original image). It is the only INI key that holds µm per pixel, and it does **not** feed the stage conversion. |
| Image statement in the software | pixel parameters of embryo detection are given in pixels of the original image (TL4, 2048 × 2048, 0.1725 µm/px); processing runs on a downscaled copy |
| Well radius in pixels (well detection) | dish A (grid) 800 px, dish B (pod) 841 px, converted at 0.1725 µm/px. The software notes: grid rim R ≈ 800 checked on a real image; pod from the specification φ 0.29 mm. |

- Comments inside the software call 0.1725 the "camera pixel size" and give stage units in mm instead of µm. This wording has no effect on behaviour.

**No document found** that states µm per pixel, an optical magnification, a field of view in mm, or a pixel ↔ mm calibration procedure.
- Searched: the text layer of the original TL4 documents for 0.1725, µm/pixel, mm/pixel, ピクセルサイズ, 画素ピッチ, 倍率, 対物, レンズ, magnif, 視野, 画角, 校正, キャリブレーション.
- Not read: PDFs without a text layer, and figures.
- The settings workbook `20251127_TL-4 設定ファイル.xlsx` has no such key ([settings-file-20251127](external-docs/settings-file-20251127.md)).

## 2. Image geometry

- **Camera area.** At start-up the camera width / height are set to their maximum. Default 2048 × 2048.
- The software does not set offset, binning or decimation. The camera supports 2 × 2 decimation ([stc-bxs500-gige](external-docs/stc-bxs500-gige.md)).
- **Crop.** Every frame is centre-cropped to 2048 × 2048 without scaling. A smaller frame is padded with a grey background. The image is then rotated 90° counter-clockwise.
- **Saved slices.** Slice images are not resized or cropped. A 1-channel image is only converted to 3-channel colour and written as JPEG.

## 3. Slice capture — what stays fixed

For each well during time-lapse:
- X, Y and Z move once to the well.
- Gain, exposure and sharpness are set once per well.
- The slice thickness [µm] is converted to Z steps (0.25 µm per step, rounded).
- Inside the slice loops only Z is commanded. The software states that each slice is shot at the corrected XY because only Z moves.

So within one well's slice stack the software keeps XY, the camera settings, the image size and the µm-per-pixel value unchanged. Only Z changes.

## 4. Focus-stacking alignment (`CenterOffset`)

- The reference is the first image of the slice.
- `ImageProcessing.ini [FocusComposite] CenterOffset`:
  - 0 (default) → every other image is aligned by ECC affine registration on half-scale copies, then warped;
  - 1 / 2 → the software looks for the well / embryo in the reference image. If it is found, each image is shifted by the difference of the centroids (translation only). An image where the well / embryo is not found is not aligned. If it is not found in the reference, ECC affine alignment is used as for 0.
- In the composite run the INI value is not read at all: the composite worker never loads `ImageProcessing.ini` ([focus-stacking-tone-curve](focus-stacking-tone-curve.md), "INI values have no effect"). So the default 0 → **ECC affine alignment** is what runs.
- The documents describe 0 as "no correction" (なし). See the open points.

## 5. Inferences (to confirm)

- Inference (high): 0.1725 µm per pixel is the pixel size in the object plane = sensor cell 3.45 µm ÷ 20, i.e. a total optical magnification of 20× (3.45 ÷ 0.1725 = 20.0). Checks:
  - pod radius 841 px × 2 × 0.1725 = 290.1 µm ↔ pod specification φ 0.29 mm;
  - grid R ≈ 800 px ↔ 276 µm vs the grid-dish drawing well Ø 0.284 ± 0.025 mm ([embryo-pod](external-docs/embryo-pod.md)).
  - To confirm: ASTEC.
- Inference (high): the field of view of a saved image is 2048 × 0.1725 = 353.3 µm per side (one well per image). To confirm: ASTEC.
- Inference (high): the area and perimeter limits without a unit in the settings workbook (sheet `iniファイル` H103–H106, sheet `ウェル検出` H14–H16) are in px² and px. Check: 4π × 1475348 ÷ 4460² = 0.932 ≈ the circularity (円形度) cell 0.931624. To confirm: AIIC.
- Inference (medium): the true optical magnification stays practically constant inside one slice stack (only Z moves; Z span about 100 µm). The optical construction (which part moves in Z, telecentric or not) is in no source. To confirm: ASTEC.

## 6. Open points

- `CenterOffset` = 0: the documents say "no correction", the software runs ECC affine alignment.
- Z travel: the system requirements give ± 2.5 mm ([sysreq-td210209](external-docs/sysreq-td210209.md)); the software limit is 0 … 2.5 mm (10000 steps × 0.25 µm). See also C-162 in [design-vs-software](design-vs-software.md).

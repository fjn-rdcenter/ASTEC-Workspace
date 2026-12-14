---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-kb-tl4-focus-stacking-tone-curve]
---
# Focus stacking and tone curve

Behaviour of the delivered TL4 software as read by FJS (source of December 2026), with the design documents where they agree. Differences with the old design: [design-vs-software](design-vs-software.md). Code-level detail stays in the code repository.

Focus stacking (深度合成) builds one composite image per time-lapse slice from several focus images. The tone curve (トーンカーブ) is a lookup table applied to that composite. Related pages: [image-scale-pixel-mm](image-scale-pixel-mm.md) (alignment), [continuous-z-capture](continuous-z-capture.md), [settings-ini](settings-ini.md), [errors-messages](errors-messages.md). Terms: [imaging glossary](../../shared/knowledge/glossary/imaging.md).

## Owners and sources

- Stacking algorithm and tone-curve loading: **AIIC** (image processing).
- Image-save and composite workers, time-lapse shooting: **Khối 3**.
- Source priority: latest software > old AIIC Excel ([vn-imageproc](external-docs/vn-imageproc.md)) > Pulstec [ds652](external-docs/ds652.md) (reference only). The old Excel only mentions focus stacking and has no tone curve; this page describes the software.

## When stacking runs (Khối 3 flow)

- Only for a well with embryos, when `DishInfo.ini [FOCUS]` is enabled for the current stage and its slice count is > 0. The stage is chosen by the hours since insemination.
- Two levels:
  - N time-lapse slices (`[TIMELAPSE]<Stage>-Slice` / `-Thickness`);
  - F focus images (`[FOCUS]<Stage>-Slice` / `-Thickness`) around each slice Z.
  - Files are named `NN_MM.jpg` (NN = slice, MM = focus image). The F images of one slice are stacked into `NN_00.jpg`.
- At dish-in, stacking is switched OFF automatically when the total number of shooting wells is > `CombineON_WellLimit` (150).
- When stacking is ON and the total well count is above that limit, the New shooting, AutoSearch and Manual Search screens show a well-limit warning (OK / Cancel; Cancel returns to the screen).
- With stacking OFF there is no composite and no tone curve; the software saves `NN_01.jpg`.

## Pipeline

1. **Save** (Khối 3). Images are saved to `D:/Astec/TL-4/SaveImages/<patient ID>/<dish-in time>_<schedule>_<well>_<zz>_S`. On the last image of a slice the folder is renamed:
   - `_C` + a meta file `focusstacking.meta` (slice count, delete-slice flag, tone curve, JPEG quality, sharpness, last image) when stacking is needed;
   - `_T` when there is no stacking or no image was saved.
2. **Composite worker** (Khối 3) polls the `_C` folders, oldest first, with at most 4 tasks at a time, and starts a stacking task with the values of the meta file.
3. **Stacking task** (AIIC) runs on a shared thread pool (size = number of CPU threads).
4. **Done** → folder `_T` → transfer to the NAS.
5. **Failure** → MSG041204 "Image process depth synthesis failed" (画像処理 深度合成に失敗しました), registered as Information. It is raised as **event log only: no buzzer, lamp or dialog**. The folder still goes `_C` → `_T`, so the slice images are transferred.

- Meta file defaults when a value is missing: slice count 0, delete flag off, tone curve 0 (A), JPEG quality 75, sharpness 0 (OFF), last-image flag off (the last-image flag is never used).
- Start-up clean-up: every `_C` folder left from an abnormal end **with** a meta file is kept and composited normally; folders without a meta file are removed.
- During the run, a `_C` folder whose shooting (patient ID + dish-in time) is not registered in the current run is deleted without compositing. An empty patient folder is removed too. The warning gives the folder name only. A failed delete is retried in the next loop.

## Algorithm

1. **Inputs.** Files `NN_MM.jpg` or `NN_MM.png` with a two-digit MM ≥ 1 in the slice folder, sorted by MM. So at most 99 focus images per slice; `.jpeg` files are never stacked. A missing folder or a slice number < 1 → error.
2. **Read and align.** Each file is read as **8-bit grey, 1 channel**. An unreadable file is skipped silently; the task fails only when no image remains (with no reason given).
   - All images are aligned to the first one by ECC affine registration on half-scale copies (30 iterations, eps 1e-3).
   - If the registration fails for an image, the unaligned original is used.
   - Warping uses reflected borders and nearest-neighbour interpolation.
   - Details of the `CenterOffset` modes: [image-scale-pixel-mm](image-scale-pixel-mm.md).
3. **Focus map** per image = Σ \|I − neighbour\|. `WindowSize` = 1 (default) → 4 neighbours; 0 → 8 neighbours. Border pixels count 0.
4. **Composite** = weighted average per pixel Σ wᵢIᵢ / Σ wᵢ, with w = focus + 1e-6. All images must have the same size and 8-bit depth. The work runs in parallel.
5. **Sharpness** of the stage: 0 OFF → unchanged; 1 Sharp / 2 Normal / 3 Soft → unsharp mask.
   - output = (1 + Amount) × I − Amount × Gaussian blur (σ);
   - when Threshold > 0, only where \|I − blur\| > Threshold.
6. **Tone curve** lookup table on the composite.
   - The order composite → sharpness → tone curve is fixed (customer instruction, 顧客指示).
7. **JPEG.** The grey result is converted to 3-channel colour and written as `NN_00.jpg` (quality from the meta file, optimised).
   - If the write fails: warning "Failed to save composite image", the task fails and the slices are kept.
   - Before the source of 2026-12-01 a failed write was ignored (see C-47 in [design-vs-software](design-vs-software.md)).
8. **Delete slices** when the delete flag is set (from `TL-4.ini DeleteSliceImage`).
   - Only after a successful write, and only the slices that were actually read.
   - Unreadable slices stay. A failed delete gives a warning; the result is still success.

- Load reference (test PC, no pass limit): 2048² × 51 images → 13.1 s, peak memory 1382 MiB; 4096² × 11 → 12.1 s, peak 2621 MiB.
- Timing log entries: `fs_begin` (request), `fs_run_begin` / `fs_run_end` (task), `fs_end` (request → completion).

## Tone curve

| Item | Fact |
|---|---|
| Files | `ToneCurve_A.ini`, `ToneCurve_B.ini`, `ToneCurve_C.ini`: section `[LUT]` + 256 lines `Input-000` … `Input-255`. A and B are UTF-16LE with BOM and CRLF; C is ASCII with LF. All three are read correctly. Built-in templates are byte-identical to the delivered files. |
| Patterns | A = identity · B = negative (255 − i) · C = S-curve (16 → 8, 64 → 61, 128 → 133, 192 → 203) |
| Older C template | 16 → 11, 64 → 51, 128 → 128, 192 → 205 |
| Shape of C | non-decreasing, 0 → 0, 255 → 255; below identity for 1 … 86, equal for 87 … 93, above for 94 … 253 |
| Pulstec | same 3 patterns (調整なし / ネガ・ポジ反転 / S 字トーンカーブ); pattern selection only, no graph screen ([ds652](external-docs/ds652.md) 2.3.7) |
| Runtime location | `C:/ProgramData/Astec/TL-4/ToneCurve/`. A missing file is created from the built-in template, and that run uses identity. |
| Load time | at application start, when the composite worker is created; no reload until restart |
| Applied to | the **stacked image only**, as a software lookup table after sharpness; not to slices, not in the camera. Stacking OFF → no tone curve. |
| Selection | Maintenance › タイムラプス設定, per stage → `DishInfo.ini [TIMELAPSE]<Stage>-ToneCurve` (0 = A, 1 = B, 2 = C; other values → A) → meta file → lookup table |

- Parser rules (confirmed by test):
  - values are assigned by line order; the key name is ignored;
  - a value that is not a number or is outside 0–255 (e.g. `abc`, `300`, `-1`) → 0 (black);
  - an empty value or a malformed line keeps the identity value;
  - fewer than 256 lines → the rest stays identity; more → only the first 256 are used.
- The C template changed. It is copied only when the runtime file is missing, so installed PCs keep the old C curve (see C-48).

## Settings

| Setting | Default | Note |
|---|---|---|
| Maintenance › 深度合成設定: 6 stages (1 / 2 / 4 / 8 Cell, Morula, Blastocyst) × Slice (2–5) / Thickness (1–10 µm) / ON-OFF | 3 / 2 µm / ON | design range differs (see C-112) |
| Sharpness, same screen: 0 OFF / 1 Sharp / 2 Normal / 3 Soft | 0 (OFF) | **no sharpening with default settings**; stored in `DishInfo.ini [FOCUS] <Stage>-Sharpness` (0–3, other → 0); an invalid setting → default; an unknown value is shown as OFF (see C-46) |
| `TL-4.ini [PARAM] DeleteSliceImage` | 0 | the old Excel puts it in the maintenance settings; the software uses this key (see C-45) |
| `TL-4.ini [PARAM] CombineON_WellLimit` | 150 | auto OFF and warning above this well count |
| `ImageProcessing.ini [FocusComposite]` | CenterOffset 0, CenterTarget 0, CenterInterporate 0, CompositeAlgorithm 0, WindowSize 1 | **no effect** in stacking (see below) |
| `ImageProcessing.ini [Sharpness_Sharp]` / `[Sharpness_Normal]` / `[Sharpness_Soft]`: Sigma / Amount / Threshold | 1.698 / 4.346 / 0 · 1.2 / 1.8 / 2 · 0.8 / 0.8 / 5 | ranges σ (0, 10], Amount 0–10, Threshold 0–255; **no effect** in stacking |

- **INI values have no effect.** The composite worker uses its own image-processing instance, which never loads `ImageProcessing.ini`. So stacking always uses the built-in defaults above (see C-41).
  - Sharp, Normal and Soft give different results with these defaults.
  - Up to the build of 2026-11-06 all three used 1.2 / 1.8 / 2 and gave the same result.
- ComLog writes the `[FocusComposite]` values (except the composite algorithm) and the three sharpness lines.
- `WindowSize` meaning differs from Pulstec (0 = 3×3, 1 = 4 neighbours) — see C-43.
- Stacking method differs from Pulstec (per pixel the image with the highest focus index, images shifted to the well centre of image 1) — see C-42.
- Full INI table: [settings-ini](settings-ini.md).

## Camera errors during shooting

- Normal time-lapse: a capture failure aborts the slice. Its images are discarded, the saved `_S` folder is deleted, there is no stacking and the schedule is skipped.
- Takt-time (continuous-Z) path: the images are only flagged with a light / camera error and processed normally ([continuous-z-capture](continuous-z-capture.md)).
- The old statement "the slice is still stacked with fewer images" no longer holds for the normal path.

## Open points

- Downstream: the Image Intelligence Engine V1 reads only the composite `NN_00.jpg`. With focus stacking OFF TL4 saves `NN_01.jpg` (see C-49 and [tl4-to-image-intelligence](../../shared/knowledge/interfaces/tl4-to-image-intelligence.md)). Owners: AIIC / Khối 3 / ASTEC.
- Tone-curve parser: an invalid value becomes 0 (black), values follow line order, reload only on restart.
- `.jpeg` slice files are listed but never stacked.
- When no image can be read, the failure carries no reason.
- `[FocusComposite]` and `[Sharpness_*]` INI values have no effect; decision Q6 is to describe the software as it is (see C-41).
- Sharpness default OFF: old dish settings without the key are no longer sharpened as before. Decision: ASTEC (see C-46).
- Settings workbook "CenterOffset 0 = なし (no correction)" vs the ECC alignment the software runs: see [image-scale-pixel-mm](image-scale-pixel-mm.md).
- Remaining parallel-processing items of the Sharpness fix list (shared thread pool with nested parallel calls) are open (see C-47).
- The template encodings were verified with a test build. The Qt version of the application build was not covered.

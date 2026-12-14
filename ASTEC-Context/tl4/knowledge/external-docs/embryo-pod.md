---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:EMBRYO-POD]
authority: not stated
---
# EMB-POD — Embryo Pod (suregrip) manual and well-pitch drawing EC10-MD

Author not stated. Information only: the delivered TL4 software wins.
- Scope: the "Embryo Pod" culture dish used by TL4 (15 wells): parts, handling, preparation, labels, precautions, well-pitch drawing. Text of the manual is from the PDF text; the drawing and webp excerpts were read after the PL-BrSE's confirmation (no embryo images, no patient data).

## Zip contents (checked)
- The zip holds one duplicated sub-folder: `Kích thước dish Pod-Grid/` is inside the top folder and again as `Kích thước dish Pod-Grid/Kích thước dish Pod-Grid/`, which also contains an inner `Kích thước dish Pod-Grid.zip` (448,369 bytes) and the 5 webp files.
- The two pitch PDFs (top level and inner copy) and the two manual PDFs are **byte-identical** (sha256 of the pitch PDF starts `50160de7…`, manual `0bcdae93…`); the 5 webp files appear in both folders with equal sizes.

## Embryo Pod Manual (suregrip, 2025.11)
| Topic | Content as written | Ref |
|---|---|---|
| Names of parts | Lid; Bottom; Time-lapse Setting Notch; Pipette Washing Well, Washing Wells (x6); Wells (x15); Microwells (x15); Well Number (1-15); Oil Space | p.2 |
| Holding | hold the bottom at opposite sides; hold the lid by both sides, or by its upper and lower edges | p.3 |
| Preparing the dishes | Mineral oil 1.4mL (heavy oil recommended); washing wells 30µL; wells and microwells 30µL. Materials used for product evaluation: mineral oil HiGROW OIL / HiGROW OIL Heavy; culture medium HiGROW OVIT Plus HA (Fuso Pharmaceutical Industries) | p.4 |
| Air bubbles | lift vertically and tap lightly against the desk several times | p.5 |
| Labeling position | concave part 25mm x 6mm; side dimensions given for the long side (about 34mm, 30.6mm, 9.3mm, 7.9mm) and short side (about 15mm, 11mm, 8.5mm) — exact assignment: see original (figure). No recommended or specified label; choose labels proven in incubators, suitable for continuous use at about 37.0°C, low-VOC adhesive | p.6 |
| Precautions | place the embryo in the centre of the microwell, not touching the side walls (contact causes focus shift when the embryo moves); remove all cumulus cells before loading; remove all air bubbles completely (tiny bubbles expand when heated and disturb time-lapse imaging) | p.7 |

## Well-pitch drawing EC10-MD ("Parts diagram", No.27, English)
Title block (read from the drawing): title 部品図 / Parts diagram; model EC10-MD; DWG.No. 2301-0000-00; scale 1:1; unit mm; JIS A4; Rev "–" dated '25/07/01 "初版" (first edition); company ASTEC CO.,LTD.; note that the drawing is ASTEC property and may not be copied or disclosed to third parties; general tolerance table JIS B 0405 medium class: 0.5-6 ±0.1; over 6-30 ±0.2; over 30-120 ±0.3; over 120-400 ±0.5; over 400-1000 ±0.8; over 1000-2000 ±1.2 (unspecified corners = thread chamfer ["糸面取り"]).
Dimensions on the drawing: column pitch **9.00** mm, row pitch **5.25** mm, microwell diameter **Ø0.29** mm; layout 3 columns x 5 rows = wells 1-15 (numbering 1-3, 4-6, … 13-15, row 1 at the top) with 3 round washing wells above and 3 below (6 total, matches the manual). (EMB-POD - drawing)

## Grid-dish excerpts (webp, 5 images; dimension tables in Japanese)
These show a **5 x 5 grid dish** (wells A-E x 1-5), not the 15-well pod: well depth 0.161 ±0.016 mm, well top diameter Ø0.284 ±0.025 mm (25 wells; section "C-C", 15/1), well pitch 0.398 ±0.02 mm (detail "B", 15/1), overall body height 11.93 ±0.25 mm, outer diameter Ø38.99 ±0.25 mm (inspection table "測定箇所 / 検査基準"); further drawing figures show a 6-well ring around a central grid (Ø20, Ø1.6 marks) — details: see original images. (EMB-POD - webp 1-5) Inference (medium): this is the "Grid" dish of the folder name "Pod-Grid" — basis: folder name and the 5x5 layout.

## Link to other KB pages

## Open points
1. Slice-distance spreadsheets (`Docs - TL4 - Khoảng cách slice.zip`) are outside this page.
2. Label dimension assignment (long / short side) needs the original figure.
3. The pod drawing has 15 wells (3x5), the grid images 25 (5x5): the engine enum names `Type25Well` / `Type15Well` match these two layouts (Inference (medium): basis — well counts).

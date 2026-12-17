---
type: reference
owner: quan-nm2
updated: 2026-12-17
sources: [doc:embryo-explorer-1.1.1, doc:EE-source-export-20261112]
---
# Figures of Embryo Explorer 1.1.1 (generated SVG)

Read from the built app 1.1.1 (build 2026-10-30, docs v0.4), from the data inlined in the app, by 2.4_Research_H on 2026-11-12 (T-20261112-04). English names are the app's own AI translation, not reviewed by an expert.

44 figure files, 90 frames, all drawn by the app's figure generator (no photo). The generator writes the 44 SVG files; a build step converts them into the app's figure data. **Change the generator, never an SVG file by hand.**

- Each frame has a name, a drawing and the list of part terms it shows. The drawing is a 240 × 240 box centred on 0,0 (1 unit = 1 µm). Every drawn part carries its part term (→ `parts` in the [content model](content-model.md)); parts of the molecular layer are marked as such. Element IDs get a unique prefix when the figure is rendered, so the same figure can appear twice on a page.
- Colours come from 27 figure colour variables, so the figures follow the light / dark theme. Four shared drawing definitions (grain, halo gradient, relief gradient, frame clip) are used by all figures.
- A reference `file#fN` selects frame N of a file.
- Developer gallery: route `/dev/svg?file=<name>&size=s|m|l`.
- How the generator and the build step work: [content-pipeline](content-pipeline.md#figures).

| File | Stage | Frames | Frame names |
|---|---|---|---|
| bl-exp-1 | D5-D6 | 1 |  |
| bl-exp-2 | D5-D6 | 1 |  |
| bl-exp-3 | D5-D6 | 1 |  |
| bl-exp-4 | D5-D6 | 1 |  |
| bl-exp-5 | D5-D6 | 1 |  |
| bl-exp-6 | D5-D6 | 1 |  |
| cleavage-2 | D1-D2 | 1 |  |
| cleavage-3 | D2-D3 | 1 |  |
| cleavage-4 | D2 | 1 |  |
| cleavage-5 | D2-D3 | 1 |  |
| cleavage-6 | D2-D3 | 1 |  |
| cleavage-7 | D2-D3 | 1 |  |
| cleavage-8 | D3 | 1 |  |
| gardner-variants | D5 | 8 | icm-A, icm-B, icm-C, icm-D, te-A, te-B, te-C, te-D |
| morula | D4 | 1 |  |
| oocyte-gv | D0 | 1 |  |
| oocyte-mi | D0 | 1 |  |
| oocyte-mii | D0 | 1 |  |
| ph-ac | D1-D2 | 2 | transient-furrow, one-cell-two-nuclei |
| ph-arrest | D2-D3 | 2 | four-cells, same-24h-later |
| ph-blastomere-vacuole | D2 | 2 | after-cleavage, nuclei-visible-vacuole-persists |
| ph-cc | D2 | 1 |  |
| ph-cl | D2-D3 | 3 | four-cells, lysing, lost |
| ph-collapse | D5 | 4 | expanded, gap, collapsed, re-expanded |
| ph-dc-variants | D1-D2 | 4 | two-cells, dc2-two-to-five, zygote, idc-one-to-four |
| ph-dc | D1-D2 | 3 | pn-faded, tripolar, three-cells |
| ph-exclusion | D4 | 2 | start, compacted-with-excluded |
| ph-extrusion | D4 | 2 | compacted, extruded |
| ph-fragment-resorption | D2 | 3 | fragments, shrinking, resorbed |
| ph-fragmentation | D3 | 3 | lt10, 10-25, gt25 |
| ph-hatching | D5-D6 | 4 | expanded, herniating, hatched, early-technical |
| ph-mnb | D2 | 3 | no-nuclei, nuclei-visible, nuclei-gone |
| ph-oocyte-dysmorphism | D0 | 4 | vacuole, ser, refractile, giant |
| ph-pn-variants | D1 | 6 | pn-not-observed, 1pn, 2pn, 2-1pn, 3pn, not-apposed |
| ph-post-warm | post-warm | 2 | post-warm-shrunken, re-expanded |
| ph-rapid-cleavage | D2 | 3 | t2, interval-lt-5h, t3 |
| ph-rc | D2 | 3 | four-cells, fusing, three-cells-binucleate |
| ph-strings | D5 | 1 |  |
| ph-two-icm | D5 | 1 |  |
| ph-uneven-2cell | D2 | 1 |  |
| post-d7-implantation | post-D7 | 3 | cs4-attachment, cs5-invasion, cs5c-6-embedded |
| zygote-2pn | D1 | 1 |  |
| zygote-pb2-only | D0-D1 | 1 |  |
| zygote-pn-faded | D1 | 1 |  |


`post-d7-implantation` is not referenced by any content entity through `svg` / `svgFrame` (it is used directly by the After-D7 page). `gardner-variants` holds the ICM / TE grade variants that the Gardner tool composes with `bl-exp-3…6`.

---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:VN-ASTEC_PolygonDrawing_ProjectQuotation_20250624#Quotation-Scope, user:quan-nm2@2026-11-19]
authority: FJS
---
# AI feedback and polygon drawing: quotation of 2025-06-24

Summary of the FJS quotation for ASTEC `VN-ASTEC_PolygonDrawing_ProjectQuotation_20250624.xlsx` (Rev. 1.00) and the demo material of the same set (three demo videos of 2025-07, three Viewer screenshots). A plan and estimate, not a record of what was built: the delivered software wins. The demo material uses fake embryos and fake IDs (PL-BrSE, 2026-11-19); sample values, names, e-mails and chat quotes are not copied. The videos were not viewed.

## Background

- Meeting of 2025-05-23: ASTEC asked whether AI output could be shown as **outlines (polygons)** instead of key points, and chose "draw an outline around each cell".
- The feedback function of the earlier Viewer (TL3 / TL4) and of the demo app labelled PN and cells with key points.
- Goal: one display and labelling style (polygon) for AI results and feedback, with feedback data in the same structure as Label Studio data, for later re-training.
- Labelling method requested by ASTEC: the user draws a **circle** with pre-made dots on the object, then drags the dots to cover it. The same method is added to Label Studio, to label faster than clicking many contour points.

## Scope and estimate

| Module | Hours (research / code / unit test / combined test / system test) | Content |
|---|---|---|
| Viewer (TL3 / TL4) | 40 / 264 / 48 / 8 / 8 = 368 | Adapter receives polygons from the AI module ("embedded Python", chosen by ASTEC); Engine stores polygon results; Viewer polygon drawing, labelling, save / read, UI aligned with the demo app; installer, feedback test, cloud backup test, user guide |
| Demo app (web app on AWS, test and production) | 24 / 184 / 40 / 8 / 8 | Polygon save on the inference server; display, labelling, save |
| Label Studio | 16 / 112 / 24 / 0 / 8 | Circle-and-dots polygon drawing |
| AI module | 24 / 128 / 16 / 0 / 0 | Polygon data structure; model output → polygons; **a new AI02 model that locates MicroPN** |
| **Total** | **960 h** | 6.0 man-months of development; 7.5 man-months quoted with management and Japanese support |

## Screens

- Viewer: AI results drawn as polygons on the image; Feedback tab with Correct / Not correct per AI result; labelling from key points to polygons.
- Demo app: the same change in "Annotation Mode".
- Label Studio: circle-and-dots drawing.

## Relation to the delivered software

- Polygons in the Viewer feedback tab: PN green, MicroPN blue, Cell red ([viewer-handover.md](viewer-handover.md)). The EMR API draws `NN-result.json` with the same colours.

## Open points

- The quotation names the Viewer "Astec Oocyte Intelligence" and "DNP Viewer (TL3/TL4)". The naming history is not confirmed.
- Whether all 960 h were ordered and built is not in the documents.

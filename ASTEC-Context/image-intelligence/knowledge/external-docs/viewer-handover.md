---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:Handover-Document-Viewer#1-4]
authority: not stated
---
# Viewer handover document

Summary of the Viewer handover note (`Handover Document.docx`, Vietnamese, 12 screenshots, no date or author). The screenshots show Viewer version 1.0.63, older than the delivered 1.0.82. Where the document differs from the delivered software, the software wins. Patient-like sample values in the screenshots are not copied.

## 1. Settings window

Window "Astec Image Intelligence settings", tabs General Settings, Incubator Settings, Advanced Settings, Annotation Settings, List of Hidden Dishes, Barcode settings.

| Setting | Tab | Behaviour |
|---|---|---|
| Annotation Export Mode: Clinic / Research | General Settings | Excel export of the All Patients screen. **Clinic**: one sheet with automatic and manual annotations, manual overwrites automatic. **Research**: two sheets, "Annotation" (as Clinic) and "AI Result" (AI results only) |
| Hide analysis graph result | Advanced Settings | Hides the graph area of the Well View |
| Hide feedback tab | Advanced Settings | Hides the Feedback tab |
| Enable auto annotation | Annotation Settings | Off: AI results are not read; only manual annotations are shown |

## 2. All Wells screen, Annotate tab

The Annotation List (per well: Grade, Viability, Genetics, Total, Oocytes, PN classes, t-times) reads, per well: `NN-annotation.json` (AI), `NN.csv` (manual, preferred), `NN-v3.txt` (AI). `NN` = two-digit well number.

## 3. Well View

- **Analyze tab**: PN, CL and Grade graphs (can be hidden). Annotation list tagged Manual / Auto. Evaluation boxes PN / DC / MicroPN / RC, refreshed when the result files change; clicking a label jumps to its frame. LifeWhisperer "Analyze / Reanalyze": the Viewer takes a snapshot, then asks the Engine. Blastocyst score Total / Viability / Genetics and oocyte score. For an oocyte, total, viability and genetics are 0.
- **Annotate tab**: manual annotation always overwrites AI. Right-click deletes, double-click jumps to the frame. Sequence buttons (0PN, 1PN, 2PN, ≥3PN, microPN, UB, DC1, DC2, MN), frame buttons (tPB2, tPNa, tPNf, t2–t12, tSC, tM, tSB, tB, tEB, tHB), Deg / Length / Area, measurement tools. Buttons are defined under Annotation Settings.
- **Image tab**: zoom, brightness, contrast, sharpness, stabilise, reset. They affect the LifeWhisperer analysis. Export of video, images and snapshot (= exactly what is on screen). At Analyze, the snapshot is taken first, so a customer who snapshots first and analyses later on the web gets the same result.
- **Feedback tab**: graph of the frames with polygons; "Rate the AI results in the current image": Correct / Incorrect per frame. Polygon types PN (green), MicroPN (blue), Cell (red). Circle tool = polygon by drag, arrow tool = polygon by points. Drag points to edit, right-click to delete. Feedback table: polygon count by type and frame.
- A button next to the camera button shows the AI result as a contour (rainbow) or as polygons.

## 4. Timeline screen

Rows = wells, columns = events (1PN, 2PN, DC1, DC2, t2–t6 …). Options All Frames / Specified Time Frame / Annotation Frame. Back, Reload, Export, Analyze. "Analyze" runs a batch analysis of the chosen cells, like Analyze in the Well View.

## Differences with the delivered software

1. The document names the LifeWhisperer result file `NN-lw.csv` and the image settings file `lw.csv`. The software uses `NN-lw.txt`. No `lw.csv` exists.
2. Version 1.0.63 in the screenshots against 1.0.82 delivered: screens may have changed.

## Open points

- Where the Image-tab settings are saved: ask the Viewer team.
- The original screenshots contain patient-like sample values: treat the original as ASTEC-internal.

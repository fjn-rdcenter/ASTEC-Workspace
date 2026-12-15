# Astec Image Intelligence – Well View
# Feedback › AI Annotation — Complete Implementation Spec (AI-01 … AI-09)

> **Status:** APPROVED — source of required behaviour · **Created:** 2026-10-26
> **Related plans:** [`docs/paddlr/plans/`](../plans/) · **Assets:** [`schemas/`](2026-10-26-ai-annotation-feedback/schemas/), [`screens/`](2026-10-26-ai-annotation-feedback/screens/)
> **Migrated from:** `docs/feedback/specs/AI_Annotation_Feedback_Spec_EN.md` (HSIW migration 2026-11-17, D-187)

| Item | Value |
|---|---|
| Product | Astec Image Intelligence – Well View |
| Scope | Right-hand panel, tab **Feedback › AI Annotation**, modules AI-01 … AI-09 (~~AI-08 is undefined – do not implement~~ **[Changed 2026-12-03, D-204]** AI-08 Morphometry Engine, §8b; **[Added 2026-12-03, D-208]** AI-10 Gardner Grade Composer, §8c) |
| Platform | Desktop, **Qt5 / C++ (Widgets)** |
| Design source | Canvas "Astec Image Intelligence – Well View", Page 1 → Page 9 (screenshots are provided alongside this file) |
| Status | Draft v1.1 – single merged document (replaces the Vietnamese spec and the earlier English Feedback spec) |

**How to use this document (for the coding agent):** Screenshots are the source of truth for pixels (spacing, exact colours, look). This document is the source of truth for **behaviour, data, constraints, text strings, and structure**. Items marked **[Proposed]** are agreed design proposals not yet fully confirmed; items in §13 are open questions – implement the stated default and keep it easy to change. Do not invent extra columns, buttons or fields.

**Screenshot exception [2026-10-28, D-92]:** the info chip at the top-left of the image in the AI-03, AI-04, AI-07 and AI-09 screenshots (`(pending · not saved)`, `t5 recorded at …`, `ICM A   TE B   Frame 46:11`) is **not implemented**; ignore it.

---

## Table of contents
1. Glossary
2. Overall layout
3. Shared components (timeline, AI Module, Frame review (was Correct/Incorrect), toggle style, colours, table conventions, Upload)
4. Common data & behaviour rules
5. Group A – Regions: AI-01 PN, AI-02 microPN, AI-05 Cell, AI-06 Embryo Structure Segmentation
6. Group B – Intervals: AI-03 DC, AI-04 RC
7. Group C – Stage marks: AI-07
8. Group D – Graded regions: AI-09
8b. Group E – Measurements: AI-08 Morphometry Engine **[Added 2026-12-03, D-204]**
8c. Group F – Score: AI-10 Gardner Grade Composer **[Added 2026-12-03, D-208]**
9. Constraint summary table
10. Keyboard shortcuts
11. Qt5 implementation notes
12. Suggested C++ data model
13. Open issues & defaults
14. Feedback files (save / reload) **[Added 2026-11-02, D-115 … D-122 – planned, not built]**

---

## 1. Glossary

| Term | Definition |
|---|---|
| **Frame** | One time-lapse timepoint. Selected with the **horizontal slider** under the image. Displayed as elapsed time `HH:MM` since insemination (e.g. `46:11`). |
| **Slice** | One focal plane within a frame (many per frame). Selected with the **vertical dotted slider** at the image side. Displayed `index/total` (e.g. `51/101`) plus focal offset (e.g. `0 µm`). |
| **Module** | One AI model (AI-01 … AI-09), chosen in the **AI Module** field. Each has its own tools and labels. |
| **Component** | Drawing/marking tool: Polygon, Key Point, Points, Ring, Start/End/None. Describes *how* a shape is made – **never stored, never shown in tables**. |
| **Annotation item / Label** | Class assigned to an annotation (PN, Cell, DC1, tPNa, ICM …). |
| **Region** | One closed shape on the image (polygon or ring) bound to 1 frame + 1 slice. |
| **Event** | A time span [Start, End] with one label (AI-03/04). |
| **Mark** | One timepoint with one stage label (AI-07). |
| **Group** | AI-09: all regions of the same Item (ICM, TE or Blastocoel) + Frame + Slice; they share one Grade. |
| **Ring** | A region made of two closed contours, outer and inner; the filled area is the band between them, and the hole is not part of the region (`OddEvenFill`). Drawing and editing: §5.7. |
| **Source** | `Auto` (produced by the AI) or `Manual` (created/edited by the user). |
| **Toggle button** | Two-state button, unpressed / pressed (see §3.4). |

---

## 2. Overall layout

Design size 2000 × 1124 px, three columns:

| Column | Content |
|---|---|
| Left (≈ 360 px) | Patient, Incubator, Drawer, Well grid (A–E × 1–5), Memo |
| Middle (≈ 1075 px) | Patient info; well image; vertical **slice** slider; playback controls + horizontal **frame** slider; Well Control (Prev/Next) |
| Right (≈ 527 px) | **This spec**: tabs, annotation area, Feedback table, Upload buttons |

### 2.1 Tabs
- Level-1 tabs: `Details | Analyze | Annotate | Image | Feedback` (**Feedback** active).
- Inside Feedback, sub-tabs: `AI Annotation` (active) | `Culture Environment` (§15, D-176; ~~out of scope~~).

### 2.2 Right-panel vertical order (top → bottom)
1. Level-1 tabs and sub-tabs
2. Timeline 0–240 h (§3.1)
3. **AI Module** row (§3.2)
4. ~~**Feedback** row: Correct / Incorrect (§3.3)~~ **[Changed 2026-11-04, D-138]** **Frame review** row: `Open` / `Locked` (§3.3), AI-01 / 02 / 05 / 09 only
5. Annotation area (module specific)
6. **Feedback table** (module specific)
6a. **Evaluation panel** – AI-01 and AI-02 only: AI value, annotator value, `Set …` dropdown (§3.8) **[Added 2026-10-29, CR D-111; redesigned D-114]**
7. Buttons **Upload Images Data** / **Upload Annotation Data** (pinned to bottom; ~~shown, no action yet – §3.7, D-113~~ action: §3.7, D-181 / D-190)

### 2.3 Image-viewer overlays (context for the panel)
- Regions: fill alpha ≈ 0.40–0.50 + 1.5 px solid stroke in the label colour. A white rounded **badge** with the item number/name in the label's dark text colour sits on each region (e.g. `TE-1`, `3`). **[Changed 2026-11-04, D-144]** The round **number badge** (Group A) sits just outside the top-right corner of the region's bounding box (centre = corner + (7, −7) screen px), touching the corner, so it never covers a small region (e.g. micro PN). The AI-09 name badge stays centred on the corner. **[Added 2026-11-05, D-147]** A badge that would leave the visible image view (region at the right / top edge after zoom or pan) is moved just inside the view, so it stays visible, clickable and draggable; a region completely outside the view keeps its badge outside.
- **[Changed 2026-10-28, D-92]** No info chip on the image: nothing is drawn at the top-left corner by the AI Annotation layer (the white well caption of the viewer stays). ~~Translucent info chip top-left of image (`rgba(255,255,255,.92)`, 1 px `#888` border, 4 px radius, 16 px text) showing context (frame, and module data such as grades).~~
- Selected row ⇒ its region is emphasised (thicker stroke). Hover row ⇒ region highlight.
- **Row hover [Added 2026-11-10, D-164]:** while the pointer is over a Feedback-table row, its region is drawn with a **3 px border** in the label colour, on top of the unselected regions, **without the white halo** (the halo marks a *selected* region). Only a region visible on the current frame + slice; a row of another frame / slice or a hidden region shows nothing and never jumps. AI-09: group row → every shape of the group, child row → that shape. A selected region keeps its selected look. Display only: no selection change, no undo step, nothing saved. Draw order: other regions → their badges → hovered regions → selected regions.
- **Selected-region highlight [Added 2026-10-27, DECISIONS D-64 … D-69]** (Group A and D, every module that draws regions):
  - The highlighted region = the **selected** region (`SelectedRegion`): row click, row double-click / edit mode, a just-pasted region, and – once built – a click on the region in the image. One at a time; **hidden regions draw nothing, no halo** (D-23/D-55).
  - It keeps its own border in the label / group colour at **3 px** (thicker stroke, as before, D-67) and gets an extra **halo outside the border**: a **white `#FFFFFF` 2 px band with a 1 px dark `#1A1A1A` outer edge**. Fixed colours from the shared palette (§3.5), never derived from the label colour (D-65).
  - Widths in **screen pixels**, constant at every zoom (cosmetic pen) (D-65).
  - Technique (D-66): a double stroke (dark, then white) **clipped to the outside of the region** (outside the outer contour; for a Ring also inside the hole), drawn **before** the fill and the border, for the highlighted region only. Because of the clip it never covers the translucent fill or the border.
  - Draw order (D-66, D-68), bottom → top: all other regions → badges of all other regions → highlighted region: halo → fill → 3 px border → live warning (red dashed) → vertex handles → add-vertex cue (D-154) → badge (incl. edit-mode ring + move icon). Vertex handles, the add-vertex cue and the badge are always above everything. Other regions are drawn exactly as before.
  - It follows the drawn shape exactly, including the live preview during vertex, inside and badge drags and right after paste.
  - Live out-of-image / self-intersection warning (D-43, D-67): both kept – the red dashes stay on the border line, the halo stays outside it, so they never hide each other.
  - Drawing only; hit testing (D-45, D-153: badge → vertex → edge → inside) is unchanged. Not clipped to the image, so a region touching the image edge still shows its halo.
  - ~~Not part of this change: the row **hover** highlight of §2.3 / §4.4 (D-69).~~ **[Changed 2026-11-10, D-164]** Row hover is built: see *Row hover* above.
  - Reference rendering (not a design): `2026-10-26-ai-annotation-feedback/screens/region-highlight-reference.png` (D-69).

---

## 3. Shared components

### 3.1 Timeline (0–240 h) – custom-painted widget

Horizontal bands, top → bottom:

| Band | Y (px) | Content |
|---|---|---|
| Legend + "現在" flag | 0–14 | Colour legend for the active module; flag `現在 : <hours>h` (e.g. `現在 : 186h`) |
| **Label lane** | 17–29 | Marks where annotations exist (below) |
| Phase band | 31–53 | Phases 0–20 h / 20–68 h / 68–168 h / 168–240 h |
| Image availability | 53–59 | Dark = images exist (画像あり), light = not yet (画像なし) |
| Hour axis | 62–80 | Ticks at 0, 20, 68, 168, 240 h |

- Position formula: `x = 8 + hours × (width − 16) / 240`.
- A vertical "現在" line crosses the whole timeline.
- Hover → tooltip (time, label, count). Click → jump to nearest frame.

**Interactive timeline – shared by every module [Added 2026-10-27, DECISIONS D-49 … D-57]**
- *Where annotations exist (D-49, D-51, D-55).* The label lane shows one mark per frame that has at least one **visible** record, using the per-module rendering in the table below, in the label / group colour of the shared palette (§3.5) – never one colour for all modules. AI-01/02/05: one dot per frame with ≥ 1 region on **any slice** of that frame. Many records on one frame → still one mark; the tooltip shows the count. Frames without records show nothing. Hidden records are not marked (§3.6). Marks update live on create, remove, paste, move to another frame/slice, hide/show and undo/redo.
- *Data hook (D-49).* Each module's table model provides its marks (`TimelineMarks(currentFrame)`); the timeline only draws them. **[Changed 2026-10-28, D-93]** AI-03 / AI-04 (as AI-09) build their marks from a pure logic function (`AiIntervalLogic::TimelineBars`) in the panel instead of the table model.
- *Valid range (D-50, D-52).* Valid targets are the frames of the current well, from the **first to the last frame**. The areas **before the first** and **after the last** frame are drawn muted with a not-allowed cursor; a click there is ignored.
- *Click and drag (D-50, D-52, D-56, D-58, D-61).* A press inside the valid range but outside the marker hit area **jumps to the nearest valid frame at once and grabs the marker**; releasing without moving is the click-to-navigate, continuing to drag scrubs exactly like a marker drag (D-61, clarifies D-50: press-and-drag scrubs from anywhere inside the valid range). Presses in the muted areas outside the range are ignored (except inside the marker hit area, D-59). Press-and-drag scrubs: the pointer position snaps to the nearest valid frame (also when dragged outside the range); a new frame is requested only when that nearest frame changes and at most every **100 ms**; the final frame is always requested on release.
- *Current-frame marker (D-53).* A thin dark vertical line (`#333`, 1.5 px) across the label lane and the phase band, with a small triangle on top, shows the displayed frame and follows every other way of changing the frame. The `現在` line stays as it is and is **not** draggable. Marks (dots etc.) stay visible under the marker.
- *Dragging the marker – the main way to scrub (D-58) [Added 2026-10-27].*
  - **Grab:** press on the marker (line or triangle) and drag horizontally. Hit area = **±6 px** around the line, full height of label lane + phase band, plus the triangle's bounding box (D-59). Inside the hit area the marker wins over a click-to-navigate and over the muted-area rule (e.g. at the last frame the part of the hit area that lies in the muted area still grabs the marker).
  - **Follow:** the marker is drawn at the **snapped** frame (nearest valid frame to the pointer), never between frames; the viewer shows that frame. It never goes before the first or after the last frame (e.g. last frame 18:30 → the marker stops at 18:30). A drag that started on the marker keeps tracking the pointer and snapping even when the pointer leaves the timeline horizontally or vertically.
  - **Throttle (D-56):** a frame is requested only when the snapped frame changes, at most every 100 ms (a pending change is sent when the 100 ms have passed, even if the pointer stops); the final frame is always requested on release.
  - **Threshold:** the drag starts after `QApplication::startDragDistance()`; press + release on the marker below it does nothing.
  - **Cursor (D-62):** open hand on hover over the marker hit area, closed hand while dragging (same as the badge, D-46); not-allowed over the muted areas; pointing hand elsewhere in the valid range.
  - **Tooltip while dragging:** next to the marker, `HH:MM · Frame n/N` of the snapped frame (the hover tooltip is suppressed while dragging).
  - **External frame changes** (slider, ←/→, row jump) while dragging do not move the marker; the drag wins until release. When not dragging, the marker follows every frame change.
  - **Esc (D-60)** during a drag (marker drag or press-elsewhere drag) cancels it: the marker returns to the frame that was current **before the press** and that frame is requested. This Esc is consumed: it does **not** end edit mode, cancel a shape or clear a pending event. Esc is caught only while a timeline drag is in progress; outside a drag it keeps its existing meaning (§10). Fits D-54.
  - Edit mode is kept (D-54).
  - **Losing the mouse (D-63):** window deactivated (Alt+Tab), widget hidden → the drag ends as a release on the last snapped frame. **Exception:** a well or dish change during a drag ends the drag **without requesting any frame** (the old frame list is no longer valid).
- *Tooltip (D-50).* `HH:MM · Frame n/N` plus the marks under the cursor (label and count).
- *Navigation rules (D-50, D-54).* Same as the frame slider: only the frame changes (the slice is kept; composite mode unchanged, D-31); ~~an unfinished shape is cancelled (as on any frame change)~~ an unfinished shape is kept and comes back on its frame (§5.4, **[Changed 2026-12-08, D-212]**); **edit mode is kept** (D-54), like the slider, ←/→ and row jump.
- *Keyboard (D-57).* No separate keyboard focus; the app-wide ←/→ frame stepping is used.

**Label lane per module**

| Module | Rendering |
|---|---|
| AI-01, 02, 05 | Filled dot in label colour at every frame that has ≥ 1 region. Current frame: larger dot (radius 5 px) with a thin white ring and an outer ring in the **dot colour**, so the visible outline is the dot colour **[Clarified 2026-12-01, D-201]**. |
| AI-06 | Small column split into stacked colour cells, one per label present in that frame. Current frame: black outline. **[Changed 2026-10-28, D-105 – from the screenshot]** Column 6 px wide at each frame with ≥ 1 visible region (any slice); the label lane is split **equally** among the labels present, top → bottom in **label-definition order**, base colours. Current frame: **2 px white gap + 1 px `#333` box** (as AI-09). Legend `Labeled frame (color = label)` with a mini three-cell swatch (Zona Pellucida / Whole embryo / ICM). Tooltip `46:11 · Zona Pellucida ×1 · ICM ×2` (TODO: confirm). |
| AI-03, 04 | Horizontal bar from Start to End per saved event, label colour. **Pending (unsaved) event = striped bar.** **[Clarified 2026-10-28, D-93 … D-96, D-99]** One bar row: saved bars in Start order, the striped bar last (on top); hidden and no-interval events have no bar; the striped bar only when the pending event has Start **and** End, label colour or grey `#888` before a label is picked; the saved event being edited shows only the striped bar; no emphasis for the current frame or selected row. Tooltip `DC1 · 44:31 → 46:11 (01:40)` (` (pending)` appended). |
| AI-07 | Thin vertical tick per recorded stage, coloured by stage group. **[Clarified 2026-10-28, D-107 – from the screenshot]** 2 px wide over the whole label lane, pixel-snapped, in the group **text** colour; drawn in stage order (stages on one frame share the x position, the later stage on top); no special look for the current frame (the marker shows it). Tooltip `46:11 · t5`. Legend `Pronuclei · Cleavage · Compaction · Blastocyst` with 3 × 10 px bars in the text colours. Marks built in the panel from `AiStageLogic::TimelineTicks` (as D-93). |
| AI-09 | **[Changed 2026-10-27, D-87]** Three-slot column at each frame that has ≥ 1 visible group (any slice): fixed slots top → bottom **ICM / TE / Blastocoel**, each in the item's **text** colour (`#C62828` / `#B45309` / `#006D77`); a slot stays empty when that item has no visible group at the frame. Current frame: `#333` box around the column with a 2 px white gap. Legend: a mini three-cell swatch + `Graded frame (ICM / TE / Blastocoel)`. Tooltip: `HH:MM · ICM A · TE B · Blastocoel 4` (only items that have a group; `—` for no grade). (Was: two-cell column red/orange.) |

Repaint on every model change.

### 3.2 AI Module row
- Layout `grid-template-columns: 112px minmax(0,1fr)`: left label `AI Module:` (fixed width, no wrap) + right combobox (stretches), showing e.g. `AI-01 PN`.
- Long names elided with "…"; the ▼ arrow stays at the right edge and never overlaps text.
- Changing module swaps the annotation area and the table. Unuploaded data of the previous module is **kept** during the session.
- **[Added 2026-11-12, D-183 – user request, not in the screenshots]** The combobox lists only the modules enabled in Config › Advanced › 解析結果表示 › `Feedback AI modules (n/8)…` (**[Changed 2026-12-03, D-204]** `(n/9)` with AI-08; **D-208** `(n/10)` with AI-10) (directly below `Hide feedback tab`; all enabled by default). A disabled module is only hidden from the combobox – its data and feedback file are kept. If the shown module is disabled, the panel switches to the first enabled one. All modules disabled → the Feedback tab is hidden.
- **[Added 2026-11-04, D-130 – user request, not in the screenshots]** Button **`Sync AI Data`** right of the combobox (30 px high, light button). Enabled for AI-01 / AI-02 only (other modules: disabled, tooltip `Not available for this module`). A click loads `NN-ai01.json` / `NN-ai02.json` of the current well as `Auto` regions + the Evaluation AI value: ~~TL4 dish → toast `AI sync is not supported for TL4 dishes yet`;~~ **[Changed 2026-11-04, D-143]** TL4 dishes are synced too (AI coordinates = original 2048 pixels, shown at ½, saved back in original pixels); no file → `No AI data for AI-01 in well 01`; ~~well with data → question `Replace the n Auto regions of AI-01 in well 01 with k regions from the AI? m Manual regions are kept.` (default No); done → toast `AI-01: k regions loaded, s skipped`~~ **[Changed 2026-11-04, D-139 / D-140] sync per frame:** locked frames (§3.3) are never changed; on an unlocked frame the `Auto` regions are replaced only when the AI result differs (an AI entry without polygon removes them); `Manual` regions and frames not in the AI file are kept. Nothing to change → toast `No new AI data for AI-01 in well 01 (25 frames unchanged, 3 locked)` (no question, no undo step; D-142). Otherwise always a question (default No): `Sync AI data – AI-01, well 01` / `AI result: 30 frames` / `• 10 new frames` / `• 4 frames updated (AI regions replaced)` / `• 16 locked frames kept (not changed)` / (only when > 0, D-142) `• 3 open frames have your edits (Manual kept, AI regions may be added again)` / `Continue?`; done → toast `AI-01: 10 new frames, 4 updated, 16 locked kept, 0 skipped` with Undo (one step `Sync AI data`); re-sync never duplicates regions; the result is autosaved; every run except TL4 / unsupported is logged in `feedback/ai-sync.log` (D-135; locked frames as `SKIP … reason=frame locked`).

### 3.3 Frame review row (was: Feedback row Correct / Incorrect) **[Changed 2026-11-04, D-137 … D-141 – built, app check pending]**
- **Why:** AI results arrive in parts (e.g. first 10 frames, later 30) and can differ for the same frame between runs. A frame the annotator has reviewed is **locked**; `Sync AI Data` (§3.2) never changes a locked frame. A locked frame counts as correct.
- Title **`Frame review`** + **one** toggle button (`UiToggleButton`, 124 × 28 px, 15 px text, colour `#546E7A`): **`Open`** + open-padlock icon (not locked) / **`Locked`** + closed-padlock icon (locked, pressed look §3.4). Pressing toggles the lock of the **current frame** (all slices) of the current well + module; undoable (`Lock frame` / `Unlock frame`). Disabled while no frame is shown. Tooltips `Open: Sync AI Data may replace the AI regions of this frame. Click to lock.` / `Locked: Sync AI Data does not change this frame. Click to unlock.`
- ~~**Auto-lock:** adding, editing (vertices, move, Move to) or removing a region, setting an AI-09 grade, removing an AI-09 group locks the frame in the same undo step (undo returns the frame to its previous state).~~ **[Changed 2026-11-04, D-142]** **Only the button locks / unlocks.** Editing, adding, removing regions, AI-09 grades / Move to / remove group, opening / viewing / selecting a frame, **Hide** and `Sync AI Data` never lock. Lock the frames you have reviewed before syncing: on an open frame whose AI result changed, sync replaces its `Auto` regions and keeps `Manual` ones (an edited Auto region gets its AI copy again, a removed one can come back); the confirmation warns about such frames.
- Shown on **AI-01, AI-02, AI-05, AI-09** only (row and separator hidden on AI-03 / 04 / 06 / 07: intervals and stage marks are not per frame; AI-06 has no AI result to sync, so no lock is needed). Saved in a separate file (§14.10).
- ~~Label `Feedback` + two buttons: **Correct** (green `#3CCF4E`) and **Incorrect** (red `#E8211F`). Row height 55 px, buttons 28 px high. Identical layout on all modules (match AI-01).
- Mutually exclusive toggles (pressing the active one clears the verdict). Stored value `None | Correct | Incorrect`.
- Meaning: overall verdict on the AI result of the module at the current frame (scope is open issue §13-5).~~ (Correct / Incorrect removed from the UI, D-138; hidden before by D-127.)

### 3.4 Toggle-button convention (every toggle: tools, labels, grades, Start/End/None, stage buttons, Frame review)

| State | Look |
|---|---|
| Unpressed | Solid fill in the button's own colour, 1 px border same colour, white text, soft shadow `0 1px 2px rgba(0,0,0,.25)` |
| Pressed | Washed-out fill (colour ≈ 55 % mixed with white) with a fine diagonal dot/hatch pattern (`repeating-linear-gradient(45deg, rgba(255,255,255,.22) 0 1px, transparent 1px 3px)`), **2 px border in the full colour**, text `rgba(255,255,255,.92)` with 1 px dark text-shadow, no drop shadow |

This matches the existing system – keep it. Pressed text has low contrast (open issue §13-7); allow bolder weight in `:checked`. Each button needs an accessible name (e.g. "ICM grade A").

### 3.5 Label colours
Each label has a **base colour** (region fill/stroke, timeline dot, unpressed button) and a **text colour** (darker; used for text in tables and badges).

| Module | Label | Base | Text |
|---|---|---|---|
| AI-01 | PN | `#E53935` | `#B71C1C` |
| AI-02 | microPN | `#D81B60` | `#AD1457` |
| AI-03 / 04 | DC1 / RC1 | `#C25E00` | `#C25E00` |
| AI-03 / 04 | DC2 / RC2 | `#6E46C9` | `#6E46C9` |
| AI-03 / 04 | Normal | `#2F855A` | `#2F855A` |
| AI-05 | Cell | `#00897B` | `#00695C` |
| AI-06 | Zona Pellucida | `#1E88E5` | `#1565C0` |
| AI-06 | Whole embryo | `#43A047` | `#2E7D32` |
| AI-06 | Blastocoel | `#00ACC1` | `#006D77` |
| AI-06 | ICM | `#E53935` | `#B71C1C` |
| AI-06 | TE | `#FB8C00` | `#B45309` |
| AI-06 | Blastomere boundary | `#8E24AA` | `#6A1B9A` |
| AI-06 | Fragment | `#8D6E63` | `#5D4037` |
| AI-06 | Perivitelline Space | `#FDD835` | `#8A6D00` |
| AI-06 | Hatching opening | `#D81B60` | `#AD1457` |
| AI-07 | Pronuclei group (tPNa, tPNf) | `#E53935` | `#C62828` |
| AI-07 | Cleavage group (t2 … t9+) | `#1E88E5` | `#1565C0` |
| AI-07 | Compaction group (tSC, tM) | `#8E24AA` | `#6A1B9A` |
| AI-07 | Blastocyst group (tSB, tB, tEB, tHN) | `#00897B` | `#00695C` |
| AI-09 | ICM | `#E53935` | `#C62828` |
| AI-09 | TE | `#FB8C00` | `#B45309` |
| AI-09 | Blastocoel **[Added 2026-10-27, D-74, P-15]** | `#00ACC1` | `#006D77` |
| AI-09 | Component buttons (Polygon/Key Point/Ring) | `#1E7BF0` | – |

Keep one central palette used by image, buttons, table text and timeline so they cannot drift. (Pressed grade buttons use neutral `#455A64`.) **[Superseded for AI-09 by D-03: pressed = washed item colour.]**
**AI-06 colour use [Added 2026-10-28, D-104]:** the Annotation item chips use the label's **text** colour (screenshot; white text on the base `#FDD835` would be unreadable); region fill / stroke, swatches and timeline cells use the base colour. AI-01 / 02 / 05 chips keep the base colour.
**AI-07 colour use [Added 2026-10-28, D-107]:** stage buttons, recorded captions, timeline ticks and legend bars use the group **text** colour (screenshot); the table Stage cell uses a 4 × 14 px bar in the **base** colour + the name in the text colour.
**AI-09 colour use (from the screenshot, P-16):** region fill/stroke and swatches use the **base** colour; item chips, grade buttons, timeline cells and the legend swatch use the **text** colour (the screenshot draws the ICM buttons in `#C62828`, the Blastocoel buttons in `#006D77`).

### 3.6 Feedback table – common conventions
- Title bar (34 px): left `Feedback table:` (18 px bold); right a small summary string (13 px, `#444`).
- Header row 28 px, bg `#c9c9c9`, 15 px semibold; body bg `#efefef`; rows 30 px alternating `#ececec` / `#f4f4f4`; empty striped rows fill the remaining height (cosmetic); footer hint 12 px `#555` on `#e4e4e4`.
- **Current-frame rows [Added 2026-11-10, D-165]:** rows of the current frame **+ slice** (the regions drawn on the image) have the light-blue background `#D6E6FB` and a **3 px bar `#1976D2` at the left edge**; rows of the current frame on another slice have a very light background `#EEF4FC`, no bar; other rows keep the alternating colours. The slice is the one the image draws (slice slider, also in composite mode). A selected row keeps the selection colour, with the bar when it is on the current frame + slice. AI-09 group rows keep their grey and get the bar (§8.4); AI-07 rows keep their blue / orange and get the bar (§7.5); **AI-03 / 04: not applied.** Display only; updates at once on a frame / slice change.
- **Row order [D-202]:** frame ascending, then **slice descending** (the same direction as the slice selector, highest slice on top), then creation order. AI-09 group rows: frame, slice descending, item (§8.4). The feedback files keep frame → slice ascending.
- Column **#**: number of the region on its own frame + slice (1, 2, 3 … in creation order, restarting at 1 on every frame + slice; hidden regions keep their number), equals the badge on the image. Several rows can share a number; Time and Slice tell them apart **[D-200]**.
- Column **Source**: `Auto` / `Manual`.
- Column **Label / Item / Type / Stage**: colour swatch (11 px rounded square) + name in the label's **text colour**, bold.
- **Time / Start / End / Frame**: monospace (Consolas), `HH:MM`.
- **Hide** (eye icon): toggles visibility on the image/timeline only; data kept and still uploaded; icon dims when hidden. A frame whose records are all hidden has no timeline mark (§3.1, D-55).
- **Remove** (bin icon): deletes the record (with Undo).
- **Single click** row → select the row, highlight its region (white/dark halo, §2.3, D-64 … D-68), jump to the record's frame (and slice if any). The jump moves the frame slider, the timeline cursor and the vertical slice slider (handle and `index/total` label) together. In composite mode (slice view off) only the frame changes. **[Clarified 2026-10-27, DECISIONS D-29/D-30/D-31]**
- **Double click** row → same as single click, then **edit mode** for that record (Group A/D: vertex handles shown, drag vertex / drag whole polygon / click or drag from an edge to add a vertex, §5.4). Esc or a click outside the region ends edit mode; that click does not start a new shape. Only the record in edit mode can be edited. **[D-30/D-32/D-33]**
- **Multi-select [Added 2026-11-05, D-146]:** **Ctrl+click** toggles a row, **Shift+click** selects a range (neither jumps to a frame), **Ctrl+A** in the table selects all rows; a plain click selects one row as above. Pressing an icon cell (Hide / Remove / expand) never changes the selection. The selection is shared with the image both ways (D-148): every selected region of the current frame + slice gets the halo and is drawn on top, the last clicked one topmost; edit mode only with one selected record. **Right-click** on a row (an unselected row first becomes the only selection) opens a menu: `Copy n regions` (region modules) and `Delete n regions` / `n events` / `n stages` (singular for 1). Delete of several records = one undo step, toast `3 regions removed` (or `events` / `stages`) with Undo, no confirmation; AI-09 group rows are removed only with their own bin (with confirmation).
- Icon columns are centred `QToolButton` (auto-raise), 40–60 px wide.

### 3.7 Upload
- **Upload Images Data** – uploads images.
- **Upload Annotation Data** – uploads all annotation records of the session.
- Before upload validate the module's constraints (§9): **Error** blocks upload; **Warning** asks for confirmation.
- **[Changed 2026-10-29, D-113]** Both buttons are **shown** at the bottom of the Feedback tab on every module (pinned, outside the scrolling part, below both sub-tabs) with the screenshot look: grey `#d9d9d9` bar, light-grey buttons with a 1 px `#555` border, bold 17 px text, 39 px high. **A click does nothing yet**: upload target, data format and the validation above are not built (D-09).
- **[Changed 2026-11-12, D-181]** **Upload Images Data** now asks AstecImageTransfer (named pipe, contract D-182, `2026-11-06-architecture-09-image-transfer-ipc.md`) to upload the images of the dish open in Well View. No §9 validation for images; the reply is not read; toast `Upload request sent to Image Transfer` or `Images not sent – Astec Image Transfer is not running`. ~~Upload Annotation Data still does nothing.~~ (Annotation: D-190 below.)
- **[Added 2026-11-02, D-116]** Saving to disk does **not** wait for Upload: the annotation data of AI-01, AI-02, AI-03, AI-04, AI-05 and AI-09 is **autosaved** to the feedback files of §14. ~~Upload Annotation Data stays without action (D-113).~~
- **[Changed 2026-11-17, D-190 – built, app check pending]** **Upload Annotation Data** asks AstecImageTransfer (second named pipe `AstecImageTransfer.FeedbackFile`, contract D-191, `2026-11-06-architecture-09-image-transfer-ipc.md` §3 / §4) to zip and upload the `feedback/` folder of the dish open in Well View (every well and module). Before sending, the pending autosave is written at once; nothing is sent when that fails (toast `Annotation data not sent – saving failed`) or when the dish has no feedback file (toast `No annotation data to upload`). **No §9 validation at the click** (each file was validated when it was written). Transfer not running → start prompt as for images (D-186). Toast `Annotation upload request sent to Image Transfer` or `Annotation data not sent – Astec Image Transfer is not running`; the reply is not read. AI-06 / AI-07 (no files yet) are not uploaded.

### 3.8 Evaluation panel (AI-01, AI-02) **[Added 2026-10-29, D-111; redesigned 2026-10-29, D-114 – built, app check pending]**
Shows the AI's **overall prediction** for the well and lets the annotator set their own value when the AI is wrong. Only on AI-01 and AI-02; other modules show nothing in its place. **Replaces** the earlier designs (4 cards PN | DC | Micro PN | RC with Correct / Incorrect, notices and a correction form – D-111 / D-112): none of them is built. Nothing else from the old Evaluation area (Blastocyst score, Analysis, Treatment …). Not related to the hidden legacy Evaluation panel `wdgAdoption` / `widget_lw_score` (D-11). ~~The **Feedback row (§3.3, Correct / Incorrect at the top) is unchanged**.~~ (§3.3 is now the Frame review row, D-138.)
Screenshots: `2026-10-26-ai-annotation-feedback/screens/Well View – AI-01 PN.png`, `2026-10-26-ai-annotation-feedback/screens/Well View – AI-02 microPN.png` (updated 2026-10-29).

**Position.** Directly below the Feedback table, above the Upload buttons (§2.2 item 6a), inside the scrolling part of the page.

**Container.** Rounded border (≈ 8 px radius), background `#f0f0f0`, title `Evaluation` centred at the top (≈ 21 px bold).

**One row, left → right:**

| # | Element | AI-01 | AI-02 |
|---|---|---|---|
| 1 | Card **AI value** (read-only), caption `AI Predicted` under the card | value = PN count, name `PN` | value = `True` / `False`, name `Micro PN` |
| 2 | Card **annotator value**, caption `Annotator` under the card | default `None` | default `None` |
| 3 | Label + dropdown, hint `Only if AI is wrong` under it | `Set PN`: `None`, `0`, `1`, `2`, `3`, `4+` | `Set Micro PN`: `None`, `True`, `False` |

- Card: white, 8 px radius, light shadow, ≈ 100 × 90 px; value centred, name bold at the bottom (≈ 15 px). A click on a card does nothing.
- Values: PN ≈ 26 px bold green `#2E9E4F` underlined; `True` green `#2E9E4F`, `False` red `#C62828`, ≈ 19 px bold; `None` ≈ 16 px grey `#888`. On the annotator card the PN value `4` reads `4+`.
- Dropdown: shows `Select value...` (grey) while the annotator value is None, otherwise the chosen value.

**Behaviour.**
- Choosing a value in the dropdown shows it on card 2; choosing `None` clears card 2 (back to `None`, dropdown back to `Select value...`).
- **Corrected:** when card 2 has a value that differs from the AI value, card 2 gets a 2 px **orange** border `#F28C28`. For PN, `4+` equals any AI count ≥ 4; a value set while the AI has no value counts as different. Choosing the AI's own value is allowed (no orange border).
- The AI value never changes. The annotator value is stored separately, per dish + well + module (D-48).
- Every change is **one undo step** on the (dish, well, module) stack (`Set PN` / `Set Micro PN`); choosing the current value again adds nothing. No toast. Undo / redo update the cards and the dropdown.
- **Upload Annotation Data** carries the annotator value: the module's embryo-level value (`number_of_pns` AI-01, `has_micro_pn` AI-02, `2026-10-26-ai-annotation-feedback/schemas/FEEDBACK_SCHEMA.md`) = annotator value if set, otherwise the AI value; `4+` → `4`. ~~Upload itself is not built yet (D-113), so only the value is prepared.~~ **[2026-11-17, D-190]** The value reaches the upload through the feedback file (§14), which Upload Annotation Data sends as part of the `feedback/` folder.
- **Storage [Added 2026-11-02, D-118 – planned, not built].** Both values are kept per embryo (dish + well + module): `number_of_pns` = { `ai_predicted`: int or null, `annotator`: int or null } (AI-01) and `has_micro_pn` = { `ai_predicted`: bool or null, `annotator`: bool or null } (AI-02); null = not set. Setting the annotator value never overwrites `ai_predicted`, so AI and annotator can be compared later. **Final value** = `annotator` if set, otherwise `ai_predicted` (may be null). The final value and both raw values are written to the AI-01 / AI-02 feedback file (§14.4) and read back on reload. ~~While the AI values are sample data (Q-6), `ai_predicted` is written as **null** (the sample is never saved).~~ **[Changed 2026-11-04, D-136]** `ai_predicted` = the AI value of the well (from `Sync AI Data` or read back from the feedback file), null when there is none.

~~Sample AI values until Auto (AI) loading exists (Q-6, the same for every well): AI-01 → `PN 2`, AI-02 → `Micro PN True`.~~ **[Changed 2026-11-04, D-136]** No sample values: the AI card shows the well's AI value (`results.number_of_pns` / `results.has_micro_pn` of `NN-ai01.json` / `NN-ai02.json` via `Sync AI Data`, or `*_ai_predicted` of the feedback file), `None` when there is none. Strings English in `tr()` (D-15).

---

## 4. Common data & behaviour rules

### 4.1 Source
| Situation | Source |
|---|---|
| Produced by AI | `Auto` |
| Created by the user | `Manual` |
| User edits an `Auto` record (shape, time, label, grade) | Becomes `Manual`; original AI value kept in `ai_original` for statistics |

### 4.2 Frame / Slice recorded
| Group | Frame | Slice |
|---|---|---|
| A – Regions (AI-01, 02, 05, 06) | yes | yes (shown only in table) |
| B – Intervals (AI-03, 04) | yes (Start, End) | no |
| C – Stage marks (AI-07) | yes | no |
| D – Graded regions (AI-09) | yes | yes (shown only in table) |

- Frame/slice are taken **automatically** from the current frame/slice sliders when a record is created; the user never types them.
- Slice is **not** shown in the annotation controls – only stored and shown in the table's *Slice* column.

### 4.3 Undo / redo
`QUndoStack` for create / edit / remove / grade change / label change. `Ctrl+Z` / `Ctrl+Y`. Remove or overwrite shows a short toast with **Undo** (a few seconds).  
**[Added 2026-11-11, D-171]** Every undo (toast **Undo** button or `Ctrl+Z`) replaces the toast with `Undone: <step>` + **Redo**; every redo (toast **Redo** or `Ctrl+Y`) with `Redone: <step>` + **Undo**. `<step>` = the undo step name (`Remove region`, `Remove 3 regions`, `Save DC1`, `Remove event`, `Grade TE 3`…). Nothing to undo / redo → no toast.

### 4.4 Selection sync
Selecting a region on the image ⇄ selects its table row; hovering a row highlights the region. **[Built 2026-11-10, D-164: look and rules in §2.3 *Row hover*.]**
**[Added 2026-11-05, D-148]** Click to select on the image: without a drawing tool (component + annotation item) a left click on a region selects it (the table scrolls to its row; dragging still pans); with a tool, a click inside a region draws as before and only a click on a **badge** selects. Ctrl+click adds / removes a region from the multi-selection (D-146); double-click on a region (same conditions) enters edit mode. **[Changed 2026-11-19, D-194]** A double-click on a region (badge, vertex or inside) selects it and enters edit mode **also with a tool**; the outline the first click of that double-click started is dropped. A Key Point / Ring outline already being drawn (≥ 2 vertices) still closes on double-click. Overlapping regions: primary selected → other selected → topmost (last drawn) (closes D-103).
**[Added 2026-11-04, D-144]** A left click on the image **outside the selected region** (its badge, vertices, edges and inside, D-45, D-153) clears the selection (highlight and table row). That click only deselects: with a drawing tool it does not start a shape (the next click does); without a tool it still pans. ~~In edit mode the rule of D-33 applies (a click outside ends edit mode).~~ **[Changed 2026-11-04, D-145]** In edit mode a click outside the edited region ends edit mode **and** clears the selection in the same click (no second click needed); it never starts a shape. Esc still only ends edit mode. **[Refined 2026-11-06, D-153]** "Outside the edited region" starts 6 px beyond its edges: a click within 6 px of an edge adds a vertex instead (§5.4).

---

## 5. Group A – Regions: AI-01, AI-02, AI-05, AI-06

### 5.1 Components and labels per module

| Module | Components (toggle, exclusive) | Annotation items (toggle, exclusive) |
|---|---|---|
| AI-01 PN | `Polygon`, `Key Point` | `PN` |
| AI-02 microPN | `Polygon`, `Keypoint` | `microPN` |
| AI-05 Cell | `Polygon`, `Key Point` (`Points` removed 2026-10-27, see DECISIONS.md D-12) | `Cell` |
| AI-06 ESS | `Polygon`, `Key Point`, `Ring` | Zona Pellucida, Whole embryo, Blastocoel, ICM, TE, Blastomere boundary, Fragment, Perivitelline Space, Hatching opening |

- **[Changed 2026-10-27, see DECISIONS.md D-20/D-21]** Components are an exclusive group with **at most one** selected; clicking the selected component again deselects it. Annotation items follow the same rule (single-label modules: the one chip toggles on/off). Nothing is selected when a module opens. **Drawing starts only when both a component and a label are selected**; otherwise the image does not start a shape and shows the hint `Select a component and a label`. With both selected, hold **Space** and drag to pan (§10, D-209).
  ~~Exactly one component and one label are always selected. Single-label modules show the label chip permanently pressed.~~
- Annotate block header: title `Annotate` ~~with Copy and Download icon buttons top-right~~ **[Changed 2026-11-05, D-149: the Copy / Download icons are removed]**. Rows: `Components` / `Annotation items` as label + button row. AI-06 label chips wrap over several lines (flex wrap, gap 6–8 px) and each has its own colour (§3.5); default selection ICM.

### 5.2 Meaning of tools
| Tool | How | Stored result |
|---|---|---|
| **Polygon** | Click vertices; finish with double-click, Enter, or click first vertex | Polygon |
| **Key Point** | Place key points; app builds the outline | Polygon |
| **Points** (AI-05) | Place boundary points; app joins them | Polygon |
| **Ring** (AI-06, AI-09) | Click the outer contour's vertices, close it; the tool switches to the inner contour; click its vertices, close it. Full flow: §5.7 | Area between them (outer − inner, `OddEvenFill`) |

Key Point / Points are **only drawing methods**; data is always a polygon. The tool used is never stored or displayed.

### 5.3 Constraints
| Code | Rule | Level |
|---|---|---|
| A-1 | A region has **exactly 1 label, 1 frame, 1 slice**. | Required |
| A-2 | One frame + slice may hold **many regions**, including several with the same label. | – |
| A-3 | Polygon ≥ 3 vertices, no self-intersection. | Error (cannot close shape) |
| A-4 | Ring: inner polygon fully inside outer (every inner vertex strictly inside, no inner edge crosses an outer edge; checked on closing the inner contour and on every Ring edit, §5.7). | Error (inner vertices kept, fix with Backspace or redraw) |
| A-5 | Region must lie inside the image area. | Error |
| A-6 | AI-06: regions of different labels may overlap (e.g. ICM inside Whole embryo). | – |

### 5.4 Behaviour
**Create**
1. Pick component (and label in AI-06).
2. Draw on the image. On finish: region shows in label colour with badge; **one table row** is added (`Source = Manual`, `Time` = current frame, `Slice` = current slice); the timeline gets/keeps a mark at the current frame.
3. Component and label stay selected so several regions can be drawn in a row.
4. `Esc` while drawing cancels the unfinished shape. `Backspace` while drawing a Key Point shape removes the last vertex (D-91).
5. **[Added 2026-12-08, D-212]** A frame or slice change (wheel, sliders, ← / → / ↑ / ↓, timeline, table row) does **not** cancel an unfinished Key Point / Ring: it is kept for its frame + slice + well and comes back when that image is shown again, so drawing goes on. Only one shape is kept; starting a new shape on another image discards it (hint `Previous unfinished shape discarded`). While it is kept, a chip at the top of the image shows `Unfinished shape on frame F, slice S – Esc to discard`; Esc discards it. A well / dish, tool / label / module / tab change, edit mode and Paste still cancel it.
- Ring: after the outer polygon, its outline turns dashed and the hint `Draw inner polygon` appears; `Esc` at this step cancels the whole ring. Full flow, validation and editing: §5.7 (D-78 … D-80).

**Edit**
| Action | How |
|---|---|
| Select | Click region or table row |
| Move vertex | Edit mode only (D-32). Drag a vertex of the edited region (one undo step per drag) |
| Move whole polygon **[Added 2026-10-27, DECISIONS D-28]** | Edit mode only. Drag inside the edited region; outer and inner (Ring) move together; one undo step per drag |
| Move whole polygon by its number badge **[Added 2026-10-27, D-36, D-45, D-46, D-47]** | Edit mode only: the badge of the edited region is a drag handle – thicker ring in the label colour + small move icon, open-hand cursor on hover, closed hand while dragging. Dragging it translates all vertices by the same delta (shape, size, vertex order unchanged); the badge follows the polygon. Hit area 13 px (screen) around the badge, counted as part of the edited region (a press there never ends edit mode). Edit mode wins over a selected drawing tool. Selection and edit mode are kept. Other regions' badges are not interactive |
| Edit drags – common rules **[2026-10-27, D-43, D-44, D-45; changed 2026-11-06, D-153]** | Hit priority: **badge → vertex (8 px) → edge (6 px, either side of the line – adds a vertex, see *Add vertex*) → inside the region**. A drag starts only after the pointer moves `QApplication::startDragDistance()` (system drag threshold); a click below the threshold does nothing (on an edge it adds a vertex, D-151). While dragging, an out-of-image or self-intersecting shape is shown with a **red dashed outline plus the hint** (live warning, no live clamping). On release such a shape is rejected: the region returns to its previous shape and the hint is shown (D-34). A valid drag is one undo step and switches `Auto` → `Manual` |
| Copy polygon **[Added 2026-10-27, D-35, D-41, D-42]** | `Ctrl+C` with a region selected copies its shape, label and attributes (not its ID) into the in-app clipboard of the **current module** (one polygon per module). The source is never changed. Nothing selected → nothing happens (silent) |
| Paste polygon **[Added 2026-10-27, D-35, D-37 … D-42]** | `Ctrl+V` creates a **new** region on the **current** frame and slice at the same image coordinates: new ID, `Manual`, visible, no `ai_original` (even if the source was `Auto`). The new region is **selected and in edit mode**. Same frame + slice as the source → offset by **+10 image px in x and y**. Composite mode → current frame, the **source region's slice index**. Rejected with the out-of-image hint if the image size differs from the source or any vertex falls outside the image (no rescale, no clamp). The clipboard survives frame/slice navigation (paste many times), works only in the module it came from, and is cleared on well or dish change. Empty clipboard → nothing happens (silent). Undoable |
| Copy / paste several regions **[Added 2026-11-05, D-146; replaces "later" of D-102]** | `Ctrl+C` (or table menu `Copy n regions`) copies every selected region, in table order. `Ctrl+V` pastes them all on the current frame + slice as **one undo step** (`Paste n regions`), each with the single-region rules (D-37 offset, D-38 composite slice, D-40 Manual / no `ai_original`); regions that would leave the image are skipped with the hint `2 of 3 regions pasted – 1 outside the image`. The pasted regions are all selected, not in edit mode. One copied region behaves as before (selected + edit mode, D-39) |
| Add vertex **[Added 2026-11-06, D-151 … D-154, D-156; closes D-86 b for *add*]** | Edit mode only (D-32), every region module (AI-01 / 02 / 05 / 06 / 09), on the outer **and** the inner contour of a Ring. A press within **6 px** of an edge (either side of the line; not within 8 px of a vertex and not on the badge, D-153) **adds a vertex at the nearest point of that edge**, directly after the edge's first vertex (on the closing edge: at the end of the outline). **Click** (release below the drag threshold, D-44): the vertex is added where you pressed; the shape does not change, so A-3 / A-4 / A-5 still hold. **Press + drag** (past the threshold): the new vertex follows the pointer in the same gesture, with the usual live warning (D-43), and stays where it is released. A release that breaks A-3 / A-4 / A-5 is rejected (D-34): the region returns to its previous shape **without** the new vertex and the hint is shown. `Esc` during the drag cancels (nothing is added). **One undo step**, text `Add vertex`; `Auto` → `Manual` (`ai_original` keeps the shape before the first edit). No vertex is added within 0.001 image px of an existing one. Edges shorter than about 16 px on screen cannot be grabbed in the middle (the vertex zones cover them): zoom in. **Hover cue (D-154):** with no button pressed, a pointer within 6 px of an edge shows a small white circle with a label-colour border and a `+` on the nearest point of the edge, and the cross cursor; nothing near a vertex or on the badge, while drawing or dragging, after the pointer leaves the image, or outside edit mode. The screenshots show no edit-mode visuals (D-46), so the cue is not in them |
| Delete vertex **[Added 2026-11-09, D-158 … D-161; closes D-155 and D-86 b]** | Right-click vertex → Delete vertex (disallowed at 3 vertices). Edit mode only (D-32), every region module (AI-01 / 02 / 05 / 06 / 09), on the outer **and** the inner contour of a Ring. A right-click within **8 px** of a vertex of the edited region (the badge is tested first, D-45) opens a menu with **`Delete vertex`**; the region stays selected and in edit mode. The item is **disabled** when that contour has 3 vertices (per contour: a Ring inner contour with 3 vertices cannot lose one even if the outer has more, D-159). A deletion that breaks A-3 (self-intersection) or A-4 (Ring inner inside outer) is **rejected with the hint** (D-34), nothing changes. **One undo step**, text `Delete vertex`; `Auto` → `Manual` (`ai_original` keeps the shape before the first edit). AI-06 / AI-09: one combined menu – `Delete vertex`, a separator, then `Change label ▸` / `Move to …` (D-160). Right-click anywhere else is unchanged. No keyboard shortcut: `Delete` still removes the whole region (D-85, D-161) |
| Change label (AI-06) | Right-click region → *Change label* → pick label. **[Clarified 2026-10-28, D-106]** Right-click on a visible region of the current frame + slice (badge, vertex or band; selected region first) selects it and opens the submenu `Change label ▸` with the **8 other labels**. One undo step, `Auto` → `Manual` (`ai_original` keeps the old label), selection and number unchanged, no toast. Empty spot → right-drag zoom; while drawing / dragging → nothing. Same code as the AI-09 *Move to* menu (§8.3). |
| Result | `Auto` → `Manual` (original AI shape kept in `ai_original`); table row and image update immediately |

**Hide / show**: eye icon on the row. **Remove**: select + `Delete`, or bin icon, with Undo toast.

**Delete key [Added 2026-10-27, D-85] – shared by every region module (AI-01, AI-02, AI-05, AI-06, AI-09)**
- `Delete` removes the **selected region** (`SelectedRegion`: row click, double-click / edit mode, paste, image click once built) of the current module – exactly like the bin on its row: **one undo step** (`AiRemoveRegionCommand`), toast `Region removed` with Undo.
- Works whether or not the region is on the displayed frame + slice, and also when it is hidden (the row is still selected). Nothing selected → nothing happens, silently (as D-42).
- A region in edit mode is removed too; edit mode and the selection end.
- Ignored while a shape is being drawn (unfinished Key Point / Polygon circle / Ring), while an edit drag is pressed or in progress, and while a timeline drag is in progress.
- Only on the Feedback tab, only in modules whose drawing is enabled; it never fires while typing in a text field (text fields claim `Delete` through `ShortcutOverride`, the same mechanism as Ctrl+C / Ctrl+V, D-35).
- AI-09: if the removed region was the last one of its group, the group and its grade are removed in the **same** undo step; Undo brings back the region and the grade (D-81).

### 5.5 Feedback table
Columns: `# | Source | Label | Time | Slice | Hide | Remove`  
Grid: `34px 76px 1fr 64px 76px 46px 60px` (Label stretches).

| Column | Content |
|---|---|
| # | Number on its frame + slice (matches badge, D-200) |
| Source | Auto / Manual |
| Label | Colour swatch + label name (text colour). AI-01/02/05: just `PN` / `microPN` / `Cell` |
| Time | Frame `HH:MM` |
| Slice | `index/total` (e.g. `51/101`) |
| Hide / Remove | Eye / bin |

Summary string (right of title): `<n> regions · Auto ×a · Manual ×m` (AI-05 uses `cells`: `3 cells · Auto ×2 · Manual ×1`).  
Footer: `Click a row to highlight its region · double-click to edit`.  
Row click / double-click follow §3.6. In edit mode a press on the region, a vertex, an edge (adds a vertex, D-151) or its badge edits it even if a drawing tool is selected, and a right-click on a vertex offers `Delete vertex` (D-158); a drag that breaks A-3 or A-5 shows a live warning and is rejected on release, the region returns to its previous shape and a short hint is shown (no clamping) **[D-33/D-34/D-43/D-45/D-151/D-153]**.  
Sample (AI-01): `1 Auto PN 46:11 51/101` · `2 Auto PN 46:11 51/101` · `3 Manual PN 46:11 46/101`; summary `3 regions · Auto ×2 · Manual ×1`.  
Sample (AI-06): 5 rows – Zona Pellucida, Whole embryo, Blastocoel, ICM (Auto) and Fragment (Manual); label cell = swatch + coloured bold text.

### 5.6 Data model
```text
Region {
  id, module (AI01|AI02|AI05|AI06), label,
  frame_time, frame_index, slice, slice_offset(µm),
  outer: Polygon, inner: Polygon|null (Ring only),
  source (Auto|Manual), hidden, ai_original: Region|null
}
```

### 5.7 Ring – drawing and editing **[Added 2026-10-27, DECISIONS D-78 … D-80; shared by AI-06 and AI-09]**
A Ring is **one region with two closed contours**: `outer` and `inner`. The filled area is the band between them; the hole is not part of the region (`OddEvenFill`).

**Drawing (D-78)** – same clicks as Key Point, done twice:

| Step | What the user does | What the app shows / does |
|---|---|---|
| Start | Select `Ring` + a label / item (D-21). Left-click on the image. | First outer vertex. Frame + slice are taken now (as Key Point). Persistent hint chip (top-centre, D-26) `Draw outer polygon`. |
| Outer contour | Click more vertices. | Dashed polyline in the label colour + vertex dots. From 3 vertices on, the first vertex is drawn as a larger hollow circle (the close target). |
| Close outer | Click within 8 px of the first vertex, **or** double-click, **or** `Enter`. Needs ≥ 3 vertices. | Outer checked for A-3 (no self-intersection) and A-5 (inside the image). Invalid → existing hint, the vertices stay, still on the outer contour. Valid → **switches to the inner contour automatically**. |
| Inner contour | Click vertices inside the outer contour. | Outer shown **closed and dashed, without fill** **[Changed 2026-12-08, D-210: the light fill (≈ 15 % alpha) hid the embryo where the inner vertices go]**; persistent hint `Draw inner polygon` (spec string); inner drawn as a solid polyline + vertex dots, first vertex as the close target from 3 vertices on. |
| Close inner | Same three ways (≥ 3 vertices). | Inner checked for A-3 and **A-4** (every inner vertex strictly inside the outer contour and no inner edge crosses an outer edge; A-5 follows). Invalid → hint (`Polygon edges must not cross` or `The inner polygon must lie inside the outer one`), inner vertices stay. Valid → the Ring is created. |
| Result | – | One region (`outer` + `inner`), `Manual`, one undo step (`AiAddRegionCommand`), table row / child row added, timeline mark. Tool and label stay selected. |

- **Backspace** removes the last vertex of the contour being drawn. On the inner contour with no inner vertex yet, Backspace **reopens the outer contour** (all its vertices kept; the next Backspace removes its last vertex). Removing the only outer vertex cancels the ring.
- **Esc** cancels the **whole ring**, in either phase (§5.4). Esc priority stays: timeline drag → cancel only that (D-60); else an unfinished shape → cancel it; else edit mode → end it (D-30).
- The unfinished ring is also cancelled on a ~~frame / slice change,~~ tool / label change, module / tab / well / dish change (same as Key Point). **[Changed 2026-12-08, D-212]** A frame / slice change keeps it, with its phase, until that image is shown again (§5.4 item 5).
- Minimum: **3 vertices per contour**. A click near a vertex other than the first adds a vertex (no snapping). Right-click while drawing does nothing.
- While a region is in edit mode, presses go to the edited region (D-33); a new ring starts only after edit mode ends.

**Selection, hit testing, highlight (D-79)**
- "Inside" a Ring = **inside the band**: inside the outer contour and not inside the inner one. A press in the hole is outside the Ring (in edit mode it ends edit mode, D-33 – unless it is within 6 px of an edge of the inner contour: that adds a vertex, D-153; a region drawn in the hole can be hit).
- Hit priority: badge → vertex (8 px) → edge (6 px, adds a vertex, D-153) → inside (D-45). In edit mode vertex handles are shown on **both contours** (D-90); a press within 8 px picks the nearest vertex of either contour, and a press within 6 px of an edge picks the nearest edge of either contour (the outer one on a tie).
- Highlight halo outside the outer contour **and** inside the hole (D-66, already supported). Red dashed live warning on both contours (D-43).
- Badge at the top-right of the outer contour's bounding box (AI-09: `TE-4 ring`, D-07/D-82; Group A: number).

**Editing (D-80)**
- Whole-shape move (drag inside the band, D-28, or drag the badge, D-36): both contours move by the same delta. Rejected on release (D-34), with the live warning while dragging (D-43), if **any** vertex of either contour leaves the image.
- Outer vertex drag: also checked against A-4 (the inner contour must stay strictly inside) and A-3.
- Inner vertex drag **[D-90]**: same rules as an outer vertex drag; rejected on release with the existing hint if the inner contour would self-intersect (A-3), leave the image (A-5) or leave the outer contour (A-4).
- Add vertex **[Added 2026-11-06, D-151, D-152]**: a click or press + drag on an edge of the **outer** or the **inner** contour adds a vertex to that contour (§5.4). A click does not change the shape, so A-3 / A-4 / A-5 hold; a dragged new vertex follows the vertex-drag rules above and, if the release breaks A-3, A-4 or A-5, is rejected together with the added vertex.
- Delete vertex **[Added 2026-11-09, D-158, D-159]**: right-click a vertex of the **outer** or the **inner** contour → `Delete vertex` (§5.4); disabled when that contour has 3 vertices; a deletion that breaks A-3 or A-4 (e.g. an outer corner that cuts through the inner contour) is rejected with the hint.
- Every valid edit is one undo step and switches `Auto` → `Manual` (`ai_original` keeps both contours).

**Copy / paste (D-83)**: `Ctrl+C` copies both contours together; `Ctrl+V` pastes both with the same offset rules (D-37/D-38); rejected if the image size differs or any vertex of either contour falls outside the image (D-35).

---

## 6. Group B – Intervals: AI-03 DC, AI-04 RC

Identical mechanics; only label names differ.

### 6.1 Components
| Block | Content |
|---|---|
| Components | **Start**, **End**, **None** toggles. Under each of Start/End a monospace caption: the recorded time (`44:31`, `46:11`) or `--:--`. |
| Annotation items | AI-03: **DC1**, **DC2**, **Normal**. AI-04: **RC1**, **RC2**, **Normal**. Exclusive toggles (colours §3.5). |
| Actions | Summary line (e.g. `DC1 · 44:31 → 46:11 (01:40)` = label · Start → End (duration)), button **Clear**, primary button **Save event**. |

**[Added 2026-10-28, session 14 – implementer choices, TODO: confirm]** A grey `--:--` caption is also shown under None (screenshot). Save event and Clear are disabled while the editor is empty. Under the action row one message line: error in red (Save disabled), warning in orange (Save allowed, P-11). Messages: P-13.

### 6.2 Constraints
| Code | Rule | Level |
|---|---|---|
| B-1 | An event = **1 label + 1 Start + 1 End**. | Required |
| B-2 | `End ≥ Start`. | Error (Save disabled) |
| B-3 | ~~For DC1/DC2 (RC1/RC2) both Start and End are required to Save.~~ **[Changed 2026-12-01, D-203]** Every label needs Start + End **or** None (`Set Start and End, or None`). | Error |
| ~~B-4~~ | ~~Events with the **same label** must not overlap in time.~~ **[Changed 2026-12-01, D-203]** Not reachable: B-8. | ~~Error~~ |
| ~~B-5~~ | ~~Events with different labels may overlap.~~ **[Changed 2026-11-11, D-170]** Not reachable: B-8. | ~~Warning~~ |
| B-8 | **[Added 2026-11-11, D-170]** ~~All events of a well have **one label**~~ **[Changed 2026-12-01, D-203]** A well has **one event**: DC1 **or** DC2 **or** Normal (AI-04: RC1 / RC2 / Normal), hidden events included; the edited event is not compared with itself (so the only event can still be changed). Inline red `Only one event per well: this well already has <label>`; Save event (and Enter) stays enabled and is refused with the toast `Event not saved – <message>`. | Error (toast) |
| B-6 | No slice recorded. | – |
| B-7 | An event appears in the Feedback table **only after Save event**; while editing it is *pending*. | – |

### 6.3 Behaviour
**Create**
1. Move the frame slider to the start → press **Start** → button turns pressed, current frame time shows under it.
2. Move to the end → press **End** → same.
3. Pick label **DC1 / DC2 / Normal**.
4. Check the summary line → **Save event**: row added (`Source = Manual`, sorted by Start); timeline and frame slider show a bar in label colour from Start to End; editor resets (Start/End/None unpressed, `--:--`).
- Steps 1–3 can be in any order. While pending, show a **striped bar** on the timeline / frame slider. **[Changed 2026-10-28, D-92]** No chip on the image (~~floating chip `(pending · not saved)`~~).

**None**: clears the pending Start and End and marks "no interval"; used with label `Normal` for an embryo without DC/RC (see §13-2).  
**[Changed 2026-10-27, D-71]** None is a toggle: pressing it clears and unpresses Start/End and stays pressed; Start or End unpresses it; pressing it again unpresses it. Normal saves with Start + End **or** None; DC1/DC2 (RC1/RC2) + None is an error. At most one no-interval event per well; ~~a warning when a no-interval event and DC/RC events both exist~~ (**[Changed 2026-11-11, D-170]** an error, B-8). A saved no-interval event shows `--:--` / `—`, has no bar, is not checked for B-4 and its row click does not jump.  
**[Changed 2026-12-01, D-203]** Every label saves with Start + End **or** None (DC1 / DC2 / RC1 / RC2 + None allowed); a well has one event only (B-8), so the "at most one no-interval event" rule is part of B-8.  
**[Changed 2026-10-27, D-70]** Start/End re-press, None, label choice and Clear change only the pending state: not undoable, no toast. Save event, edit-Save and Remove are undoable.  
**Re-pressing Start/End**: follow the rule in §7.4 **[Proposed]**.  
**Clear**: discards the pending event (saved events untouched).

**Edit saved event**: double-click row → loads Start, End, label into the editor → change → **Save event** updates the same row (no new row; `Auto` → `Manual`); **Clear** abandons the edit.  
**Remove**: bin icon. **Hide**: eye icon hides the bar on timeline and frame slider.  
**[Clarified 2026-10-28, session 14 – implementer choices, TODO: confirm]** The pending event is kept per dish + well + module (P-12). Saving a new event shows no toast; edit-Save shows `Event updated`; an edit-Save with unchanged values records nothing and ends the edit. Remove has no confirmation and shows `Event removed` with Undo. Hide is not undoable (as D-23). A double-click replaces the current pending event without asking.

### 6.4 Feedback table
Columns: `# | Source | Type | Start | End | Duration | Hide | Remove` (Duration includes frame count, e.g. `01:40 · 3f`).  
`Type` = swatch + label text in label colour.  
Summary: `2 events · DC1 ×1 · DC2 ×1` (RC: `RC1 ×… · RC2 ×…`). **[Clarified 2026-10-28, D-97]** `· Normal ×c` is appended only when c > 0; singular `1 event`.  
**[Clarified 2026-10-28, D-98, P-09]** Duration `02:25` in Consolas followed by a smaller grey ` · 3f`; `Nf` counts the frames from Start to End, both included; a no-interval event shows `—`.  
Footer: `Click a row to jump to Start · double-click to edit`. Click row → jump to Start frame.

### 6.5 Data model
```text
IntervalEvent {
  id, module (AI03|AI04), label (DC1|DC2|RC1|RC2|Normal),
  start_time|null, end_time|null, source, hidden, ai_original|null
}
```
**[Added 2026-10-27, D-71]** plus `no_interval` (Normal + None); `ai_original` also keeps `no_interval`.

---

## 7. Group C – Stage marks: AI-07 Developmental Stage Classifier

### 7.1 Components
- **Annotation items**: 17 stage buttons in a **6-column grid**, biological order:

| Group | Stages |
|---|---|
| Pronuclei (red) | tPNa, tPNf |
| Cleavage (blue) | t2, t3, t4, t5, t6, t7, t8, t9, t9+ |
| Compaction (purple) | tSC, tM |
| Blastocyst (teal) | tSB, tB, tEB, tHN |

Layout: row 1 `tPNa tPNf`, then `t2 … t9 t9+` (wraps in 6 columns), then `tSC tM`, then `tSB tB tEB tHN`.
- Each button is a toggle in its group colour with a **monospace time caption beneath**: the recorded time (in the group text colour) or `--:--`. A `●` marks a stage whose recorded frame equals the current frame.
- Hint line: `Click a stage to record <current frame>` (e.g. `46:11`).
- Order-check line: `Order OK` (green check) or an orange warning.
- **No Components row** (nothing to draw).
- **[Clarified 2026-10-28, D-04, D-05, D-107, D-110]** Continuous 6-column grid (`tPNa … t5` / `t6 … tSC` / `tM … tHN`). The hint sits right-aligned on the `Annotation items` header row (screenshot), the time in bold Consolas. A button is shown pressed exactly when its stage is recorded (not a D-20 select-one toggle); stage buttons never start drawing on the image. Order line under the grid: `✓ Order OK` (green) / `⚠ Out of order: t4 (38:05) is before t3 (40:00)` for the first pair in stage order + ` (+n more)` (orange); empty while nothing is recorded. The screenshot shows no order line – kept from the spec (D-05).

### 7.2 Constraints
| Code | Rule | Level |
|---|---|---|
| C-1 | **Each stage is bound to at most 1 frame (time)** per embryo/well. | Required |
| C-2 | Different stages may share the same frame. | – |
| C-3 | Time order must follow tPNa ≤ tPNf ≤ t2 ≤ … ≤ t9+ ≤ tSC ≤ tM ≤ tSB ≤ tB ≤ tEB ≤ tHN (recorded stages only). | Warning (does not block) |
| C-4 | Not all 17 must be recorded; an unrecorded stage is left blank. | – |
| C-5 | No slice recorded. | – |
| C-6 | Time must equal a real frame (no free typing). | Required |

### 7.3 Behaviour
**Record**: move frame slider → press stage (e.g. **t5**). Saved **immediately** (no Save button): button pressed with time + ●; table row added (`Manual`) and sorted by time; `Δ prev` recomputed; timeline & frame slider get a tick in group colour; order check re-runs.

**Change time** (e.g. tPNa 08:30 → 09:10):
- *Way 1*: go to 09:10 → press **tPNa** → overwritten.
- *Way 2*: click the tPNa row (jumps to 08:30) → step with ← / → → press **tPNa**.
- *Way 3* **[Decided 2026-10-28, D-108]**: double-click the Time cell → editor with ◀ ▶ frame stepping → Enter saves, Esc cancels. Built as `◀ HH:MM ▶` over the Time + Δ prev cells; ◀ ▶ (and ← / → while the editor has focus) step through the real frames of the well only and do not move the viewer; Enter with an unchanged frame closes without an undo step; focus loss, a record change, table scroll, well / dish / module change cancel it.
- After change: `Manual`, `ai_original` stored, toast `tPNa: 08:30 → 09:10 · Undo`.

**Remove**: bin icon on the row, or press the stage again while on its recorded frame (§7.4). Button returns to unpressed, caption `--:--`.

### 7.4 Re-press rule (AI-03, AI-04, AI-07) **[Proposed – agreed in principle]**
| Situation when pressing | Result |
|---|---|
| Stage/point not recorded | Record current frame |
| Recorded, current frame **differs** | **Overwrite** with current frame |
| Recorded, current frame **equals** recorded frame (● shown) | **Remove** the mark (toggle off) |

Every overwrite/remove shows an Undo toast and is undoable. **[Changed 2026-10-27, D-70]** Not for AI-03 / AI-04: Start/End re-press only changes the pending (unsaved) event – no undo, no toast.

### 7.5 Feedback table
Columns: `# | Source | Stage | Time | Δ prev | Remove` (**no Hide**, **no Slice**).
| Column | Content |
|---|---|
| # | Number (by time) |
| Source | Auto / Manual |
| Stage | Group-coloured bar + stage name |
| Time | `HH:MM` |
| Δ prev | Gap to the previous recorded stage (`+01:45`); first row `—` |
| Remove | Bin |

Summary: `<n>/17 stages recorded` (e.g. `6/17 stages recorded`). Row of the current frame has a light-blue background; rows violating order (C-3) are orange. **[Added 2026-11-10, D-165]** Rows of the current frame also get the 3 px left bar of §3.6 (on blue or orange).  
Sample: tPNa 08:30, tPNf 22:50, t2 25:40, t3 36:20, t4 38:05, t5 46:11 (Manual). Click row → jump to that frame.
**[Clarified 2026-10-28, D-107, D-109, D-110]** Stage cell = 4 × 14 px base-colour bar + bold name in the text colour (screenshot; not the §3.6 swatch). Rows by time, same time → stage order. **Δ prev** = gap to the previous **row** (time order), never negative, `+00:00` for a shared frame. Current-frame row `#D6E6FB` (measured), order-violation rows `#FFE0B2` – **both** stages of each out-of-order pair; orange wins over blue; the selection colour wins over both. Row click jumps to the frame only (no slice, C-5); double-click on the Time cell opens the Way 3 editor (§7.3); bin = one undo step + toast `tPNa removed` (string not in the spec, TODO: confirm). Footer: empty (P-04).

### 7.6 Data model
```text
StageMark { stage (unique key), frame_time, frame_index, source, ai_original|null }
StageRecord = Map<stage, StageMark>   // ≤ 17 entries
```

---

## 8. Group D – Graded regions: AI-09 ICM / TE Grader

**[Changed 2026-10-27, DECISIONS D-74 … D-89]** The design screenshot (`2026-10-26-ai-annotation-feedback/screens/Well View – AI-09 ICM TE Grader.png`) is newer than this section; the user approved aligning the spec with it: a third item **Blastocoel** with numeric grades **1–6**, and three drawing methods. The module title stays as in the screenshot: `AI-09 ICM / TE Grader (Grade A/B/C)` (P-05 decided).

### 8.1 Components
| Block | Content |
|---|---|
| Components | **Polygon**, **Key Point**, **Ring** in this order (exclusive, at most one selected, D-20; blue `#1E7BF0`) **[D-75]**. Polygon = drag a circle → N-gon (D-12), Key Point = click vertices (D-12), Ring = two contours (§5.7). Key Point is only a drawing method: its result is a `Polygon` region. Row label `Components` on the left (P-06). |
| Item | **ICM**, **TE**, **Blastocoel** (exclusive, at most one selected, D-20) in the item's text colour (P-16). Row label `Item` on the left. |
| Grade | Header line: `Grade` on the left, caption on the right: `one grade per item for this frame + slice · applies to all its shapes · Blastocoel: 1–6`. Then three **always-visible** rows: `ICM [A][B][C]`, `TE [A][B][C]`, `Blastocoel [1][2][3][4][5][6]`. Row grid `70px | auto | 1fr`: swatch (base colour) + item name (bold, text colour), grade toggles (ICM/TE 52×36 px; Blastocoel six narrower buttons as in the screenshot; 17 px bold; text colour; pressed = washed item colour, D-03), and right-aligned shape counts (`3 polygons · 1 ring`, `1 polygon`, `0 shapes` – D-76; the screenshot's `no shapes` is not used). The row of the selected item has bg `#f3f6fa`, border `#c9d6e6`; the others `#fafafa`; no item selected → no row highlighted. |
| Data | Items and their grade sets are **data in the module definition** (`ICM: A,B,C`, `TE: A,B,C`, `Blastocoel: 1,2,3,4,5,6`), not hard-coded in the UI (D-74). |

### 8.2 Constraints
| Code | Rule | Level |
|---|---|---|
| D-1 | A region (polygon or ring) has **1 item, 1 frame, 1 slice**. | Required |
| D-2 | Within one **item + frame + slice** there can be **many regions** (e.g. TE = 3 polygons + 1 ring). | – |
| D-3 | All regions with the same item + frame + slice form **one group** with **one shared grade** (ICM/TE: A/B/C; Blastocoel: 1–6). | Required |
| D-4 | Grade belongs to the group, not to individual regions. | Required |
| D-5 | A group with regions but no grade. | Warning on Upload (not active while Upload is hidden, D-08 / D-86) |
| D-6 | Geometry rules as A-3, A-4, A-5 (Ring: §5.7). | Error |
| D-7 | ICM, TE and Blastocoel are independent: the same frame + slice may have different grades. | – |

### 8.3 Behaviour
**Add a polygon to TE** (at frame 46:11, slice 51)
1. Select **TE** and **Polygon**.
2. Draw; finish with double-click / Enter.
3. App looks up group `(TE, 46:11, 51)`: exists → add region as new child row `TE-n`; else create the group with empty grade (`—`).
4. The new region **inherits the group's grade**; no need to re-pick.
5. Tool and item stay selected for the next shape.

Polygon and Key Point draw the same way as in Group A (§5.2, D-12); the drawing rule D-21 applies (component + item needed, otherwise pan + hint).

**Add a ring**: choose **Ring** and draw as in §5.7 (outer contour, close, inner contour, close) → the band between is filled; child row `TE-n Ring` is added (badge `TE-n ring`).

**Set / change grade [Clarified 2026-10-27, D-81]**: press a grade in the ICM, TE or Blastocoel row → applies immediately to that item's group at the current frame + slice, including regions already drawn and future ones; one undo step. Pressing the pressed grade again clears it (`—`), as every toggle (D-20). Grade can be chosen **before or after** drawing, for any item:
- Before drawing: the grade is stored for (item, frame, slice) and its button shows pressed, but it does **not** appear in the table, the timeline or the upload until the group has ≥ 1 shape. The first shape drawn there takes it.
- After drawing: changing the grade updates the group (all its shapes).
- When the **last shape** of a group is removed (bin, `Delete`, Move to, undo of an add), the stored grade is **cleared** in the same undo step; Undo restores both.
- Changing the grade of an `Auto` group → `Manual`, original AI grade stored (`ai_grade`).

**Frame/slice change**: grade rows and counts update to the group at the new position (no regions and no stored grade ⇒ no grade pressed, `0 shapes`). Only regions of the current frame + slice are drawn on the image. In composite mode the slice is the one the slice slider shows (the same slice used when a shape is drawn) (P-19).

**Edit regions**: as §5.4 and §5.7 (D-83: edit mode, vertex / inside / badge drags, add vertex on an edge D-151 … D-154 – the name badge is tested first, D-153 –, D-43 … D-47, copy/paste D-35 … D-42 apply unchanged), plus **right-click → Move to …** (D-89 below). Right-click on a vertex of the region in edit mode: `Delete vertex`, a separator, then the `Move to …` entries (D-158, D-160).

**Move to another item [D-89]**: right-click on a visible region of the current frame + slice (hit test as §5.7: badge, vertex or inside the band) selects it and opens a menu with one entry per **other** item: `Move to ICM`, `Move to TE`, `Move to Blastocoel`. The region moves into that item's group at the same frame + slice and takes its grade (`—` if none; a grade chosen before drawing counts). If the old group becomes empty, its grade is cleared. One undo step; `Auto` → `Manual` (original item kept in `ai_original`). The region is renumbered in its new group (D-82) and stays selected. Right-click while a shape is being drawn or dragged does nothing; on an empty spot no menu opens and the existing right-drag zoom of the viewer starts (P-25, TODO: confirm); on the Feedback tab the old feedback context menu is never shown (as D-27).

**Paste [D-83]**: a pasted region (polygon or Ring – both contours) joins the group of **its item** at the target frame + slice (D-37/D-38) and takes that group's grade; it becomes selected and in edit mode (D-39).

**Remove**
| Target | Action | Note |
|---|---|---|
| One region | `Delete` (§5.4, D-85) or bin on child row | If group becomes empty, group (and its grade) is removed – same undo step |
| Whole group | Bin on group row | Confirm: `Remove 4 shapes of TE?` (one shape: `Remove 1 shape of TE?`, P-18). One undo step, toast `Group removed` (P-18) |

**Hide (D-84)**: eye on a child row = one region; eye on a group row = all its regions. The group eye shows *hidden* only when **all** its regions are hidden. Clicking it hides all regions if any is visible, otherwise shows all. Not undoable (D-23). A group whose regions are all hidden has no timeline mark (D-55).

**Child numbering (D-82)**: `ICM-n`, `TE-n`, `Blastocoel-n` = position inside the group (creation order), renumbered after a removal or move (as D-25). Table: `TE-4 Ring` / `TE-1 Polygon`; badge: `TE-4 ring` / `TE-1`.

**Image overlay [Changed 2026-10-28, D-92]**: no chip at the top-left (the screenshot's `ICM A   TE B   Frame 46:11` chip is not implemented; ~~D-88, P-23~~). Badges use the child-row names (`ICM-1`, `TE-1`, `TE-4 ring`). Slice is **not** shown in the editor UI.

### 8.4 Feedback table (grouped / expandable)
Header: `Item · shapes | Grade | Frame | Slice | Hide | Remove` – grid `24px 1fr 52px 62px 66px 40px 54px`. **No checkbox column** (D-77): the 24 px column holds the group row's chevron.

**Group row** (32 px, bg `#e2e2e2`, border-top `#cfcfcf`): chevron ▼/▶ (expand/collapse) · swatch + bold item name in text colour + summary (`3 polygons · 1 ring`) · **Grade** (bold 16 px; `—` in orange when empty; Blastocoel shows the number) · Frame `HH:MM` · Slice `51/101` · eye (whole group, D-84) · bin (whole group).

**Child row** (28 px, indented 18 px, grid `24px 1fr 76px 40px 54px`): shape icon (polygon/ring) + name (`TE-1`) + kind (`Polygon`/`Ring`; Key Point shapes are `Polygon`, D-75) · Source · eye · bin.

Only groups with ≥ 1 shape are listed (a grade chosen before drawing is not a row, D-81). Group order: frame → slice **descending** → item (ICM, TE, Blastocoel) **[Changed 2026-12-01, D-202]**; children by creation order (P-18). Groups start collapsed; the group of the region that was just drawn, pasted, moved or selected expands (P-18).
**Current frame [Added 2026-11-10, D-165]:** the group row of the current frame + slice keeps its grey background and gets the 3 px left bar of §3.6; its child rows get the light-blue background + bar (the very light background without bar when only the frame matches).

Row click: **child** row = select the region + jump to its frame + slice (D-30); double-click = the same + edit mode. **Group** row = jump to its frame + slice, clears the region selection, no edit mode; the chevron toggles expand/collapse (P-18).

Summary: `3 groups · 6 shapes` (format `<n> groups · <m> shapes`). Footer: `Grade is set per group · click a row to jump to its frame + slice`.  
Sample (screenshot): group **TE** (grade B, 46:11, 51/101, expanded) with children `TE-1 Polygon Auto`, `TE-2 Polygon Auto`, `TE-3 Polygon Manual`, `TE-4 Ring Manual`; group **ICM** (grade A, 1 polygon, 46:11, 51/101, collapsed); group **Blastocoel** (grade 4, 1 polygon, 46:11, 48/101, collapsed).

### 8.5 Data model
```text
GradeGroup {
  key: (item ICM|TE|Blastocoel, frame_index, slice)  // unique
  frame_time, grade (A|B|C for ICM/TE, 1..6 for Blastocoel)|null, source, ai_grade|null, hidden,
  regions: list<GradeRegion>
}
GradeRegion { id, kind (Polygon|Ring), outer, inner|null, source, hidden }
```
Implementation (D-74, P-20): regions are stored as Group A `AiRegion` records with `label` = item (so drawing, editing, copy/paste and painting are shared); the grade is stored separately per (dish, well, module, item, frame, slice) with `grade`, `source`, `ai_grade`. A group is derived from the regions with the same key. Group `hidden` = all its regions hidden (D-84).

---

## 8b. Group E – Measurements: AI-08 Morphometry Engine **[Added 2026-12-03, D-204 – built, app check pending]**

Layout: the Annotate block holds the form (§8b.1) with the status, `Revert` and `Save` below it. **No Feedback table** for AI-08 (**[Changed 2026-12-03, D-206]**; the table of D-205 was removed).

The embryologist **types** blastocyst measurements. One set of values per **well** (the whole sequence): no frame, slice or time is stored. Every value is typed by the user; the app computes nothing. Manual only (no AI result file, no Sync AI Data, no Frame review, no Evaluation).

### 8b.1 Fields
Form in the Annotate block, one row per value: name / field / unit. **[Changed 2026-12-03, D-207]** The group name (bold, hint in grey below it) is a left column spanning the rows of its group, a thin line between groups (was: a heading row above the first field).

| Heading (hint) | Name | Unit | Allowed |
|---|---|---|---|
| `Embryo` (`ZP inner edge`) | `Diameter` | µm | ≥ 0 |
| | `Area` | µm² | ≥ 0 |
| `Zona pellucida` (`outer − inner edge`) | `Thickness` | µm | ≥ 0 |
| `Blastocoel` | `Area` | µm² | ≥ 0 |
| | `Occupation ratio` | % | 0 – 100 |
| `ICM` | `Equivalent diameter` | µm | ≥ 0 |
| | `Area` | µm² | ≥ 0 |
| | `Area ratio` | % | 0 – 100 |
| `TE thickness` (`normal direction`) | `Mean` | µm | ≥ 0 |
| | `SD` | µm | ≥ 0 |
| | `CV` | % | ≥ 0 (no upper limit) |
| `TE cell count` (`estimated`) | `Estimated count` | cells | whole number ≥ 0 |
| `Expansion speed` (`tSB → tB`) | `Speed` | µm/h | any (negative = shrinking) |

### 8b.2 Behaviour **[Changed 2026-12-03, D-205: Save button]**
- Decimal point `.` only, at most 2 decimals; only digits and `.` can be typed (minus only in `Speed`; `Estimated count` digits only).
- The form is a **draft** until **`Save`** (or Enter in any field). A field that differs from the saved value has a light-orange background and the tooltip `Saved: <value>` (`Saved: –` when nothing is saved). Below the form: status `n/13 saved` (+ ` · m not saved` in orange when there are changes; **[Changed 2026-12-03, D-206]**), **`Revert`** (back to the saved values) and **`Save`** (primary); both disabled without a change.
- Focus-out checks that one field: wrong text (`12.`, `-`, a `%` above 100) → red border and the message under the field (`Enter a number with up to 2 decimals`, `Enter a whole number`, `Must be 0 – 100`, `Must be 0 or more`).
- **Save** checks all values: any wrong value → nothing is saved, every wrong field marked, focus on the first, toast `Not saved – check the marked values`. All valid → saved (values shown without trailing zeros, `12.50` → `12.5`), one undo step `Save measurements`, file written by the autosave (§14.2). Same values → nothing to save.
- Empty field = no value. All fields empty and saved = no file.
- The draft is kept per dish + well (like the AI-03/04 pending event); it is not written to a file and is lost on app exit. Ctrl+Z / Ctrl+Y while a field has the focus edit that field's text; outside the fields they undo / redo the last Save.
- Hidden for AI-08: drawing tools, Frame review row, Feedback table, Evaluation panel. `Sync AI Data` is disabled. The timeline stays for frame navigation, without legend or marks.
- Values are per dish + well (D-48); changing the well shows that well's values and draft. File format §14.6b.

### 8b.3 ~~Feedback table~~ **[Added 2026-12-03, D-205 – removed the same day, D-206]**
The table of saved values (Group / Item / Value / Unit) is not shown: the 13-field form left it too little height. Its two extra facts moved into the form: the saved value as the tooltip of a changed field, the count in the status line (§8b.2).

## 8c. Group F – Score: AI-10 Gardner Grade Composer **[Added 2026-12-03, D-208 – built, app check pending]**

The embryologist picks one **Gardner score** per **well** (the whole sequence). No frame, slice or time. Manual only (no AI result file, no Sync AI Data, ~~no proposal from the AI-09 grades~~ **[Changed 2026-12-09, D-213]** the AI-09 grades can be copied in and are written back on Save (§8d), no Frame review, no Evaluation, no Feedback table, timeline without legend or marks).

- Annotate block: `Gardner score` + dropdown (first entry `—` = no score, then the 54 values `1AA 1AB 1AC 1BA … 6CC` = expansion 1–6 × ICM A–C × TE A–C) + grey hint `expansion · ICM · TE`. **[Added 2026-12-08, D-211]** The dropdown also takes typed text: only the values that start with it are listed (case-insensitive, `4a` → `4AA`, `4AB`, `4AC`); typed text equal to a value becomes the pick; other text is replaced by the pick on Enter / leaving the field; while the field has the focus, Ctrl+Z / Delete act on its text (D-42); below it the status, **`Revert`** and **`Save`**, as AI-08 (§8b.2).
- A pick is a **draft** until Save (or Enter on the dropdown while its list is closed, D-211): light-orange dropdown, tooltip `Saved: <score>` (`Saved: –` when none), status `Saved: <score>` / `No score saved` + ` · not saved` in orange. Revert drops the pick. The draft is kept per dish + well and lost on app exit.
- Save = one undo step `Save Gardner score`; saving `—` removes the score (file moved to the backup). File format §14.6c.

## 8d. ICM / TE / Blastocoel shared by AI-06, AI-09 and AI-10, shown in AI-08 **[Added 2026-12-09, D-213 – built, app check pending]**

- **One set of shapes.** AI-06 and AI-09 keep their regions in one list per well. AI-09 shows the regions labelled ICM, TE or Blastocoel; AI-06 shows every label. Drawing, editing, hiding, deleting, `Change label` (AI-06) and `Move to` (AI-09) in either module change the same region. The two modules share one undo stack, so Ctrl+Z in one module can undo a step done in the other.
- **Grades** stay in AI-09 (AI-06 has no grade buttons). Deleting the last region of an AI-09 group in AI-06, or changing its label to another AI-06 label, clears that group's grade in the same undo step (§8.3, D-81).
- **File.** The shared regions are saved in `NN-ai09-fb.json` (§14.5), whichever module drew them; ~~the other AI-06 labels stay unsaved~~ **[Changed 2026-12-09, D-215]** every AI-06 region, the shared three included, is also saved in `NN-ai06-fb.json` (§14.5b); on reload the shared three come from the AI-09 file only. A Ring on ICM or Blastocoel drawn in AI-06 is refused by the AI-09 file as in AI-09 (D-121); the AI-06 file accepts it, but it is not read back from there.
- **AI-08 / AI-10 view.** The image shows the AI-09 regions of the frame + slice on screen, view only: AI-09 colours and name badges (`ICM-1`, `TE-1 ring`), no selection, hover, drag or menu. Above the form: `AI-09 · frame F, slice S: Blastocoel 4 · ICM B · TE A` (`–` = no grade; `AI-09: no image shown` without a frame).
- **AI-10 ↔ AI-09.** Gardner score = `[Blastocoel 1–6][ICM A–C][TE A–C]`.
  - Below the dropdown, **`Use AI-09 grades`** puts the score built from the AI-09 grades of the frame + slice on screen into the pick (draft; Save still needed). Enabled when all three grades exist and the score differs from the pick; otherwise the tooltip names what is missing (`Missing: ICM, TE`).
  - **Save** of a score also sets the three AI-09 grades of the frame + slice on screen, in the same undo step `Save Gardner score`. Save is enabled when the pick differs from the saved score **or** from those AI-09 grades. Saving `—` does not touch AI-09. Undo puts back a grade only if it still has the value that Save wrote.
  - A later change of an AI-09 grade does not change the saved score; the line then ends with `differs from saved score` in orange.
- AI-09 grades are still not saved to a file (§14.5): after a restart `Use AI-09 grades` stays disabled until the frame is graded again.

---

## 9. Constraint summary

| Module | Record unit | Frame | Slice | Count allowed | Grade | Saved when |
|---|---|---|---|---|---|---|
| AI-01 PN | Region | 1 | 1 | Many per frame+slice | – | Shape finished |
| AI-02 microPN | Region | 1 | 1 | Many per frame+slice | – | Shape finished |
| AI-03 DC | Event | Start + End | – | Many; same label no overlap | – | **Save event** |
| AI-04 RC | Event | Start + End | – | Many; same label no overlap | – | **Save event** |
| AI-05 Cell | Region | 1 | 1 | Many per frame+slice | – | Shape finished |
| AI-06 ESS | Region | 1 | 1 | Many per frame+slice, any label | – | Shape finished |
| AI-07 Stage | Mark | **1 per stage** | – | Max 1 record per stage (17 stages) | – | Immediately on press |
| AI-08 Morphometry **[Added 2026-12-03, D-204, D-205]** | Well value set | – | – | 1 set of 13 values per well | – | **Save** (or Enter) |
| AI-10 Gardner **[Added 2026-12-03, D-208]** | Well score | – | – | 1 score per well (`1AA` … `6CC`) | – | **Save** (or Enter) |
| AI-09 Grader | Group → Region | 1 | 1 | Many regions per group | **1 per group** (ICM/TE A–C, Blastocoel 1–6) | Shape finished; grade press |

---

## 10. Keyboard shortcuts

| Key | Scope | Function |
|---|---|---|
| ← / → | All | Previous / next frame |
| ↑ / ↓ | All | Previous / next slice |
| Enter | A, D | Finish current shape |
| Enter | B | Save event (nothing on an error) **[Clarified 2026-10-28, D-100]** works wherever the focus is in the main window, except in text fields, popups and dialogs; only while the editor holds a pending event |
| Esc | All | While dragging the timeline marker: cancel the drag, back to the frame before the press; nothing else happens (no edit-mode end, no shape cancel, no pending-event clear) **[Added 2026-10-27, D-58/D-60]** |
| Esc | A, D | Cancel current shape; also cancels a running edit drag, e.g. an add-vertex drag: nothing is added (§5.4, D-152) **[Clarified 2026-11-06]**; on another image it discards the kept unfinished shape (§5.4 item 5) **[Added 2026-12-08, D-212]** |
| Esc | B | Clear pending event (also ends an edit) **[Clarified 2026-10-28, D-100]** same scope as Enter; during a timeline drag only the drag is cancelled (D-60) |
| Delete | A, D | Remove selected region – one undo step, toast with Undo; ignored while drawing / dragging and while typing in a text field; AI-09: removes the empty group's grade in the same step (§5.4 Delete key, D-85) **[Clarified 2026-10-27]** **[Changed 2026-11-05, D-146]** every selected record is removed in one undo step (regions; also AI-03 / 04 events and AI-07 stages), toast `n … removed` |
| Backspace | A, D | While drawing: **Key Point** – remove the last vertex (D-91); **Ring** – remove the last vertex of the current contour, on an empty inner contour reopen the outer one (§5.7, D-78). Removing the only vertex cancels the shape. Outside drawing Backspace keeps its current behaviour **[Added 2026-10-27]** |
| Ctrl+Z / Ctrl+Y | All | Undo / redo |
| Ctrl+click / Shift+click / Ctrl+A | Table | Add / remove a row, select a range, select all rows **[Added 2026-11-05, D-146]**; Ctrl+click on a region in the image adds / removes it (D-148) |
| Ctrl+C / Ctrl+V | A | Copy selected region / paste on the current frame + slice **[Added 2026-10-27, D-35]**; Feedback tab only; not active while typing in a text field; no-op when nothing is selected / clipboard empty (D-42) **[Changed 2026-11-05, D-146]** several selected regions are copied / pasted together (one undo step) |
| Space + left drag | A, D | Pan the image whatever tool is chosen **[Added 2026-12-07, D-209]**: no shape is started, a shape being drawn keeps its vertices, selection and edit mode stay. Taken while the pointer is over the image, unless a text field has the focus. Open hand while Space is held, closed hand while dragging |
| P / R | A, D | Polygon / Ring |
| 1 / 2 / 3 | B | Select label 1 / 2 / 3 |
| S / E | B | Start / End at current frame |
| 1 / 2 | D | Item ICM / TE – **open (later):** with Blastocoel (D-74) a third item and the numeric grades 1–6 need keys; digits now clash between items and Blastocoel grades. Decided when shortcuts are built |
| A / B / C | D | Grade for selected item (ICM / TE) |
| N | C | Record first unrecorded stage (in order) at current frame **[Decided 2026-10-28, D-108]** one undo step, no toast (first record); AI-07 on the Feedback › AI Annotation sub-tab only; not while typing in a text field, not during a timeline drag; nothing when all 17 stages are recorded; in other modules the key is not taken |

---

## 11. Qt5 implementation notes

| Part | Suggestion |
|---|---|
| Toggle button | `QPushButton::setCheckable(true)` + `QButtonGroup::setExclusive(true)`; style `QPushButton:checked {…}`; light colour via `QColor::lighter(170)`; hatch via custom `paintEvent` with `Qt::BDiagPattern` or a tiled pixmap |
| Palette | Shared `QHash<QString, QColor>` (base + text colour) for scene, buttons, table, timeline |
| Image drawing | `QGraphicsScene` + `QGraphicsPathItem`; Ring via `QPainterPath` with `Qt::OddEvenFill` |
| Timeline | `QWidget` subclass, override `paintEvent` (`fillRect`, `drawEllipse`, `drawLine`, `drawText`), `mousePressEvent` to jump frames, `QEvent::ToolTip` for tooltips; x = `8 + hours*(w−16)/240` |
| Frame slider with marks | Subclass `QSlider`; paint event/mark ticks in `paintEvent` before the handle |
| Table (groups A, B, C) | `QTableView` + `QAbstractTableModel`; `Qt::ForegroundRole` for label text colour, `Qt::DecorationRole` for swatch; `QStyledItemDelegate` for Hide/Remove; sorting via `QSortFilterProxyModel` |
| Table AI-09 | `QTreeView` + two-level model (Group → Region), `setRootIsDecorated(false)` with custom chevron delegate, grade cell via delegate. **Implementation (P-21):** a flattened two-level model in the shared `QTableView` table block (group rows + child rows of the expanded groups, row spans for the child grid, chevron via the delegate) |
| Selection sync | Shared `QItemSelectionModel` between table and scene |
| Undo | `QUndoStack` + `QUndoCommand` per operation |
| Shortcuts | `QShortcut`, `Qt::WindowShortcut` |
| AI Module row | `QLabel` (`QSizePolicy::Fixed`, width 112) + `QComboBox` (`Expanding`, `AdjustToMinimumContentsLengthWithIcon`, elide) |

---

## 12. Suggested C++ data model

```cpp
enum class Source { Auto, Manual };

struct Region {                    // AI-01/02/05/06
    int id; QString label;
    int frameIndex, sliceIndex; double frameHours, sliceOffsetUm;
    QPolygonF outer; std::optional<QPolygonF> inner;   // inner => Ring
    Source source; bool hidden;
    std::optional<Region> aiOriginal;
};
struct IntervalEvent {             // AI-03/04
    int id; QString label;         // DC1|DC2|RC1|RC2|Normal
    std::optional<double> startHours, endHours;
    Source source; bool hidden;
    // [changed 2026-10-27] C++14: hasStart / hasEnd flags + frame index + minutes, noInterval (D-71), ai_original fields (AiIntervalEvent)
};
struct StageMark {                 // AI-07, unique per stage
    QString stage; int frameIndex; double frameHours;
    Source source; std::optional<double> aiOriginalHours;
    // [changed 2026-10-28] C++14: AiStageMark { stage, frameIndex, frameMinutes, source, hasAiOriginal, aiOriginalFrameIndex, aiOriginalMinutes }
};
struct GradeRegion { int id; bool ring; QPolygonF outer; std::optional<QPolygonF> inner; Source source; bool hidden; };
struct GradeGroup {                // AI-09, key = (item, frameIndex, sliceIndex); item = ICM|TE|Blastocoel
    QString item; int frameIndex, sliceIndex; double frameHours;
    QString grade;                 // "A"|"B"|"C" (ICM/TE), "1".."6" (Blastocoel), empty = none [changed 2026-10-27, D-74]
    Source source; QString aiGrade; bool hidden;   // aiGrade empty = none (C++14, no std::optional)
    QVector<GradeRegion> regions;
};
enum class Verdict { None, Correct, Incorrect };
// [added 2026-10-29, CR D-111; redesigned D-114, §3.8] AI-01 / AI-02 Evaluation panel, per dish + well + module. C++14: has-flags
enum class EvaluationItem { PN, MicroPN };              // AI-01 = PN, AI-02 = MicroPN
struct EvaluationValue { bool hasValue; int value; };   // PN: count ≥ 0 (annotator: 0 … 4, 4 = "4+"); Micro PN: 0 = False, 1 = True
struct Evaluation {
    EvaluationItem item;
    EvaluationValue ai;            // AI value, never changed
    EvaluationValue annotator;     // set via the dropdown (undoable); hasValue = false = None
};
// [added 2026-11-02, D-118] Both values are persisted in the AI-01 / AI-02 feedback file (§14.4):
// number_of_pns / has_micro_pn (final = annotator, else ai) + *_ai_predicted + *_annotator (null = not set).
```

---

## 13. Open issues & default to implement

| # | Question | Default until confirmed |
|---|---|---|
| 1 | Re-press behaviour of Start/End/stage buttons (§7.4) | Hybrid rule in §7.4 |
| 2 | Does `Normal` (AI-03/04) need Start/End, or always go with **None**? | ~~Treat as normal label requiring Start/End; None just clears the pending event~~ **Answered 2026-10-27 by D-71:** Normal needs Start + End **or** None; None is a "no interval" toggle |
| 3 | AI-07 needs an **N/A** state to distinguish "not occurred" from "not annotated"? | No N/A |
| 4 | AI-07 Time-cell ◀ ▶ editing and `N` shortcut? | Implement as proposed – **built 2026-10-28 (D-108)**, see §7.3 and §10 |
| 5 | Scope of Correct/Incorrect: current frame or whole module result? | Current frame. **[Closed 2026-11-04, D-138]** Correct / Incorrect replaced by the per-frame lock `Frame review` |
| 6 | AI-08 not defined | ~~Do not implement~~ **Answered 2026-12-03 by D-204:** AI-08 Morphometry Engine, typed values per well (§8b, §14.6b) |
| 7 | Contrast of text on pressed buttons | Keep look; allow bold in `:checked` |
| 8 | **[Added 2026-11-02]** Feedback-file points to confirm with the AI team (§14.9) | Implement the §14 rules; change when the AI team answers |
| 9 | **[Added 2026-11-04, D-130]** `Sync AI Data`: coordinate space of TL4 AI result files; result files / formats for AI-03 / 04 / 05 / 07 / 09 (TL4 `ai03.json` is a cell classifier); merge of a re-sync with edited Auto regions | ~~TL4 refused~~ TL4 enabled 2026-11-04 (D-143, AI coordinates assumed original pixels – to confirm); only AI-01 / AI-02; ~~re-sync replaces all `Auto`, keeps all `Manual` (no merge)~~ **merge decided 2026-11-04 (D-137 … D-141):** per frame, locked frames kept, unlocked frames' `Auto` replaced when different |

---

## 14. Feedback files (save / reload) **[Added 2026-11-02, D-115 … D-122, P-39 … P-45 – built (F1 … F8), app check pending]**

The **file format** is defined by the AI team in `2026-10-26-ai-annotation-feedback/schemas/FEEDBACK_SCHEMA.md` and the sample files `schemas/sample-ai0x-fb.json`. This section says **how the app fills and reads it**. Where the app deviates from or extends the format, it is marked and listed in §14.9. DECISIONS wins over this section.

### 14.1 Files and location (D-115, D-122)
- **[Changed 2026-11-02, D-123]** The files are in the subfolder **`feedback`** of the dish folder: `<DishInfo::mAnnotationFolder>/feedback/NN-aiXX-fb.json` (e.g. `D:\data astec\result\20200414155606\DISH5\feedback\01-ai01-fb.json`). `feedback` is created on the first write if the dish folder exists; a missing dish folder is an error (nothing created).
- One file per **dish + well + module**: `<DishInfo::mAnnotationFolder>/NN-aiXX-fb.json` (now inside `feedback/`, see above), with `NN` = 1-based well number, two digits (`01` … `25`, the same rule as the legacy `NN-fb.json`) and `XX` = `01`, `02`, `03`, `04`, `05`, `09` (**[Added 2026-12-03, D-204]** and `08`; **D-208** `10`; **[Added 2026-12-09, D-214]** `07`; **D-215** `06`). Example: `…/DISH3/07-ai01-fb.json`. TODO: confirm with the AI team that the result files `NN-aiXX.json` live in the same folder.
- ~~**AI-06 and AI-07 have no schema → no file.**~~ ~~**[Changed 2026-12-09, D-214]** **AI-06 has no schema → no file**; its data stays session-only (D-09) until the AI team defines a format (its ICM / TE / Blastocoel go to the AI-09 file, D-213).~~ AI-07 has a file since D-214 (§14.6d). **[Changed 2026-12-09, D-215]** AI-06 has a file too, in a format defined by the app (§14.5b); every module now has a file.
- A feedback file **replaces the whole AI result** of its module (schema §0, §2): it holds every label of every frame. "No file" = not reviewed.

### 14.2 When files are written (D-116, P-44)
- **Autosave** at the save points of §9 ("Saved when"): any committed change of a module's data (shape finished / edited / removed / pasted / moved, Hide / Show, Save event, event edit / remove, grade press, Evaluation `Set …`, undo / redo of any of these). Writes are debounced (≈ 1 s per dish + well + module) and **flushed** on well change, dish change and app exit.
- Only a dish + well + module **changed by the user** in this session is written. Opening or reloading a well never writes. If the new content equals the file on disk (ignoring `updatedAt`), nothing is written.
- Not saved: the AI-03/04 pending event (D-70), the clipboard, selection, edit mode.
- ~~Upload Annotation Data (§3.7) still does nothing (D-113).~~ **[Changed 2026-11-17, D-190]** Upload Annotation Data (§3.7) also **flushes** the pending writes, then asks AstecImageTransfer to upload the dish's `feedback/` folder.

### 14.3 Time keys (D-119)
- `shot_time` = the frame's **shot date-time, 14 digits `YYYYMMDDhhmmss`**, on TL3 and TL4 (D-125) – the same value as the date under the Well View image. TL4: the time folder itself; TL3: StartTime + the 7-digit folder offset (`DateTimeCalc::GetShotTime`). On read, 7 or 14 digits are accepted for every module (D-124); a 7-digit value is matched against the TL3 time folder, so files written before D-125 still load (and are rewritten with 14 digits on the next change).
- `time` = **elapsed time from insemination to the shot**, written as 7 digits `dhhmmss` (`d` = days 0 … 9). Computed as `DateTimeCalc::GetElapseSec(StartTime, InsemiTime, timeFolder)`: the shot time (StartTime + folder offset on TL3, the folder itself on TL4) minus InsemiTime. So `time` ≠ `shot_time` in general. It is the same value as the "`hh:mm` elapsed" text under the Well View image (confirmed by the user, D-124).
- **Note:** in the AI-01 / AI-02 samples `time == shot_time`, which suggests the AI team's samples may use StartTime as the base. TODO: confirm with the AI team (§14.9). **Checked 2026-11-02:** the AI-05 and AI-09 samples (TL4) fit one constant insemination time for every frame (AI-09: 2019-12-03 14:33:00 = `insemitime` of `label_studio_sample.json`), so they use the insemination base; only the TL3 samples AI-01 / AI-02 are ambiguous.
- **Days ≥ 10:** the app's own 7-character TL3 folders write the day in base 36 (`a` = day 10, `DateTimeCalc::GetSecFromTimeFolderStr`, 14-day capture). The schema asks for 7 **digits**, so frames ≥ 10 days are an error for now (`AiFeedbackTime::MaxDays`); to confirm with the AI team.
- AI-03 / AI-04 `start_time` / `end_time` use the same `time` definition (the Start / End frames of the event).
- **Edge cases, all explicit errors** (no fallback; nothing written for the dish + well + module; message shown; data kept in memory):
  - InsemiTime empty / unparsable → `Insemination time is not set for this dish`; StartTime empty / unparsable on a TL3 dish (TL4 does not need it) → `Start time is not set for this dish`.
  - A frame shot **before** insemination (negative elapsed time) → `Frame <n> (<time folder>) is before insemination`.
  - Elapsed time ≥ 10 days (does not fit 7 digits) → `Frame <n> (<time folder>) is 10 days or more after insemination`.
  - A frame without a time folder → `Frame <n> has no time folder` (`n` 1-based).

### 14.4 AI-01, AI-02, AI-05 (regions)
| Field | Value |
|---|---|
| `aiModuleType` | `"AI_01"` / `"AI_02"` / `"AI_05"` |
| `updatedAt` | local time of the write, `YYYYMMDDhhmmss` |
| `image_size` | `{width, height}` of the **original** image (before the viewer shrinks it, D-129; TL4 2048×2048, TL3 964×1288); regions with different display sizes → error; size not known yet → not written |
| `number_of_pns` (AI-01) | final value (§3.8 storage, D-118): annotator, else ai_predicted; **null allowed** (schema deviation, warning) |
| `number_of_pns_ai_predicted`, `number_of_pns_annotator` (AI-01) | **extension (D-118)**: raw values, int or null, written right after `number_of_pns`; `ai_predicted` = the well's AI value, null when none (D-136) |
| `has_micro_pn`, `has_micro_pn_ai_predicted`, `has_micro_pn_annotator` (AI-02) | same rules, bool or null |
| `annotations[]` | one entry per region (Polygon or Key Point; no Ring in these modules), sorted by frame, then slice, then creation; **regions of every slice** are written, each with its `slice` (D-126); **hidden regions are written** (§3.6 "still uploaded"); removed regions are not |
| `time`, `shot_time` | §14.3 |
| `slice` | **extension (D-126, 2026-11-03)**: the region's slice, **0-based** integer (`AiRegion::sliceIndex`; the UI shows +1), right after `shot_time`; a region without a slice → error. **[2026-11-04, D-133]** On read, the older key `slice_index` is accepted as an alias (never written) |
| `source` | **extension (D-131, 2026-11-04)**: `"auto"` (from the AI) or `"manual"` (drawn / edited by the user), right after `slice`. Missing on read → `Manual` |
| `type` | `"polygonlabels"` |
| `polygonlabels` | `["PN"]`, `["MicroPN"]` (the app label `microPN` is mapped), `["Cell"]`. One label table for read and write (D-132): on read `Micro PN` / `MicroPN` / `microPN` are accepted for AI-02 |
| `points` | the outer contour (`AiRegion::outer`, not closed, vertex order kept) converted from display to **original** image pixels (× original / display, D-129), rounded to 2 decimals (P-39) |

No regions at all (after the user removed them) → `annotations: []` = no object in any frame.

### 14.5 AI-09 (regions; grades not in the file)
- Same layout as §14.4 (no embryo-level value). `polygonlabels` = `["ICM"]`, `["TE"]`, `["Blastocoel"]` (the item).
- **TE Ring** (schema §8): `points` = **inner** contour, `holes` = [**outer** contour], `"ring": true`, `"outerclosed": true`; key order `…, points, ring, holes, outerclosed` as in the sample. A TE polygon has none of the three fields.
- **A Ring on ICM or Blastocoel is refused** (D-121): the AI-09 file is not written and the message names the region; the user removes it or redraws it as a polygon. The Ring tool stays available for every item.
- **Grades (A / B / C, 1 … 6) are not in the schema → not written**, session-only (§14.9).
- **[Added 2026-12-09, D-213]** ICM / TE / Blastocoel regions drawn in AI-06 are written to this file too (one shared list, §8d); a change of another AI-06 label does not rewrite it.

### 14.5b AI-06 (regions, D-215) **[Added 2026-12-09 – built, app check pending]**
- App extension (no schema from the AI team; to confirm, §14.9). Same layout as §14.5: `aiModuleType` `"AI_06"`, `image_size`, `annotations[]` with `time`, `shot_time`, `slice`, `source`, `type`, one label, `points`. No embryo-level value, no lock file.
- **Labels** in snake_case: `zona_pellucida`, `whole_embryo`, `blastocoel`, `icm`, `te`, `blastomere_boundary`, `fragment`, `perivitelline_space`, `hatching_opening`. On read only these names are accepted (the display names such as `Zona Pellucida` are an error).
- **All 9 labels** are written, the shared ICM / TE / Blastocoel too (§8d), so any change of the shared list (also from AI-09) rewrites this file.
- **Ring on any label**, encoded as the AI-09 TE ring: `points` = inner contour, `holes` = [outer contour], `"ring": true`, `"outerclosed": true`.
- **Read:** the whole file is checked (§14.8); `icm` / `te` / `blastocoel` entries are skipped, because the AI-09 file is their source; only the other six labels are loaded. The "no data in the session" rule of §14.8 counts only those six labels for AI-06, so the AI-06 and the AI-09 file load independently.
- Sample: `schemas/sample-ai06-fb.json`, `FEEDBACK_SCHEMA.md` §8f.

### 14.6 AI-03, AI-04 (intervals, D-120)
| Field | Value |
|---|---|
| `aiModuleType` | `"AI_03"` / `"AI_04"`; no `image_size`, no `annotations` |
| `direct_cleavage_pattern` / `reverse_cleavage_pattern` | `"dc1"` / `"dc2"` (`"rc1"` / `"rc2"`) when **all** DC (RC) events have that label; `"none"` when there are only `Normal` events (with or without interval) |
| `direct_cleavage_range[]` / `reverse_cleavage_range[]` | one `{start_time, end_time}` per DC (RC) event, sorted by start; `Normal` events are not written as ranges; `"none"` → `[]`; **[Added 2026-12-01, D-203]** a DC1 / DC2 (RC1 / RC2) no-interval event → its pattern + `[]` (e.g. `"dc1"` + `[]`) |

- Written only when the well has **≥ 1 saved event**. All events removed after a file was written → the file is moved to the backup (P-44), i.e. back to "not reviewed".
- **Errors (not written, message):** DC1 and DC2 (RC1 and RC2) events in the same well; overlapping DC (RC) ranges (touching ends allowed, as P-10).
- Hidden events are written. The pending event is not.

### 14.6b AI-08 (measurements, D-204) **[Added 2026-12-03 – built, app check pending]**
| Field | Value |
|---|---|
| `aiModuleType` | `"AI_08"`; no `image_size`, no `annotations` |
| `results.<group>.<key>` | `{ "value": <number or null>, "unit": "<fixed unit>" }` for every value of §8b.1, in that order; groups `embryo`, `zona_pellucida`, `blastocoel`, `icm`, `te_thickness`, `te_cell_count`, `expansion_speed` |
| `results.te_cell_count` | `{ "estimated_count": <integer or null>, "unit": "cells" }` |
| `results.expansion_speed.evaluation_range` | always `{ "start": "tSB", "end": "tB" }` |

- Every value is written, an empty one as `null`; units are fixed by the app (`µm` with U+00B5, `µm²`, `%`, `cells`, `µm/h`); numbers with 2 decimals at most, always with a decimal point (`62.0`).
- Written when **≥ 1 value** is set; all values cleared after a file was written → the file is moved to the backup (P-44). No image size is needed.
- **Read:** missing key or `null` = no value. Unknown key, a value that is not a number, out of range (§8b.1) or a non-integer count → the file is not loaded and not overwritten (P-43). `unit` and `evaluation_range` are not checked.
- Format and sample: `FEEDBACK_SCHEMA.md` §8b, `schemas/sample-ai08-fb.json`.

### 14.6c AI-10 (Gardner score, D-208) **[Added 2026-12-03 – built, app check pending]**
| Field | Value |
|---|---|
| `aiModuleType` | `"AI_10"`; no `image_size`, no `annotations` |
| `results.gardner_score` | `"1AA"` … `"6CC"` |

- Written when a score is saved; score removed → the file is moved to the backup (P-44).
- **Read:** `results` must hold only `gardner_score`; a missing key or `null` = no score; any other value → not loaded, not overwritten (P-43).
- Sample: `schemas/sample-ai10-fb.json`, `FEEDBACK_SCHEMA.md` §8c.

### 14.6d AI-07 (stages, D-214) **[Added 2026-12-09 – built, app check pending]**
| Field | Value |
|---|---|
| `aiModuleType` | `"AI_07"`; no `image_size`, no `annotations` |
| `results[]` | one `{ "stage", "range" }` per recorded stage, in stage order (`tPNa tPNf t2 … t9+ tSC tM tSB tB tEB tHN`); unrecorded stages are left out |
| `stage` | the app's stage name as shown on the button |
| `range.start_frame`, `range.end_frame` | the frame of the mark, **0-based** index in the well's time-folder list; `start = end` (one frame per stage, §7) |
| `range.start_time`, `range.end_time` | `time` of that frame (§14.3, 7 digits from insemination, as AI-03); `start = end` |

- No `source`, `slice` or `ai_original` (like AI-03 / AI-04). Written when **≥ 1 stage** is recorded (autosave on every record, overwrite, remove, undo, redo); all stages removed → the file is moved to the backup (P-44). No image size is needed.
- **Read:** the frame comes from `start_time`. Not loaded and not overwritten (P-43): an unknown stage, a stage listed twice, a key not in the format, `start_frame` / `end_frame` not a whole number ≥ 0, `start_time` / `end_time` not 7 digits, `start > end`, a `start_time` that matches no frame. Loaded with a log warning (`start_time` used): `start_time ≠ end_time`, `start_frame` not the frame of `start_time`. Stages come back as `Manual`, without undo steps.
- Sample: `schemas/sample-ai07-fb.json`, `FEEDBACK_SCHEMA.md` §8e.

### 14.7 Writing safely and validation (P-39 … P-42, P-45)
- Own ordered JSON writer (Qt's `QJsonObject` sorts keys): key order as in the samples, 4-space indent, LF, UTF-8 **without BOM**, coordinates always with a decimal point (`498.0`).
- Written through `QSaveFile` (temp file + rename): a crash, a full disk or a lost network share never leaves a half-written file, and the previous file stays. Before replacing, the previous version is copied to `NN-aiXX-fb.json.bak` (one generation).
- Before every write the content is checked against the schema rules (`FEEDBACK_SCHEMA.md` §9) and the rules above. **Error → nothing is written**, the data stays marked as changed, and the message `Not saved – AI-01: <reason>` is shown (text toast, no Undo button). **Warning** (e.g. > 3 PN or > 12 cells at one `time`, final value null) → written, logged.
- Write failure (read-only folder, disk full, network share gone): message `Not saved – AI-01: <system error>`, data kept as changed, retried on the next change or flush; the same failure is shown once until a write succeeds. **[2026-11-25, D-197]** The unsaved file is kept across dish changes and retried every 30 s and at dish change / app exit (also from another dish); a dish change with such files shows `Not saved yet – n file(s) of the previous dish, will retry`; closing the app with files still unsaved asks `n feedback file(s) could not be saved` **Retry** / **Quit anyway**.
- Paths with non-ASCII characters are supported (`QString` paths only).

### 14.8 Reload (D-115, P-43)
- When a dish + well is opened, each module's feedback file is read **if that dish + well + module has no data in the session yet** (session data wins). Reading never creates undo steps and never triggers a write.
- Regions come back with the **Source of the file** (`source`, D-131; missing → `Manual`), events as **`Manual`**; all **visible**, without `ai_original` (the file has neither). The slice comes from `slice` (D-126); an entry **without** `slice` (older files, other tools) is placed on the **default slice of its frame** (the slice the viewer shows when it opens the frame). A `slice` outside the frame's slices, or a frame whose slice count is not known, makes the file **not loaded** (rule below).
- `time` / `shot_time` are matched to the well's frames by recomputing §14.3. AI-07: each entry → one `Manual` stage mark on the frame of `start_time` (§14.6d). AI-03/04: each range → one event with the pattern's label (`dc1` → `DC1` …); `"none"` + `[]` → one `Normal` no-interval event; `"dc1"` + `[]` → one `DC1` no-interval event (D-203). AI-01 / AI-02: `*_annotator` → the annotator value; `*_ai_predicted` → the AI value of the Evaluation panel (D-136; null / missing → None). A file without `*_annotator` (e.g. written by another tool) → its final value is taken as the annotator value.
- **[Added 2026-11-04, D-129]** Region files (AI-01/02/05/09, **D-215** AI-06) are read only once the well's image is shown (its display and original size are known). Coordinates are converted back to display pixels: `image_size` = original size → × display / original; `image_size` = display size (TL4 files written before D-129) → as is; any other size → not loaded (`image_size WxH does not match the image (W0xH0)`).
- **A file that cannot be read completely** (parse error, invalid content, a `time` / `shot_time` that matches no frame) is **not loaded**, autosave is **switched off** for that dish + well + module for the session (so the file is not overwritten), and the message `Feedback file not loaded – AI-01: <reason>` is shown.
- ~~Loading the AI result files (`NN-aiXX.json`) as `Auto` data is **Later** (not in this feature).~~ **[Changed 2026-11-04]** AI-01 / AI-02 result files are loaded by `Sync AI Data` (§3.2, D-130, D-139).

### 14.9 Not in the file / to confirm with the AI team
| Item | Today |
|---|---|
| Slice index (D-126, replaces D-117) | **written** as the extension key `slice` (0-based) in every region entry; to confirm with the AI team. `slice_index` (files of the D-126 version) is read as an alias (D-133) |
| AI result files `NN-ai01.json` / `NN-ai02.json` read by `Sync AI Data` (D-130, D-134) | `results.pn_results` / `micro_pn_results` (raw, not smoothed), AI value `number_of_pns` / `has_micro_pn`; entries matched to frames by `shot_time` = time folder (their TL3 `time` counts from StartTime); ~~TL3 only~~ TL3 and TL4 (D-143). To confirm: TL4 coordinate space (assumed original 2048 pixels, no offset), formats of the other modules |
| `Auto` / `Manual` of regions | **written** as the extension key `source` (D-131, 2026-11-04); to confirm with the AI team |
| `ai_original`, hidden flag, ~~Correct / Incorrect verdicts (§3.3)~~, Source of AI-03/04 events | not written, session-only |
| Frame locks (§3.3, D-137) | **not** in the fb file: separate app-only file `NN-aiXX-lock.json` (§14.10); nothing to tell the AI team |
| AI-09 grades (`grade`, `ai_grade`) | not written, session-only |
| ~~AI-06, AI-07~~ ~~AI-06~~ | ~~no file (AI-07 has a file since D-214, §14.6d)~~ **[Changed 2026-12-09, D-215]** both have a file |
| AI-06 file shape (D-215) | app-defined: AI-09 layout, snake_case labels, Ring on any label, ICM / TE / Blastocoel also in the AI-09 file; to confirm with the AI team |
| AI-07 file shape (D-214) | the user's reference `results[] = { stage, range { start_frame, end_frame } }` plus the app keys `start_time` / `end_time`; to confirm with the AI team |
| `time` base: insemination (D-119) vs the samples' `time == shot_time` | insemination |
| Extra keys `*_ai_predicted` / `*_annotator` and null final values (D-118) | written |
| `4+` written as `4` (P-38) | `4` |
| Meaning of `dc1` / `dc2` / `rc1` / `rc2`; DC1 + DC2 in one well (D-120) | refused |
| Coordinate space on TL4 (legacy `/2`, investigation F-07) and `image_size` | **Decided (D-129):** original image pixels in the file (session keeps display pixels, converted on write / read); files with the display size (written before D-129) still load |
| Schema rules 7 / 9 require a 14-digit `shot_time` for AI-05 / AI-09, but TL3 time folders have 7 digits | **Decided (D-124):** 7 or 14 digits accepted for AI-05 / AI-09 too, so TL3 dishes are written. To revert: `AiFeedbackSchema::RequiresLongShotTime` |

### 14.10 Frame lock file **[Added 2026-11-04, D-141 – built, app check pending]**
- App-only file (no schema, not for the AI team), **separate from the fb file** (whose format is unchanged): `<DishInfo::mAnnotationFolder>/feedback/NN-aiXX-lock.json`, one per dish + well + module, for **AI-01, AI-02, AI-05, AI-09** only.
- Content: `{ "aiModuleType": "AI_01", "updatedAt": "yyyyMMddHHmmss", "locked_frames": ["<time folder>", …] }`; frames by **time folder name** (TL3 7 digits, TL4 14 digits, as D-134), ascending.
- Written by the autosave of §14.2 (same delay, same `.bak` and temp-file rules of §14.7, unchanged content not rewritten) when a lock changes. When every lock is removed the file is written with an **empty list** (not deleted).
- Read when the well is opened, before the fb file; session locks win. Folders not in the well are skipped (`qWarning`).
- **No lock file** → no frame locked. ~~(data from before D-141): the frames with a `Manual` region in the fb file count as locked~~ (removed by D-142). Nothing is written until the user changes a lock.
- **Unreadable lock file:** toast `Frame lock file not loaded – AI-01: <reason>` once, no frame locked, the file is not overwritten for the session (as P-43).

### 14.11 Well edit lock – one editor per well **[Added 2026-12-10, D-216 – built, app check pending]**

Several PCs work on the same dish folder on the share. Only one PC at a time may change a well; the others see it
**view only**. Technical detail: [architecture 05 §14](2026-11-06-architecture-05-feedback-files.md).

- **Lock file** `<dish folder>/feedback-edit/NN-edit.json` (beside `feedback/`, so Upload Annotation Data does not send
  it): PC name, app user, Windows user, a token per app run, opened and last-refresh time. App-only, no schema.
- **Taken** when a well is selected while the AI Annotation sub-tab is shown. **Released** on well change, dish change,
  leaving the AI Annotation sub-tab or the Feedback tab (not on minimise), app exit, and after **10 min without input**
  (mouse press, key, wheel anywhere in the app). A well whose files could not be written yet keeps its lock until they
  are written.
- **Refreshed** every 30 s. A lock not refreshed for **more than 5 min** counts as expired (crashed PC, lost network).
- **View only** (lock held by another PC, expired, or not checkable): a banner at the top of the AI Annotation page,
  the edit controls (Annotate block, Frame review, Sync AI Data, Evaluation) dimmed, the drawing tool cleared. Every
  data-changing action is refused with a toast naming the holder: drawing, editing, vertex add / delete, label change,
  Delete, paste, Hide / Show, grade, Evaluation, interval / stage edits, AI-08 / AI-10 Save, Sync AI Data, Frame review,
  Undo / Redo. Navigation stays: well / frame / slice / module, timeline, table row select, zoom / pan, copy.
- **Retry** takes the lock if it is free. **Take over** (held or expired) asks first, default No; the other PC becomes
  view only at its next refresh or before its next write, and its changes not yet written are dropped.
- While viewing, the view-only PC re-checks every 30 s: when the holder releases, it takes the lock itself and shows a
  toast; while the lock is still held it re-reads files the holder changed.
- **Reload on take:** when a PC takes the lock and a file of the well differs from what this PC last read or wrote, the
  well is re-read from the files and its undo history is cleared. **Check before write:** every write first checks
  that the lock is still this PC's.
- After the idle release, the next mouse press retakes the lock; if the files changed meanwhile the well is re-read
  and that press is not used.
- Without an annotation folder the lock is not used (nothing can be saved, as before).

| Where | Text (English, `tr()`) |
|---|---|
| Banner, held | `View only – well 03 is being edited on PC-LAB2 (user astec) since 10:15` |
| Banner, expired | `View only – the lock of PC-LAB2 (user astec) expired, last seen 10:15` |
| Banner, not checkable | `View only – the well lock cannot be checked: <error>` |
| Banner, idle | `View only – the lock was released after 10 min without input` |
| Banner buttons | `Retry` · `Take over` (Take over only for held / expired) |
| Refused action | `Well 03 is being edited on PC-LAB2 (user astec) since 10:15 – view only`; not checkable: `Well 03: the well lock cannot be checked – view only` |
| Take over, held | `Take over well 03 from PC-LAB2 (user astec) (active 1 min ago)?` + `Their unsaved changes may be lost.` (Yes / No, default No) |
| Take over, expired | `Take over well 03 from PC-LAB2 (user astec) (last seen 10:15)?` |
| Lock lost | `Well 03 was taken over by PC-LAB3 (user astec) – your last changes were not saved` |
| Lock lost, other well | `Not saved – n file(s): the well is now edited on PC-LAB3` |
| Editable again | `Well 03 is now editable` (+ ` – reloaded, changed on another PC`) |
| Reloaded on select | `Well 03 reloaded – changed on another PC` |

The holder is the PC name plus ` (user <app user>)` when an app user is logged in, or `an unknown PC` for an
unreadable lock file. Times are `HH:mm` today, otherwise `yyyy-MM-dd HH:mm`.

## 15. Culture Environment sub-tab **[Added 2026-11-12, D-176 / D-177 – built, app check pending]**

Purpose: keep the culture environment of each dish next to its feedback data, as context for analysis and AI development. Replaces the temporary form of D-150.

### 15.1 Scope and file
- **One record per dish** (all wells of a dish share it), stored in **one file per incubator**: `<DeviceInfo2::AnnotationFolder>/feedback/culture-env.json`. Format: `specs/schemas/CULTURE_ENV_SCHEMA.md`.
- The dish key is the dish annotation folder relative to the incubator annotation folder (e.g. `20261027120000/DISH3`). If the incubator folder is unknown or the dish is outside it, the form can be filled but **nothing is saved** (info line says so).
- Upload and Sync AI Data do not handle this file (later).

### 15.2 Layout (top → bottom, scrolls when the panel is short; upload bar stays below)
| Block | Rows |
|---|---|
| Info line | `Incubator: <name> · Drawer <n> · Dish: <key>`; `No dish selected` without a dish; a second line when nothing can be saved |
| **Incubator conditions** | `Temperature` `[ ]` `°C`, `CO2` `[ ]` `%`, `O2` `[ ]` `%`; after the unit a tag `Auto` / `Manual`; under each row the log line `Log: mean x · min x · max x · <from> – <to> · n samples`, or `Reading the incubator log…`, or `No incubator log for the culture period – enter the value manually` |
| **Culture medium** | `Product`, `Manufacturer`, `Lot No.`, `Expiry date` (`YYYY-MM-DD`), `Type` (blank / `Single-step` / `Sequential`), `Medium change date` (`YYYY-MM-DD`, enabled only for `Sequential`; its value is dropped otherwise) |
| **Oil** | `Product`, `Lot No.` |
| **Measurements** | `pH`, `Osmolality` `[ ]` `mOsm/kg` |
| **Notes** | multi-line text (≤ 2000 characters) |
| Error line (red) | `Not saved – <reasons>` while an input is out of range |

Text fields ≤ 100 characters (leading / trailing spaces are dropped on save).

### 15.3 Auto values from the incubator log (D-176, D-177)
- Source: `<DeviceInfo2::Folder>/UnitInfo/<serial>/Log/TempLog.lgtm` (temperature of the dish's drawer, `DishInfo::mDishNumber`) and `GasLog.lggs` (CO2, O2 of the incubator), copied to a temp file first, read in a background thread.
- Culture period: dish start time (`StartTimeStr`) → shot time of the **last frame** of the opened well; read again when that frame changes (dish still running).
- Statistics: mean, min, max, first / last sample time, number of samples; samples ≤ 0 are ignored (the incubator writes 0 when it has no reading). The field shows the mean with 1 decimal (`Auto`).
- Typing a value → `Manual` (kept even when the log changes). Clearing the field and leaving it → back to the `Auto` value.
- No log, or no sample in the period → the stored statistics are kept (if any); the field stays as stored / empty for manual input.

### 15.4 Input rules
| Field | Rule (empty is always allowed) |
|---|---|
| Temperature | 0 – 50, ≤ 3 integer digits, 1 decimal |
| CO2, O2 | 0 – 100, 1 decimal |
| pH | 0 – 14, up to 2 decimals |
| Osmolality | whole number 1 – 999 |
| Expiry date, Medium change date | valid date `YYYY-MM-DD` |

Characters that do not fit are refused while typing; an out-of-range value turns the field red and shows the error line; **nothing is saved until every field is valid**.

### 15.5 Saving
- Autosave **1 s after a change** (text fields when the edit ends – Enter / focus leaves; Type and Notes on every change), and at dish change and app exit. **No undo**, no Save button.
- The file is read, only this dish's record is replaced, and the file is written back (temp file + rename, one `.bak`, unchanged content not rewritten) – other dishes, also written by other PCs, are kept. The record's `updatedAt` changes only when its content changes.
- Opening a dish **never creates** a record; it is created on the first user change. A dish that already has a record gets its log statistics updated automatically.
- Unreadable file (bad JSON, other type / version) → toast `Culture Environment: <file> cannot be read (<reason>) – changes are not saved` once, the info line says the same, the file is never overwritten for that dish. Write error → toast `Culture Environment not saved – <reason>`.
- Shortcuts of the AI Annotation tab (`Ctrl+Z` / `Ctrl+Y` / `Ctrl+C` / `Ctrl+V` / `Delete` / `N`) do nothing while the focus is in this sub-tab.

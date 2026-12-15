<document name="01-ve-chinh-sua.md">
[§AI01VE.0-p1] > **Tách từ** `2026-10-26-ai-annotation-feedback.md` (giữ nguyên nội dung và số mục gốc).
> **Phạm vi:** Spec AI01-VE: công cụ vẽ, ràng buộc và hành vi tạo / sửa / xóa region của AI-01 PN; màu nhãn PN; mô hình dữ liệu nhóm A.

### 3.5 Label colours
Each label has a **base colour** (region fill/stroke, timeline dot, unpressed button) and a **text colour** (darker; used for text in tables and badges).

[§AI01VE.3.5-p1] | Module | Label | Base | Text |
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

[§AI01VE.3.5-p2] Keep one central palette used by image, buttons, table text and timeline so they cannot drift. (Pressed grade buttons use neutral `#455A64`.) **[Superseded for AI-09 by D-03: pressed = washed item colour.]**
**AI-06 colour use [Added 2026-10-28, D-104]:** the Annotation item chips use the label's **text** colour (screenshot; white text on the base `#FDD835` would be unreadable); region fill / stroke, swatches and timeline cells use the base colour. AI-01 / 02 / 05 chips keep the base colour.
**AI-07 colour use [Added 2026-10-28, D-107]:** stage buttons, recorded captions, timeline ticks and legend bars use the group **text** colour (screenshot); the table Stage cell uses a 4 × 14 px bar in the **base** colour + the name in the text colour.
**AI-09 colour use (from the screenshot, P-16):** region fill/stroke and swatches use the **base** colour; item chips, grade buttons, timeline cells and the legend swatch use the **text** colour (the screenshot draws the ICM buttons in `#C62828`, the Blastocoel buttons in `#006D77`).

## 5. Group A – Regions: AI-01, AI-02, AI-05, AI-06

### 5.1 Components and labels per module

[§AI01VE.5.1-p1] | Module | Components (toggle, exclusive) | Annotation items (toggle, exclusive) |
|---|---|---|
| AI-01 PN | `Polygon`, `Key Point` | `PN` |
| AI-02 microPN | `Polygon`, `Keypoint` | `microPN` |
| AI-05 Cell | `Polygon`, `Key Point` (`Points` removed 2026-10-27, see DECISIONS.md D-12) | `Cell` |
| AI-06 ESS | `Polygon`, `Key Point`, `Ring` | Zona Pellucida, Whole embryo, Blastocoel, ICM, TE, Blastomere boundary, Fragment, Perivitelline Space, Hatching opening |

[§AI01VE.5.1-p2] - **[Changed 2026-10-27, see DECISIONS.md D-20/D-21]** Components are an exclusive group with **at most one** selected; clicking the selected component again deselects it. Annotation items follow the same rule (single-label modules: the one chip toggles on/off). Nothing is selected when a module opens. **Drawing starts only when both a component and a label are selected**; otherwise the image does not start a shape and shows the hint `Select a component and a label`. With both selected, hold **Space** and drag to pan (§10, D-209).
  ~~Exactly one component and one label are always selected. Single-label modules show the label chip permanently pressed.~~
- Annotate block header: title `Annotate` ~~with Copy and Download icon buttons top-right~~ **[Changed 2026-11-05, D-149: the Copy / Download icons are removed]**. Rows: `Components` / `Annotation items` as label + button row. AI-06 label chips wrap over several lines (flex wrap, gap 6–8 px) and each has its own colour (§3.5); default selection ICM.

### 5.2 Meaning of tools
| Tool | How | Stored result |
|---|---|---|
| **Polygon** | Click vertices; finish with double-click, Enter, or click first vertex | Polygon |
| **Key Point** | Place key points; app builds the outline | Polygon |
| **Points** (AI-05) | Place boundary points; app joins them | Polygon |
| **Ring** (AI-06, AI-09) | Click the outer contour's vertices, close it; the tool switches to the inner contour; click its vertices, close it. Full flow: §5.7 | Area between them (outer − inner, `OddEvenFill`) |

[§AI01VE.5.2-p1] Key Point / Points are **only drawing methods**; data is always a polygon. The tool used is never stored or displayed.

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

[§AI01VE.5.4-p1] **Edit**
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

[§AI01VE.5.4-p2] **Hide / show**: eye icon on the row. **Remove**: select + `Delete`, or bin icon, with Undo toast.

[§AI01VE.5.4-p3] **Delete key [Added 2026-10-27, D-85] – shared by every region module (AI-01, AI-02, AI-05, AI-06, AI-09)**
- `Delete` removes the **selected region** (`SelectedRegion`: row click, double-click / edit mode, paste, image click once built) of the current module – exactly like the bin on its row: **one undo step** (`AiRemoveRegionCommand`), toast `Region removed` with Undo.
- Works whether or not the region is on the displayed frame + slice, and also when it is hidden (the row is still selected). Nothing selected → nothing happens, silently (as D-42).
- A region in edit mode is removed too; edit mode and the selection end.
- Ignored while a shape is being drawn (unfinished Key Point / Polygon circle / Ring), while an edit drag is pressed or in progress, and while a timeline drag is in progress.
- Only on the Feedback tab, only in modules whose drawing is enabled; it never fires while typing in a text field (text fields claim `Delete` through `ShortcutOverride`, the same mechanism as Ctrl+C / Ctrl+V, D-35).
- AI-09: if the removed region was the last one of its group, the group and its grade are removed in the **same** undo step; Undo brings back the region and the grade (D-81).

### 5.6 Data model
```text
Region {
  id, module (AI01|AI02|AI05|AI06), label,
  frame_time, frame_index, slice, slice_offset(µm),
  outer: Polygon, inner: Polygon|null (Ring only),
  source (Auto|Manual), hidden, ai_original: Region|null
}
```
</document>

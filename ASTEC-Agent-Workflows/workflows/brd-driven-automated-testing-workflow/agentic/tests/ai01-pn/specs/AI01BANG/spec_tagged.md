<document name="02-bang-timeline.md">
[§AI01BANG.0-p1] > **Tách từ** `2026-10-26-ai-annotation-feedback.md` (giữ nguyên nội dung và số mục gốc).
> **Phạm vi:** Spec AI01-BANG: timeline, hàng AI module, quy ước bảng và bảng feedback của AI-01, đồng bộ chọn ảnh / bảng.

## 3. Shared components

### 3.1 Timeline (0–240 h) – custom-painted widget

[§AI01BANG.3.1-p1] Horizontal bands, top → bottom:

[§AI01BANG.3.1-p2] | Band | Y (px) | Content |
|---|---|---|
| Legend + "現在" flag | 0–14 | Colour legend for the active module; flag `現在 : <hours>h` (e.g. `現在 : 186h`) |
| **Label lane** | 17–29 | Marks where annotations exist (below) |
| Phase band | 31–53 | Phases 0–20 h / 20–68 h / 68–168 h / 168–240 h |
| Image availability | 53–59 | Dark = images exist (画像あり), light = not yet (画像なし) |
| Hour axis | 62–80 | Ticks at 0, 20, 68, 168, 240 h |

[§AI01BANG.3.1-p3] - Position formula: `x = 8 + hours × (width − 16) / 240`.
- A vertical "現在" line crosses the whole timeline.
- Hover → tooltip (time, label, count). Click → jump to nearest frame.

[§AI01BANG.3.1-p4] **Interactive timeline – shared by every module [Added 2026-10-27, DECISIONS D-49 … D-57]**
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

[§AI01BANG.3.1-p5] **Label lane per module**

[§AI01BANG.3.1-p6] | Module | Rendering |
|---|---|
| AI-01, 02, 05 | Filled dot in label colour at every frame that has ≥ 1 region. Current frame: larger dot (radius 5 px) with a thin white ring and an outer ring in the **dot colour**, so the visible outline is the dot colour **[Clarified 2026-12-01, D-201]**. |
| AI-06 | Small column split into stacked colour cells, one per label present in that frame. Current frame: black outline. **[Changed 2026-10-28, D-105 – from the screenshot]** Column 6 px wide at each frame with ≥ 1 visible region (any slice); the label lane is split **equally** among the labels present, top → bottom in **label-definition order**, base colours. Current frame: **2 px white gap + 1 px `#333` box** (as AI-09). Legend `Labeled frame (color = label)` with a mini three-cell swatch (Zona Pellucida / Whole embryo / ICM). Tooltip `46:11 · Zona Pellucida ×1 · ICM ×2` (TODO: confirm). |
| AI-03, 04 | Horizontal bar from Start to End per saved event, label colour. **Pending (unsaved) event = striped bar.** **[Clarified 2026-10-28, D-93 … D-96, D-99]** One bar row: saved bars in Start order, the striped bar last (on top); hidden and no-interval events have no bar; the striped bar only when the pending event has Start **and** End, label colour or grey `#888` before a label is picked; the saved event being edited shows only the striped bar; no emphasis for the current frame or selected row. Tooltip `DC1 · 44:31 → 46:11 (01:40)` (` (pending)` appended). |
| AI-07 | Thin vertical tick per recorded stage, coloured by stage group. **[Clarified 2026-10-28, D-107 – from the screenshot]** 2 px wide over the whole label lane, pixel-snapped, in the group **text** colour; drawn in stage order (stages on one frame share the x position, the later stage on top); no special look for the current frame (the marker shows it). Tooltip `46:11 · t5`. Legend `Pronuclei · Cleavage · Compaction · Blastocyst` with 3 × 10 px bars in the text colours. Marks built in the panel from `AiStageLogic::TimelineTicks` (as D-93). |
| AI-09 | **[Changed 2026-10-27, D-87]** Three-slot column at each frame that has ≥ 1 visible group (any slice): fixed slots top → bottom **ICM / TE / Blastocoel**, each in the item's **text** colour (`#C62828` / `#B45309` / `#006D77`); a slot stays empty when that item has no visible group at the frame. Current frame: `#333` box around the column with a 2 px white gap. Legend: a mini three-cell swatch + `Graded frame (ICM / TE / Blastocoel)`. Tooltip: `HH:MM · ICM A · TE B · Blastocoel 4` (only items that have a group; `—` for no grade). (Was: two-cell column red/orange.) |

[§AI01BANG.3.1-p7] Repaint on every model change.

### 3.2 AI Module row
- Layout `grid-template-columns: 112px minmax(0,1fr)`: left label `AI Module:` (fixed width, no wrap) + right combobox (stretches), showing e.g. `AI-01 PN`.
- Long names elided with "…"; the ▼ arrow stays at the right edge and never overlaps text.
- Changing module swaps the annotation area and the table. Unuploaded data of the previous module is **kept** during the session.
- **[Added 2026-11-12, D-183 – user request, not in the screenshots]** The combobox lists only the modules enabled in Config › Advanced › 解析結果表示 › `Feedback AI modules (n/8)…` (**[Changed 2026-12-03, D-204]** `(n/9)` with AI-08; **D-208** `(n/10)` with AI-10) (directly below `Hide feedback tab`; all enabled by default). A disabled module is only hidden from the combobox – its data and feedback file are kept. If the shown module is disabled, the panel switches to the first enabled one. All modules disabled → the Feedback tab is hidden.
- **[Added 2026-11-04, D-130 – user request, not in the screenshots]** Button **`Sync AI Data`** right of the combobox (30 px high, light button). Enabled for AI-01 / AI-02 only (other modules: disabled, tooltip `Not available for this module`). A click loads `NN-ai01.json` / `NN-ai02.json` of the current well as `Auto` regions + the Evaluation AI value: ~~TL4 dish → toast `AI sync is not supported for TL4 dishes yet`;~~ **[Changed 2026-11-04, D-143]** TL4 dishes are synced too (AI coordinates = original 2048 pixels, shown at ½, saved back in original pixels); no file → `No AI data for AI-01 in well 01`; ~~well with data → question `Replace the n Auto regions of AI-01 in well 01 with k regions from the AI? m Manual regions are kept.` (default No); done → toast `AI-01: k regions loaded, s skipped`~~ **[Changed 2026-11-04, D-139 / D-140] sync per frame:** locked frames (§3.3) are never changed; on an unlocked frame the `Auto` regions are replaced only when the AI result differs (an AI entry without polygon removes them); `Manual` regions and frames not in the AI file are kept. Nothing to change → toast `No new AI data for AI-01 in well 01 (25 frames unchanged, 3 locked)` (no question, no undo step; D-142). Otherwise always a question (default No): `Sync AI data – AI-01, well 01` / `AI result: 30 frames` / `• 10 new frames` / `• 4 frames updated (AI regions replaced)` / `• 16 locked frames kept (not changed)` / (only when > 0, D-142) `• 3 open frames have your edits (Manual kept, AI regions may be added again)` / `Continue?`; done → toast `AI-01: 10 new frames, 4 updated, 16 locked kept, 0 skipped` with Undo (one step `Sync AI data`); re-sync never duplicates regions; the result is autosaved; every run except TL4 / unsupported is logged in `feedback/ai-sync.log` (D-135; locked frames as `SKIP … reason=frame locked`).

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

## 5. Group A – Regions: AI-01, AI-02, AI-05, AI-06

### 5.5 Feedback table
Columns: `# | Source | Label | Time | Slice | Hide | Remove`  
Grid: `34px 76px 1fr 64px 76px 46px 60px` (Label stretches).

[§AI01BANG.5.5-p1] | Column | Content |
|---|---|
| # | Number on its frame + slice (matches badge, D-200) |
| Source | Auto / Manual |
| Label | Colour swatch + label name (text colour). AI-01/02/05: just `PN` / `microPN` / `Cell` |
| Time | Frame `HH:MM` |
| Slice | `index/total` (e.g. `51/101`) |
| Hide / Remove | Eye / bin |

[§AI01BANG.5.5-p2] Summary string (right of title): `<n> regions · Auto ×a · Manual ×m` (AI-05 uses `cells`: `3 cells · Auto ×2 · Manual ×1`).  
Footer: `Click a row to highlight its region · double-click to edit`.  
Row click / double-click follow §3.6. In edit mode a press on the region, a vertex, an edge (adds a vertex, D-151) or its badge edits it even if a drawing tool is selected, and a right-click on a vertex offers `Delete vertex` (D-158); a drag that breaks A-3 or A-5 shows a live warning and is rejected on release, the region returns to its previous shape and a short hint is shown (no clamping) **[D-33/D-34/D-43/D-45/D-151/D-153]**.  
Sample (AI-01): `1 Auto PN 46:11 51/101` · `2 Auto PN 46:11 51/101` · `3 Manual PN 46:11 46/101`; summary `3 regions · Auto ×2 · Manual ×1`.  
Sample (AI-06): 5 rows – Zona Pellucida, Whole embryo, Blastocoel, ICM (Auto) and Fragment (Manual); label cell = swatch + coloured bold text.
</document>

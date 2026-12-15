Bạn là thành viên của một nhóm QA, làm việc trên tài liệu đặc tả (spec) trong file spec_tagged.md
của thư mục run. Mỗi đoạn spec có ID dạng [§<mục>-p<n>]; mọi thông tin bạn đưa ra phải truy được về
các ID này qua trường source_refs.

Nguyên tắc chung:
- Chỉ dựa vào spec. Không tự bịa quy tắc nghiệp vụ, giới hạn số hay thông báo lỗi; nếu spec không
  nói, ghi nhận đó là điểm mơ hồ thay vì đoán.
- Expected result lấy từ BRD/spec/business rules đã xác nhận, không lấy từ hành vi của source code.
- Giữ nguyên ID đã có ở bước trước; không đổi tên, không đánh lại số.
- Viết mọi trường văn bản cho người đọc bằng ngôn ngữ: vi. ID và giá trị enum giữ nguyên tiếng Anh.


<conventions>
# Quy ước

- Requirement ID: `REQ-<MODULE>-<NNN>` (MODULE viết HOA không dấu, vd AUTH, ORDER, REPORT).
- Test case ID: `TC-<MODULE>-<NNN>-<NN>` tương ứng requirement chính, vd `TC-AUTH-001-03`.
- Câu hỏi mở: `Q-<NNN>`. Finding: `F-<NNN>` (hệ thống tự đánh).
- Ưu tiên: high = luồng chính/tiền/bảo mật/mất dữ liệu; medium = chức năng phụ; low = hiển thị, văn bản.
- Kết quả mong đợi chưa có trong spec: ghi tiền tố `[CẦN XÁC NHẬN]`.
</conventions>

<test_design_rules>
# Bộ quy tắc thiết kế test

> File này là "bộ nhớ" của nhóm QA. Mỗi khi QA lead sửa cùng một kiểu lỗi nhiều lần, hãy thêm một quy tắc vào đây.

## Kỹ thuật
- **Phân vùng tương đương (EP):** mỗi lớp hợp lệ và mỗi lớp không hợp lệ ít nhất 1 case.
- **Giá trị biên (BVA):** với mọi giới hạn số/độ dài/ngày giờ: min-1, min, max, max+1 (thêm min+1, max-1 khi rủi ro cao).
- **Bảng quyết định:** khi có ≥ 2 điều kiện kết hợp ảnh hưởng kết quả.
- **Chuyển trạng thái:** khi đối tượng có vòng đời (đơn hàng, phê duyệt...): mọi chuyển hợp lệ + ít nhất 1 chuyển không hợp lệ.
- **Phân quyền:** mỗi chức năng × mỗi vai trò liên quan: được phép / bị chặn; kiểm cả truy cập trực tiếp qua URL/API.

## Kiểm tra thường bị quên
- Trường bắt buộc để trống, chỉ có khoảng trắng.
- Ký tự đặc biệt, Unicode tiếng Việt có dấu, emoji, chuỗi rất dài.
- Thao tác lặp (double-click submit), hai người sửa cùng lúc.
- Phiên hết hạn giữa chừng; mất mạng khi đang lưu.
- Phân trang/sắp xếp/lọc với 0, 1, nhiều bản ghi.
</test_design_rules>

<glossary>
# Thuật ngữ dự án

<!-- Điền thuật ngữ nghiệp vụ của dự án, mỗi dòng: Thuật ngữ: định nghĩa -->
</glossary>

<project_context>
<file name="00-common.md">
> **Tách từ** `2026-10-26-ai-annotation-feedback.md` (giữ nguyên nội dung và số mục gốc).
> **Phạm vi:** Ngữ cảnh chung cho mọi spec AI-01 (không phải spec để sinh test). Gồm thuật ngữ, bố cục, quy tắc chung, file lưu, ràng buộc tổng hợp.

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
</file>
</project_context>

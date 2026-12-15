<document name="03-evaluation-luu-khoa.md">
[§AI01EVAL.0-p1] > **Tách từ** `2026-10-26-ai-annotation-feedback.md` (giữ nguyên nội dung và số mục gốc).
> **Phạm vi:** Spec AI01-EVAL: frame review, panel Evaluation của AI-01, file lưu và reload, khóa frame và khóa well, câu hỏi cần xác nhận với đội AI.

## 3. Shared components

### 3.3 Frame review row (was: Feedback row Correct / Incorrect) **[Changed 2026-11-04, D-137 … D-141 – built, app check pending]**
- **Why:** AI results arrive in parts (e.g. first 10 frames, later 30) and can differ for the same frame between runs. A frame the annotator has reviewed is **locked**; `Sync AI Data` (§3.2) never changes a locked frame. A locked frame counts as correct.
- Title **`Frame review`** + **one** toggle button (`UiToggleButton`, 124 × 28 px, 15 px text, colour `#546E7A`): **`Open`** + open-padlock icon (not locked) / **`Locked`** + closed-padlock icon (locked, pressed look §3.4). Pressing toggles the lock of the **current frame** (all slices) of the current well + module; undoable (`Lock frame` / `Unlock frame`). Disabled while no frame is shown. Tooltips `Open: Sync AI Data may replace the AI regions of this frame. Click to lock.` / `Locked: Sync AI Data does not change this frame. Click to unlock.`
- ~~**Auto-lock:** adding, editing (vertices, move, Move to) or removing a region, setting an AI-09 grade, removing an AI-09 group locks the frame in the same undo step (undo returns the frame to its previous state).~~ **[Changed 2026-11-04, D-142]** **Only the button locks / unlocks.** Editing, adding, removing regions, AI-09 grades / Move to / remove group, opening / viewing / selecting a frame, **Hide** and `Sync AI Data` never lock. Lock the frames you have reviewed before syncing: on an open frame whose AI result changed, sync replaces its `Auto` regions and keeps `Manual` ones (an edited Auto region gets its AI copy again, a removed one can come back); the confirmation warns about such frames.
- Shown on **AI-01, AI-02, AI-05, AI-09** only (row and separator hidden on AI-03 / 04 / 06 / 07: intervals and stage marks are not per frame; AI-06 has no AI result to sync, so no lock is needed). Saved in a separate file (§14.10).
- ~~Label `Feedback` + two buttons: **Correct** (green `#3CCF4E`) and **Incorrect** (red `#E8211F`). Row height 55 px, buttons 28 px high. Identical layout on all modules (match AI-01).
- Mutually exclusive toggles (pressing the active one clears the verdict). Stored value `None | Correct | Incorrect`.
- Meaning: overall verdict on the AI result of the module at the current frame (scope is open issue §13-5).~~ (Correct / Incorrect removed from the UI, D-138; hidden before by D-127.)

### 3.8 Evaluation panel (AI-01, AI-02) **[Added 2026-10-29, D-111; redesigned 2026-10-29, D-114 – built, app check pending]**
Shows the AI's **overall prediction** for the well and lets the annotator set their own value when the AI is wrong. Only on AI-01 and AI-02; other modules show nothing in its place. **Replaces** the earlier designs (4 cards PN | DC | Micro PN | RC with Correct / Incorrect, notices and a correction form – D-111 / D-112): none of them is built. Nothing else from the old Evaluation area (Blastocyst score, Analysis, Treatment …). Not related to the hidden legacy Evaluation panel `wdgAdoption` / `widget_lw_score` (D-11). ~~The **Feedback row (§3.3, Correct / Incorrect at the top) is unchanged**.~~ (§3.3 is now the Frame review row, D-138.)
Screenshots: `2026-10-26-ai-annotation-feedback/screens/Well View – AI-01 PN.png`, `2026-10-26-ai-annotation-feedback/screens/Well View – AI-02 microPN.png` (updated 2026-10-29).

[§AI01EVAL.3.8-p1] **Position.** Directly below the Feedback table, above the Upload buttons (§2.2 item 6a), inside the scrolling part of the page.

[§AI01EVAL.3.8-p2] **Container.** Rounded border (≈ 8 px radius), background `#f0f0f0`, title `Evaluation` centred at the top (≈ 21 px bold).

[§AI01EVAL.3.8-p3] **One row, left → right:**

[§AI01EVAL.3.8-p4] | # | Element | AI-01 | AI-02 |
|---|---|---|---|
| 1 | Card **AI value** (read-only), caption `AI Predicted` under the card | value = PN count, name `PN` | value = `True` / `False`, name `Micro PN` |
| 2 | Card **annotator value**, caption `Annotator` under the card | default `None` | default `None` |
| 3 | Label + dropdown, hint `Only if AI is wrong` under it | `Set PN`: `None`, `0`, `1`, `2`, `3`, `4+` | `Set Micro PN`: `None`, `True`, `False` |

[§AI01EVAL.3.8-p5] - Card: white, 8 px radius, light shadow, ≈ 100 × 90 px; value centred, name bold at the bottom (≈ 15 px). A click on a card does nothing.
- Values: PN ≈ 26 px bold green `#2E9E4F` underlined; `True` green `#2E9E4F`, `False` red `#C62828`, ≈ 19 px bold; `None` ≈ 16 px grey `#888`. On the annotator card the PN value `4` reads `4+`.
- Dropdown: shows `Select value...` (grey) while the annotator value is None, otherwise the chosen value.

[§AI01EVAL.3.8-p6] **Behaviour.**
- Choosing a value in the dropdown shows it on card 2; choosing `None` clears card 2 (back to `None`, dropdown back to `Select value...`).
- **Corrected:** when card 2 has a value that differs from the AI value, card 2 gets a 2 px **orange** border `#F28C28`. For PN, `4+` equals any AI count ≥ 4; a value set while the AI has no value counts as different. Choosing the AI's own value is allowed (no orange border).
- The AI value never changes. The annotator value is stored separately, per dish + well + module (D-48).
- Every change is **one undo step** on the (dish, well, module) stack (`Set PN` / `Set Micro PN`); choosing the current value again adds nothing. No toast. Undo / redo update the cards and the dropdown.
- **Upload Annotation Data** carries the annotator value: the module's embryo-level value (`number_of_pns` AI-01, `has_micro_pn` AI-02, `2026-10-26-ai-annotation-feedback/schemas/FEEDBACK_SCHEMA.md`) = annotator value if set, otherwise the AI value; `4+` → `4`. ~~Upload itself is not built yet (D-113), so only the value is prepared.~~ **[2026-11-17, D-190]** The value reaches the upload through the feedback file (§14), which Upload Annotation Data sends as part of the `feedback/` folder.
- **Storage [Added 2026-11-02, D-118 – planned, not built].** Both values are kept per embryo (dish + well + module): `number_of_pns` = { `ai_predicted`: int or null, `annotator`: int or null } (AI-01) and `has_micro_pn` = { `ai_predicted`: bool or null, `annotator`: bool or null } (AI-02); null = not set. Setting the annotator value never overwrites `ai_predicted`, so AI and annotator can be compared later. **Final value** = `annotator` if set, otherwise `ai_predicted` (may be null). The final value and both raw values are written to the AI-01 / AI-02 feedback file (§14.4) and read back on reload. ~~While the AI values are sample data (Q-6), `ai_predicted` is written as **null** (the sample is never saved).~~ **[Changed 2026-11-04, D-136]** `ai_predicted` = the AI value of the well (from `Sync AI Data` or read back from the feedback file), null when there is none.

[§AI01EVAL.3.8-p7] ~~Sample AI values until Auto (AI) loading exists (Q-6, the same for every well): AI-01 → `PN 2`, AI-02 → `Micro PN True`.~~ **[Changed 2026-11-04, D-136]** No sample values: the AI card shows the well's AI value (`results.number_of_pns` / `results.has_micro_pn` of `NN-ai01.json` / `NN-ai02.json` via `Sync AI Data`, or `*_ai_predicted` of the feedback file), `None` when there is none. Strings English in `tr()` (D-15).

[§AI01EVAL.3.8-p8] ---

## 14. Feedback files (save / reload) **[Added 2026-11-02, D-115 … D-122, P-39 … P-45 – built (F1 … F8), app check pending]**

[§AI01EVAL.14-p1] The **file format** is defined by the AI team in `2026-10-26-ai-annotation-feedback/schemas/FEEDBACK_SCHEMA.md` and the sample files `schemas/sample-ai0x-fb.json`. This section says **how the app fills and reads it**. Where the app deviates from or extends the format, it is marked and listed in §14.9. DECISIONS wins over this section.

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

[§AI01EVAL.14.4-p1] No regions at all (after the user removed them) → `annotations: []` = no object in any frame.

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

[§AI01EVAL.14.11-p1] Several PCs work on the same dish folder on the share. Only one PC at a time may change a well; the others see it
**view only**. Technical detail: [architecture 05 §14](2026-11-06-architecture-05-feedback-files.md).

[§AI01EVAL.14.11-p2] - **Lock file** `<dish folder>/feedback-edit/NN-edit.json` (beside `feedback/`, so Upload Annotation Data does not send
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

[§AI01EVAL.14.11-p3] | Where | Text (English, `tr()`) |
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

[§AI01EVAL.14.11-p4] The holder is the PC name plus ` (user <app user>)` when an app user is logged in, or `an unknown PC` for an
unreadable lock file. Times are `HH:mm` today, otherwise `yyyy-MM-dd HH:mm`.
</document>

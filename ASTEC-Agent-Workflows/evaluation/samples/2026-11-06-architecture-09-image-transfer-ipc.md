# 09 Image transfer trigger (Viewer → AstecImageTransfer)

> **Status:** IMPLEMENTED — app check pending · **Created:** 2026-11-06
> **Related spec:** [2026-10-26-ai-annotation-feedback](2026-10-26-ai-annotation-feedback.md) · **Index:** [2026-11-06-architecture-00-index](2026-11-06-architecture-00-index.md)
> **Migrated from:** `docs/feedback/specs/architecture/09-image-transfer-ipc.md` (HSIW migration 2026-11-17, D-187)

| | |
|---|---|
| Doc | 09 – IPC contracts with AstecImageTransfer and the Viewer side of `Upload Images Data` (§1, §2) and `Upload Annotation Data` (§3, §4, added 2026-11-17) |
| Code state | working tree 2026-11-17 (`Model/imagetransfertrigger.*`, `AiFeedbackStore::HasFeedbackFiles`, `UiAiUploadBar::SetImagesBusy` / `SetAnnotationBusy`, `UiAiAnnotationPanel` constructor, `S3Common::StartImageTransfer`) |
| Status | Images: implemented, unit-tested, **app check pending** (checklist `Common` CM-52 … CM-55, CM-66 … CM-69; task file `../plans/2026-11-12-image-upload.md`). Annotation (§3, §4): implemented 2026-11-17, unit-tested, **app check pending** (CM-26, CM-70 … CM-76; task file `../plans/2026-11-17-annotation-upload.md`) |
| Related docs | [04 Panel UI](2026-11-06-architecture-04-panel-ui.md) (Upload bar, toast), [05 Feedback files](2026-11-06-architecture-05-feedback-files.md) (the files in `feedback/`) |
| Spec / decisions | [spec §3.7](2026-10-26-ai-annotation-feedback.md); [DECISIONS](../DECISIONS.md) D-181, D-182, D-186, D-190, D-191 (D-113, D-09) |

## Summary

`Upload Images Data` asks AstecImageTransfer to put the images of the dish open in Well View on the central share. The Viewer only sends the dish id over a local named pipe; Transfer finds the image folder, compresses, sends, and skips what it has already sent. The Viewer knows nothing about the share.

`Upload Annotation Data` (D-190, D-191) does the same for the dish's `feedback/` folder over a **second, independent pipe**: same message, separate job in Transfer.

## 1. Contract v1 (from the Transfer team, 2026-11-12)

This section is the master copy of the contract on the Viewer side (D-182). Changes need the agreement of both teams and a new D-entry.

| Item | Value |
|---|---|
| Direction | **One way**: Viewer → Transfer. Viewer is the client, Transfer the server |
| Channel | Windows named pipe via `QLocalSocket`; server name `AstecImageTransfer.Feedback` (pipe `\\.\pipe\AstecImageTransfer.Feedback`) |
| When | Whenever the images of one dish must go to the share |
| One connection | Exactly **one** message; a new connection per trigger |
| Message | One UTF-8 JSON line ending in `\n`: `{"version":1,"dishId":123}` |
| `version` | Integer, currently `1`. Any other value ⇒ Transfer drops the message |
| `dishId` | Positive integer = `dishTBL.id` in the Viewer DB |
| Limits | Line ≤ 4096 bytes; the whole line must be sent within **3 s** of connecting |
| Duplicates | Allowed. Transfer merges per dish and never resends images already sent |
| Reply | Transfer writes one line `{"status":"accepted"}` / `"invalid"` / `"disabled"` and closes. **The Viewer does not have to read it** |
| Reply meaning | `accepted`: in the durable queue; Transfer sends it even when busy / paused or after a restart. `invalid`: bad message, unknown dish or dish without an image folder. `disabled`: feedback not configured on this PC, Transfer is quitting, or Transfer could not write its queue (the trigger is not queued; send again later) |
| Transfer not running | `connectToServer` fails (`ServerNotFoundError`). The trigger is **lost**; the Viewer should log a warning. Whether Transfer runs can be checked with `QSharedMemory("ANALYZER_TRANSFER_KEY").attach()` |
| Calling thread | Do not block the UI for long: total wait ≤ ~2 s, or asynchronous |

Reference sample (Qt 5, synchronous):

```cpp
QLocalSocket socket;
socket.connectToServer(QStringLiteral("AstecImageTransfer.Feedback"));
if (!socket.waitForConnected(1000))
{
    // Transfer not running: log a warning
    return;
}
const QByteArray line = QJsonDocument(QJsonObject{
        {QStringLiteral("version"), 1},
        {QStringLiteral("dishId"), dishId}}).toJson(QJsonDocument::Compact) + '\n';
socket.write(line);
socket.waitForBytesWritten(1000);   // required before disconnecting, or the message can be lost
socket.disconnectFromServer();
```

**Changing the contract:** raise `version` only for a breaking change; an added optional field keeps `version`.

## 2. Viewer side (D-181)

| Item | Viewer behaviour |
|---|---|
| Trigger | Click on **Upload Images Data** (bottom bar of the Feedback tab, every module). ~~Upload Annotation Data keeps no action (D-113)~~ Upload Annotation Data: §4 (D-190) |
| `dishId` | `dishTBL.id` (Viewer DB) of the dish open in Well View, taken from `WellModel::ChangedDish` (`DishInfo::dbId`). No extra fields. `dbId ≤ 0` → nothing sent, `qWarning` |
| Validation | None (the §9 rules of spec §3.7 are about annotation data) |
| Sending | Asynchronous (`QLocalSocket` signals + timer): connect ≤ 1 s, write ≤ 1 s, then disconnect; total ≤ 2 s, UI not blocked. The button is disabled while sending |
| Reply | Not read |
| Result | Text toast without Undo: sent → `Upload request sent to Image Transfer`; connect or write failure → `Images not sent – Astec Image Transfer is not running`; the socket error goes to `qWarning` |
| Transfer not running | **D-186** (supersedes "notify only"): checked before sending with `S3Common::CheckImageTransferIsRunning()` (shared memory `ANALYZER_TRANSFER_KEY`). Not running → `S3Common::StartImageTransfer()` (existing Japanese question / result dialogs, `..\image transfer\start.bat`). No or start failure → nothing sent, no toast. Started → send with retry: attempt = connect ≤ 1 s + write ≤ 1 s, pause 1 s, up to 15 s in total, button disabled; then the toasts above. Running but the send fails → `not sent` toast, no prompt. No local queue |

Code: `ImageTransferTrigger` (`Model/imagetransfertrigger.*`) does the socket work and emits `Finished(sent, error)` once; `Send(dishId, retryForMs)` retries a failed attempt after `RetryPauseMs` (1 s) while the next attempt starts within `retryForMs` (D-186; busy during the pause). The panel constructor (`UiAiAnnotationPanel`) connects `UiAiUploadBar::UploadImagesClicked` to it, takes the dish from `AiAnnotationModel::DishId()`, checks `S3Common::CheckImageTransferIsRunning()` (not running → `S3Common::StartImageTransfer()`; false → return, true → `retryForMs` = 15000, else 0), disables the button with `UiAiUploadBar::SetImagesBusy(true)` **before** `Send` (on Windows `connectToServer` can emit `connected` / `error` synchronously, so `Finished` may arrive inside `Send`) and shows the toast. Tests: `imageTransferMessageFormat`, `imageTransferSendToServer` (own `QLocalServer`), `imageTransferServerNotRunning`, `imageTransferRetryUntilServerStarts`, `imageTransferRetryGivesUp`, `widgetUploadBar`. The start prompt (`S3Common`) is checked only in the app (CM-53, CM-66 … CM-69).

Qt 5 notes for the implementation:
- On Windows `waitForBytesWritten` / `bytesWritten` can report nothing pending when the pipe already took the data; that is not a failure.
- The `QLocalSocket` destructor calls `abort()`, which can drop unsent data: disconnect only after the line was written.
- `QJsonObject{ {…}, {…} }` is fine (Qt ≥ 5.4, not a range-for, so not trap BUG-012).

## 3. Contract v1 – feedback folder (from the Transfer team, 2026-11-17)

Master copy on the Viewer side (D-191). Transfer side: its `docs/SPEC.md` §5, §6.2, §7.1, §7.3 and `docs/DECISIONS.md` D27, D28. The image pipe of §1 is **unchanged**; this is a separate channel and a separate job, and the Viewer may use either pipe or both.

| Item | Value |
|---|---|
| Direction | **One way**: Viewer → Transfer. Viewer is the client |
| Channel | Named pipe, server name `AstecImageTransfer.FeedbackFile` (pipe `\\.\pipe\AstecImageTransfer.FeedbackFile`) |
| One connection | Exactly **one** message; a new connection per trigger |
| Message | One UTF-8 JSON line ending in `\n`: `{"version":1,"dishId":123}` |
| `version` | Integer, currently `1`. Any other value ⇒ Transfer drops the message |
| `dishId` | Positive integer = `dishTBL.id` in the Viewer DB |
| Limits | Line ≤ 4096 bytes; the whole line must be sent within **3 s** of connecting |
| When | After the Viewer has **finished writing** every feedback file of the dish |
| Duplicates | Allowed. Transfer merges per dish and does not send again when the content of `feedback/` is unchanged since the last successful send |
| Reply | One line `{"status":"accepted"}` / `"invalid"` / `"disabled"`, then close. **The Viewer does not have to read it** |
| Transfer not running | `connectToServer` fails (`ServerNotFoundError`); the trigger is **lost**, the Viewer should log a warning. Check with `QSharedMemory("ANALYZER_TRANSFER_KEY").attach()` |
| Calling thread | Do not block the UI for long: total wait ≤ ~2 s, or asynchronous |

| `status` | Meaning | Viewer should |
|---|---|---|
| `accepted` | In the durable queue; Transfer sends it even when busy, paused, or after a restart | nothing more |
| `invalid` | Bad message / `version`, **or** `dishId` not in `dishTBL`, **or** the dish's `folder` column is empty, **or** its `annotation` column (result folder) is empty | log; sending again does not help until the DB has the data |
| `disabled` | Feedback not configured on this PC, Transfer is quitting, or it could not write its queue | the trigger is **not** queued; send again later |

A `feedback/` folder that does not exist yet is **not** `invalid`: Transfer accepts the trigger and reports `SourceMissing` in its log and its Feedback tab when the job runs.

**Source Transfer reads** (from its own lookup of the Viewer DB by `dishId`; the Viewer sends no path):
- `<annotation>/feedback/`, where `annotation` is the result-folder column of `dishTBL`, at chamber level — TL3 `<result_root>/<yyyyMMddhhmmss>/DISH<n>/feedback/`, TL4 `<result_root>/<subfolder>/<yyyyMMddhhmmss>/feedback/`, i.e. next to the result files `WW-ai01.json` … — the same folder the Viewer writes to (`AiFeedbackStore::FilePath(DishInfo::mAnnotationFolder, …)`).
- **Every** file, sub-folders included, tree kept. Read only: Transfer never writes, changes or deletes anything in the Viewer's result folder.

**Result on the share:** `<SmbRoot>/<last folder name of inifolder>/[DISH<n>/]feedback/<dishId>_feedback_<yyyyMMddHHmmss>.zip` — a new file per send, **never overwritten**; the zip has a root folder `feedback/`; the timestamp is the Transfer PC's time when the package is built.

**The Viewer must:**
1. **Finish writing before the trigger.** Transfer copies and hashes the folder as soon as the job's turn comes; a half-written save may be missing from the package (the next trigger fixes it, but only if there is one).
2. **Write atomically** where possible (temporary file + `rename`).
3. **One trigger per save** is fine; no merging or de-duplication needed: Transfer skips unchanged content (SHA-256 of the whole folder, `mtime` ignored).
4. **Not expect a synchronous answer.** `accepted` only means queued; the Viewer has no channel to learn whether the job finished (see Transfer's Feedback tab and log).
5. **Treat the two pipes as independent.** Image and feedback triggers of the same dish are two jobs, queued and shown separately (column 種別 in Transfer); to send both, send both triggers.

Sample (Qt 5): as in §1 with the server name `AstecImageTransfer.FeedbackFile`. **Changing the contract:** as §1.

## 4. Viewer side – Upload Annotation Data (D-190)

| Item | Viewer behaviour |
|---|---|
| Trigger | Click on **Upload Annotation Data** only. Autosave (D-116) sends nothing |
| Scope | The whole dish: every well and module in `<annotation>/feedback/` (Transfer zips the folder) |
| `dishId` | As §2 (`AiAnnotationModel::DishId()`); `dbId ≤ 0` or empty annotation folder → nothing sent, `qWarning` |
| Before sending | `AiFeedbackSync::Flush()` writes the debounced autosave at once (contract: files written before the trigger). Writes still pending afterwards → nothing sent, toast `Annotation data not sent – saving failed`. No `*-fb.json` in `feedback/` → nothing sent, toast `No annotation data to upload` |
| Validation | No extra §9 check at the click: each file was validated before it was written and is not written with an error (P-42) |
| Atomic write | Already: `AiFeedbackStore::Write` uses `QSaveFile`. Not atomic: the `.bak` copy and the `ai-sync.log` append (both also end up in the zip) |
| Transfer not running | As §2 / D-186: `S3Common::StartImageTransfer()`; No / failure → silent; started → retry ≤ 15 s |
| Sending | Same as §2, with its own `ImageTransferTrigger` on the server name `AstecImageTransfer.FeedbackFile`. Only the Annotation button is disabled meanwhile; the Images button stays usable |
| Reply | Not read |
| Result | Toast without Undo: sent → `Annotation upload request sent to Image Transfer`; failure → `Annotation data not sent – Astec Image Transfer is not running`; the socket error goes to `qWarning` |
| Not uploaded | ~~AI-06 / AI-07 (no files yet)~~ (their files exist since D-215 / D-214 and are in `feedback/`, so they are uploaded with the folder), `culture-env.json` (incubator folder, not the dish folder) |

Code: `ImageTransferTrigger::FeedbackFileServerName()`; the panel constructor creates a second trigger `mAnnotationTransfer` on that name and connects `UiAiUploadBar::UploadAnnotationClicked`: busy → return; `mModel->DishId()` / `mFeedbackSync->AnnotationFolder()` → `Flush()` → `HasPendingWrites()` → `AiFeedbackStore::HasFeedbackFiles()` (≥ 1 `*-fb.json` directly in `feedback/`) → running check / `StartImageTransfer()` as §2 → `SetAnnotationBusy(true)` **before** `Send` → `Finished` → toast + enable. Tests: `feedbackFileTriggerSendToServer` (two triggers on two pipes at once, each server gets one line), `feedbackHasFilesNone`, `feedbackHasFilesOnlyOther`, `feedbackHasFilesYes`, `widgetUploadBar` (each busy flag blocks only its button).

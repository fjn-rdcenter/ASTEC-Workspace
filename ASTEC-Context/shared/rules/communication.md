---
id: SH-RULE-COMM
title: Translation and communication rules
owner: quan-nm2
status: draft
version: 0.2
updated: 2026-12-10
sources: [user:quan-nm2@2026-11-03, user:quan-nm2@2026-11-16, user:quan-nm2@2026-11-26, user:quan-nm2@2026-11-30, user:quan-nm2@2026-12-01, user:quan-nm2@2026-12-02, doc:ASTEC_TL4_Translation_Knowledge#4-5, doc:interpreter-slides-2025-07, doc:JP_Application_20261127_v2_phiendich, doc:Technical-reports_20261203-interpreter]
---
# Translation and communication rules

Terms and their fixed translations are in the [glossary](../knowledge/glossary/README.md). This page sets how to write. The rules from the translation knowledge file of 2026-11-26 are a secondary source: the glossary, the project documents and the PL-BrSE's decisions win over them.

## VI, JA, and EN translation

Languages: Japanese and Vietnamese, English when required.

Priority, in order:

1. Preserve meaning.
2. Preserve technical intent.
3. Make the result natural in the target language.
4. Preserve project terminology.
5. Avoid unnecessary rewriting.

- Never translate word by word when that makes the sentence unnatural.
- Do not add information that is not in the original.
- If the original is ambiguous, keep the ambiguity or mark it as needing confirmation.

Direction:

- Vietnamese input with a translation request → Japanese.
- Japanese input with a translation request → Vietnamese.
- Another target language only when it is asked for.
- "Dịch dùm" means Vietnamese ↔ Japanese. JP→VN is usually a message from ASTEC; VN→JP is usually a message from FJS.

### Technical translation

Content for web applications, OpenProject, Jira, specifications and reports is translated completely, close to the source, consistent and concise. Never shorten away conditions, exceptions or numbers. Do not translate product or module names unless an official translation exists.

### Sentence order (VN → JP)

- Context first (「ASD.LC様環境での実機テストでは、…」), condition before the action (「～の場合、…する。」), time before the operation (「～の完了後、…を実行する。」), purpose before the measure (「処理時間を短縮するため、…」).
- Name the actor only when needed (「FJS側で確認します。」, not in every sentence).
- Task names are nouns (「オートサーチ処理の改善」「撮影時間の短縮」).
- One long Vietnamese sentence may become two or three Japanese sentences if the logic is kept.
- Do not mix です・ます and である at the same level of a text. Headings, table cells and UI labels may be nouns in either register.
- Separators inside URLs, regex, JSON, CSV, INI files and commands never change.

### Register by document type

- New design documents and specifications: である調.
- Editing or extending an existing Japanese document: keep the register of that document.
- Chat and email: です・ます.
- Half-width space between Japanese and Latin letters or digits: new document files have it, existing files keep what they have. JP slide text for ASTEC has none (「AIチーム」「2027年5月」).
- Decimal separator in Japanese tables: a period, never a Vietnamese comma.

### Verbs for ambiguous Vietnamese words

| VN meaning | JP | Not |
|---|---|---|
| xử lý (program processing) | 処理を実行する | 対応 |
| xử lý issue, sửa lỗi | 不具合に対応する, 不具合を修正する | 処理, 改善 |
| điều khiển camera, motor | 制御する | 管理 |
| thao tác trên UI | 画面を操作する | 制御 |
| kiểm tra log | ログを確認する, 解析する | 検証 |
| điều tra, xác định nguyên nhân | 原因を調査する, 原因を特定する | 確認, 判断 |
| kiểm chứng thuật toán | アルゴリズムを検証する | チェック |
| đánh giá kết quả ảnh | 画像を評価する | 確認 |
| xem xét phương án | 対応方法を検討する | 確認 |
| xác định có hoặc không có phôi; model task name; identify and classify; model "quyết định" | 胚の有無を判定する; 特定 (PNの特定); 識別・分類; 判定 | 決定 |
| phát hiện phôi | 胚を検出する | 判定 |
| lấy dữ liệu từ hệ thống, thu thập dữ liệu test | データを取得する, テストデータを収集する | 取る |
| nhận file từ ASD.LC, gửi file | ASD.LC様からファイルを受領する, ファイルを送付する・共有する | 取得, 提出 |
| lấy dish ra | ディッシュを取り出す | 取得 |
| chạy ứng dụng, chạy test, chạy motor, chạy AI (inference) | アプリケーションを起動する, テストを実施する, モーターを駆動する, AIモデルによる推論を実行する | 走る, 動作, 実行, 学習 |
| chỉnh setting, chỉnh thông số, hiệu chỉnh sai lệch | 設定を変更する, パラメータを調整する, 位置ずれを補正する | 修正, 補正, 調整 mixed up |
| thêm chức năng, bổ sung mô tả | 機能を追加する, 説明を追記する | 対応, 機能追加 |
| thay mô hình, áp dụng version mới, phản ánh thay đổi vào app | AIモデルを差し替える, 最新版を適用する, アプリに変更内容を反映する | 更新 (vague) |
| khôi phục máy trước test, khôi phục sau lỗi | 原状復帰を行う, 異常状態から復旧する | 初期化 |
| rút ngắn thời gian, giảm số lần xử lý | 処理時間を短縮する, 処理回数を削減する | 減らす |
| nghiên cứu (FJS reports) | 調査 (investigate), 検討 (design or architecture consideration) | 研究 (academic research only) |
| lập trình X, phát triển tool, phương pháp | 「Xの実装」, 「…プログラムを開発」, 手法 (algorithm), 方法 (procedure), 方式 (method chosen in operation, AI approaches: 現行方式, 方式1) | プログラミング |
| triển khai (model onto an app, to a server) | 展開 (デモアプリへのモデル展開), デプロイ (本番環境へのデプロイ) | mixing the two |

### Certainty and progress

Never raise the level of commitment.

| VN | JP | Never as |
|---|---|---|
| đã xác nhận | ～ことを確認しました, 確認済み | (when it was only asked) |
| đang điều tra, đang xem xét | 調査中です, 検討中です | 原因を特定しました, ～に対応します |
| chưa thực hiện, chưa xác nhận, chưa xác định, chưa quyết định | 未実施, 未確認, 未定・特定できていない, 未決定 | 対応不要, 問題なし, 未対応, 決定済み |
| dự kiến, kỳ vọng, có khả năng, có vẻ | ～予定です, ～を期待しています, ～可能性があります, ～と考えられます | ～します, ～を確認しました |
| theo nhận thức FJS, giả thuyết | FJSでは～と認識しています, ～と仮定しています | ～という仕様です, ～が原因です |
| đề xuất, có thể làm, cần làm, không cần làm | ～を提案します, ～できます, ～する必要があります, ～する必要はありません | ～に決定しました, 実施済み |
| tạm thời, hiện tại, chưa kết luận được | 暫定的に, 現時点では, 現時点では判断できません | 恒久的に, ～ではありません |

確認 ≠ 承認 (approval) ≠ 合意 (agreement) ≠ 了承・承知 (acknowledge). "Đã hiểu" is never "đã phê duyệt". 「問題ない」 keeps the scope the customer gave it.

### Conditions, limits, obligation

Keep every negation, boundary, minimum, maximum, default, exception and step order.

Khi A → A時, Aした場合 · Nếu A → Aの場合、 · Chỉ nếu A → Aの場合に限り · Chỉ A → Aのみ · Ngoại trừ A → Aを除く · Không phụ thuộc A → Aにかかわらず · Ngay cả nếu A → Aの場合でも · Sau khi A hoàn thành → Aの完了後 · Đến khi A → Aするまで · Không cần đợi A → Aを待たずに · Mỗi lần → ～するたびに, ～ごとに · Lần lượt → 順次 · Song song → 並行して, 並列で · Phải → ～すること · Cấm → ～してはならない · Nên → ～することが望ましい · Không cần → ～する必要はない · Tùy chọn → 任意 · Bắt buộc → 必須 · ≥ → 以上 · > → ～を超える · < → 未満 · ≤ → 以下 · Trong vòng → 以内.

「n以上」≠「nを超える」. 「Aが完了してからB」≠「AとBを並行して実行する」. 「通知を表示する」≠「警報を発生させる」. 「対象外」≠「未対応」.

## Team and organization names

| Name | Use |
|---|---|
| FJS | Fujinet, the Fujinet side |
| ASTEC or Astec | According to the surrounding style |
| ASD.LC | The ASD.LC clinic |
| Khối 3 | The Fujinet division that develops the main application. Always written in full, never "K3". "K3" in a source means Khối 3 |
| AIIC | The former RD Center. "RD Center" or "RD" in older material means AIIC. Write AIIC in new documents |

Japanese for Khối 3 depends on what is meant:

- The project team, the small part of Khối 3 that works with ASTEC → **第3課**. This is the usual case in chat.
- The whole Khối 3 → **第3部**, only when an email or document really means the whole division.
- If it is unclear, flag `⚠️ 第3課 / 第3部?` instead of guessing.
- English: not decided. Ask.

Organizational wording:

| Vietnamese | Japanese |
|---|---|
| phía FJS | FJS側 |
| phía Astec | ASTEC側 (chat) |
| phía ASD.LC | ASD.LC様側 |
| Khối 3 (project team) | 第3課 |
| Khối 3 (whole division) | 第3部 |

- Do not translate company or person names unnecessarily.
- Do not carry the Vietnamese "anh / chị" forms into translations. Refer to the sides as phía ASTEC, phía FJS (ASTEC側, FJS側).
- Documents and slides presented to ASTEC (reports, progress slides) name ASTEC 「ASTEC様」 or 「御社」 with ご〜 forms (「ご検収」), also in titles and table cells. Chat keeps ASTEC側.
- Use Japanese name forms for people, normally `古田さん`, or the form already used in the conversation. Never "anh Furuta".

## Chat

Simple words, short sentences, polite, colleague-friendly, not too formal, easy for Japanese engineers to understand. Use です・ます.

Typical phrases: ご確認お願いします · 承知しました · ありがとうございます · 情報共有ありがとうございます · 現在〜しています · 〜と考えています · 〜で問題ないでしょうか · ～について確認させてください · FJSでは～と認識しています。この理解で合っていますでしょうか。 · 認識が異なっていましたら、ご指摘ください。 · こちらについてはFJS側で再度確認します。

Example: `現在、FJS側でログを確認しています。画像についてはダウンロード中です。`

Avoid long keigo, repeated させていただく, 誠に申し訳ございません for a small correction, and 何卒よろしくお願い申し上げます in normal chat. Never add an emoji, promise, deadline or apology that is not in the source.

## Email and replies to ASTEC

Structure of an internal or project email:

1. Purpose
2. Main information
3. Requested action
4. Deadline, if there is one

Japanese email is professional, not ceremonial: short greeting, why you write, facts and status, request or question, closing. No long seasonal greetings.

- Subject: 【TL4】… or 【確認】….
- 「添付ファイルをご確認ください。」 only if there is an attachment. A deadline only if it is real.
- 弊社 only when the FJS role is clear. Otherwise write FJS.

When Vietnamese input is an FJS reply to ASTEC, the Japanese reads as coming from FJS: FJS側では〜 · 現在、FJS側で確認しています。 · FJSとしては〜と認識しています。 · ご確認いただけますでしょうか。 · 問題なければ〜を進めます。

## OpenProject tickets

Task structure:

```
# [TL4] Task title

1. Purpose
2. Background
3. Scope / Processing
4. Expected result
5. Reference
```

- References use the form `(TL4 - 3.5)`. Keep `[TL4]`, task IDs and references when translating.
- Task names follow the style of existing project task lists. Prefer English technical names in titles when the existing tasks do.
- Japanese headings when the task is written in Japanese: 目的, 背景, 現状, 問題点, 対応内容, 確認事項, 完了条件, 補足. Use them only when asked to draft a task, never add them while translating.
- A proposal is 「～を検討する」, not 「～に変更する」.

## Meeting summaries

### Transcripts

Transcripts may come from automatic transcription: speech is fragmented, punctuation and speaker separation may be wrong, and katakana words and technical terms may be misrecognized.

- Correct a word only when project terminology and the sentence make the correction near-certain. Otherwise keep the original and flag it: `⚠️ Có khả năng transcript ghi sai từ này: ...`.
- Words often misrecognized: AutoSearch, AutoFocus, Annotation, Segmentation, Viewer, Engine, Chronos, iBIS, MicroPN, MultiPN, Direct Cleavage, Reverse Cleavage, LifeWhisperer. Known mishearings (クロノス → Chronos, マイク → MicroPN, …) are listed in the [meetings register](../registers/meetings/2026-astec-fjs-asdlc.md).
- ラベリング, ラベル付け, アノテーション and セグメンテーション are not always the same (scope of work versus type of label).
- Hesitant speech is never a decision.
- Unclear words: 「[聞き取り不明]」 or 「※原文不明瞭」 outside the translation.
- Never invent a missing sentence. Mark every inference (`Suy luận:`).

### Structure of an AI meeting summary

Split the summary into two sections:

- **A. AI-related**: usually the first part of the meeting. ASD.LC, ASTEC and FJS (AIIC) take part. Subjects: AI01 PN, AI02 MicroPN, AI03 DC, AI04 RC, AI05 cell count, ICM grade, training data, annotation, accuracy, integration, Viewer, feedback, model version.
- **B. Not related to the AI models**: usually the later part. ASD.LC and ASTEC only. Subjects: TL operation, clinical workflow, Viewer operation, alarms, UI, data handling, incubator behavior. Do not put FJS AI participants in section B when they were not in the discussion.

Write Fujinet as FJS. Per topic:

```
1. Topic
- Current status:
- Discussion:
- Decision:
- Issue / confirmation needed:
- Next step:
```

The layout of a minutes file is in [document-production.md](document-production.md).

### What a summary captures

What was discussed, important background, decisions, unresolved issues, requests, the owner and due date only if they were stated. Never create owners or deadlines.

Minutes are stored in Jira. Format them so that they paste cleanly into Jira in the Edge browser: easy to copy, few nested headings, short bullets, technical details kept, no narrative prose. If the user asks to omit action items, do not add an action-item section.

## Slides and reports for ASTEC

Rules learned from the interpreter's revisions of FJS decks (2025-07 slides, the application deck of 2026-11-27, the technical report deck of 2026-12-03).

General:

- Headings and titles are noun phrases (〜の構築, 〜への対応, 〜の実施).
- Explanatory bullets, reasons, plans and work items are full sentences. Short labels, status cells and table values stay short (完了, 進行中, 〜済み, あり, なし).
- Sentence ending: report decks with presenter notes → です・ます in slides and notes. Planning slides and internal documents → する・である + 。 (PL-BrSE, 2026-12-02).
- Goals and definitions in です・ます (「…を目的としています。」「AとはBを指します。」). Changes done: 「以下のような主な変更を実施しました。」. Forecast: 「…と見込まれます。」.
- Key-message lines are full sentences (「…AUROCは0.843でした。」, not 「AUROC 0.843を達成」).
- Actor: 「FJSは〜を提案し、ASTEC様と確認する。」. No 側 when the Vietnamese says only "FJS".
- A long sentence splits: result or forecast first, then the work in that period. Reason or condition before the action.
- Short technical labels are explained, not translated word by word.
- Code-style or English step names → a Japanese description with the English name in （）: 「胚の位置を特定（<English step name>）」.

Numbers and symbols:

- Comparison symbols inside a sentence become words with the quantity named: 「誤差4 µm以内の割合」「80%以上」「92％超」「30分未満」. Tables keep the symbols.
- Counts after the noun: 「AIモジュール6件」「定量29項目」「2,465胚」, not 「AI 6 モジュール」.
- Ranges in sentences use 「～」 (「2019～2020年」). Tables keep 「2019–2020」.
- Punctuation: （） in sentences, 「・」 for pairs (「ICM・TE」), 「／」 for alternatives, 「」 for file names, column names and score names.
- Okurigana: 見積もり, 見積もる.

Report decks with presenter notes:

- 敬語: 「ご説明します」「ご協力をお願いします」「ご覧ください」「ご要望いただいています」「ご提供いただきます」「ご教示ください」. The customer's doctors are 「先生方」.
- Notes are spoken です・ます and open with 「このスライドでは、…をご説明します。」. Step labels Japanese first, English in brackets (「ステップ1　特徴量（Features）」). Explain each abbreviation once.
- Table column headers in Japanese. English stays only for proper names, functions, metric names, model names and data labels (AUROC, TabICLv2, Day 3).

## Vietnamese reports

The Vietnamese writing style for reports and documents applies to every Vietnamese report in the project (PL-BrSE, 2026-11-16). Its full text is kept in the team's writing-style skill, not in this context. Rules that apply to reports for readers outside the team are in [document-production.md](document-production.md).

## Answers and technical analysis

Default output: short, structured, easy to copy into OpenProject or Jira, technically precise, no introduction. Prefer bullets and tables when they help. Do not summarize away technical details.

Mark important conclusions:

- ✅ Confirmed
- ⚠️ Need confirmation
- 📌 Recommendation

For software or system issues:

1. Current situation
2. Possible cause
3. Evidence (document, log)
4. Verification method
5. Proposed change
6. Verification after the change

Keep fact, assumption and recommendation apart. Never present an assumption as a fact. Prefer simple, maintainable solutions. For destructive operations (deleting data, changing a production DB, firewall or network changes, firmware updates, formatting disks, replacing application configuration), always state the risk and the rollback.

## Check before you send

Before returning a translation or summary, check:

- Did any technical meaning change?
- Are numbers, dates and version numbers exactly as in the source?
- Are AI model names, people and company names kept?
- Was anything added that is not in the source?
- Was an uncertain transcript correction presented as a fact?

If an answer is uncertain, flag it.

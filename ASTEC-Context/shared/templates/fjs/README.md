# FJS templates

Company Excel templates (FJN-DEV-FRM, FJS-QMS-FRM), provided by the PL-BrSE on 2026-11-03 and copied unchanged during the migration. **Read-only masters: never edit them.** Copy a template, fill the copy. File names, ProjectID and revision rules: [document-production.md](../../rules/document-production.md).

| File (ID, revision) | Type | Language | Main sheets | Use for |
|---|---|---|---|---|
| `FJS-QMS-FRM-2016-0030 (ProjectID_BasicDesign_YYYYMMDD) (Rev. 1.00).xlsx` | Basic design (high level) | EN | Cover · Document Revision List · Document History · System Architecture · Functional Decomposition · Dependency · Interface | Basic design (QMS standard) |
| `FJS-QMS-FRM-2016-0031 (ProjectID_DetailDesign_ProgramID_YYYYMMDD) (Rev. 1.00).xls` | Detail design per program | EN / VI | Cover · Revision List · History · PG Summary · Edit specifications · Screen specifications · Details procedure · Specification data acquisition · Information | Detail design per program or module |
| `FJN-DEV-FRM-2008-0024 ((JP) ProjectID_基本設計書_YYYYMMDD) (Rev. 1.03).xlsx` | 基本設計書 | JP | 表紙 · 改正履歴 · 目次 · システム構成 · 機能概要 · データベース | Basic design for Japanese readers |
| `FJS-QMS-FRM-2016-0146 ((JP) ProjectID_詳細設計書_ProgramID_YYYYMMDD) (Rev. 1.00).xls` | 詳細設計書 per program | JP | 表紙 · 修正履歴 · プログラム概要 · 画面 · IF定義 · 画面項目の処理 · 項目移送表 · 画面イベント定義 · データチェック処理 · DB処理 · 補足説明 | Detail design for Japanese readers |
| `FJN-DEV-FRM-2010-0002 ((JP) ProjectID_メッセージ一覧_YYYYMMDD) (Rev. 1.01).xls` | メッセージ一覧 | JP | No · メッセージCD · 内容 · 備考 | Message, alarm and notice lists |
| `FJS-QMS-FRM-2016-0004 (ProjectID_Q&A_YYYYMMDD) (Rev. 1.00).xls` | Q&A | JP + VN columns | 注意 · Q&A (question / answer in JP and VN, planned answer date, questioner check) · Summary | Q&A with ASTEC |
| `FJS-QMS-FRM-2016-0021 (ProjectID_TestPlan_YYYYMMDD) (Rev. 1.00).xlsx` | Test plan | EN | Cover · Revision List · History · Testing 1–3 plan | Test plan |
| `FJS-QMS-FRM-2016-0015 (ProjectID_TestItem_ProgramID_YYYYMMDD) (Rev. 1.00).xls` | Test items per program | EN / VI | Cover · Revision List · History · Test Items · Testing Evidences · TestingRules | Test cases and evidence |
| `FJS-QMS-FRM-2016-0023 (ProjectID_ReviewLog_YYYYMMDD) (Rev. 1.00).xls` | Review log | EN / VI | Cover · Revision List · History · ReviewLog · Reference | Review records, including reviews of AI-generated work ([ai-policy.md](../../rules/ai-policy.md)) |
| `FJS-QMS-FRM-2016-0034 (ProjectID_EnvironmentSettingGuidelines_YYYYMMDD) (Rev. 1.00).xlsx` | Environment setting guidelines | EN | Cover · History · Details (phase → tool → steps) | Development and build environment set-up |

## Notes on use

- The QMS sheet "Document Revision List" tracks the template itself: its own text says to delete it in a deliverable. Fill **Cover** and **Document History** instead.
- **TestingRules** (0015) holds the company test-quality targets (test-case ratios, test cases per KLOC, bugs per KLOC). Check them when writing test items.
- **Sample content**: 0024 and 0146 hold a time-attendance system example, 0031 an accounting CSV example, 0030 a timesheet example. Replace all sample content. Never carry it into a deliverable.
- `.xls` files cannot be written by common Python libraries. Fill them in Excel, or save the copy as `.xlsx` first: ask which format the deliverable must keep.
- When no template fits, propose a new one (structure and differences from the closest company template) and create it only after approval. Approved new templates go to [proposed](../proposed/README.md).

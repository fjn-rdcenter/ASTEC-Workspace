# Proposed templates

Templates proposed by the team and approved for use. Read-only masters: copy, then fill the copy.

| File | Based on | Approved | Use for |
|---|---|---|---|
| `UnitTest_TestCases_Template_v02.xlsx` | FJS-QMS-FRM-2016-0015 Test Items | 2026-11-03 (PL-BrSE); v02 replaces v01 | Unit test cases per module, automated and manual tests in one file |

## UnitTest_TestCases_Template_v02

- Sheets: Cover · Document Revision List (from 0015, delete in a deliverable) · Document History · **Test Setup** (references, the two test types, how to run automated tests, where manual tests run, result rules, AI policy) · **Test Targets** · **Auto UT** · **Manual Test** · Testing Evidences · TestingRules.
- Auto UT and Manual Test are copies of the 0015 "Test Items" sheet, each with its own summary formulas. Column **Input / Steps** right after the test item. IDs `<MOD>-A-NNN` (automated) and `<MOD>-M-NNN` (manual). The last column holds the test code name (automated) or where the test runs (manual).
- AI authorship goes in Document History, not in a column.
- For TL4 unit-test files, follow the workbook rules in [document-production.md](../../rules/document-production.md): "user" not "anh", no side notes, AI notes only in the README and review log, short history lines.
- Re-run on a new source: an extra last column (grey) may hold results of older sources, one Document History row per day. The template itself is unchanged.

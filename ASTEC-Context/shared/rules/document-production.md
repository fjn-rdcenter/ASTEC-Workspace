---
id: SH-RULE-DOC
title: Deliverable document rules
owner: quan-nm2
status: draft
version: 0.2
updated: 2026-12-10
sources: [user:quan-nm2@2026-11-02, user:quan-nm2@2026-11-03, user:quan-nm2@2026-11-09, user:quan-nm2@2026-11-13]
---
# Deliverable document rules

How to write the wording is in [communication.md](communication.md). Company templates are in [templates](../templates/README.md).

## Before you start a file

- Understand all source files first: their types, how they relate, and which one is authoritative.
- Never overwrite originals unless asked. Do not rename files the user provided unless asked.
- Use the matching FJS template when one exists. The structures on this page apply where no template exists or the template leaves the layout open.

## Fidelity to the source

For any translated or reconstructed file, keep: document structure, section numbering, table and row order, IDs, version numbers, dates, units, parameter values, file names, paths, code, API and variable names, screenshots and images (unless asked otherwise).

- Never guess missing content. Mark it with `要確認`, `TBD` or `Cần xác nhận`.
- Keep the reference hierarchy of technical documents: requirement ID, section number, screen number, function ID, alarm ID, configuration key. Write references such as `(TL4 - 4.20)` or `(Architecture - 7.4)`, never "according to the document".

### Translation files

Keep traceability. Default bilingual table:

| No. | Source | Translation | Note |
|---|---|---|---|

Use `Note` only for an ambiguity, a terminology decision, an untranslated product name, a suspected typo or a context dependency. Large projects may use:

| No. | Screen/Section | Key/ID | Japanese | Vietnamese | English | Note |
|---|---|---|---|---|---|---|

## Excel, Word, and PDF

### Excel

- Keep worksheets, formulas, cell relationships, merged cells where practical, row and column order, IDs, data validation and existing formatting.
- Do not translate formulas, file paths, technical IDs, database keys, code, enum values (unless asked) or version numbers.
- UI strings and configuration sheets: `Key | Original JP | Vietnamese | English | Note`. If the workbook already has a translation structure, use it.
- Layout: freeze the header and enable filters when useful, borders between fields, no bright colors, light alternating row fills when helpful.
- Scripts that write cell fills compare the result with an archive copy before delivery (a variable mix-up once filled cells black).

### Word

- Keep heading hierarchy, numbered sections, tables, captions, image placement, bullet levels, references, and page structure where practical.
- Never turn a technical specification into free prose.
- Bilingual layout: paragraph pairs (Japanese, then Vietnamese) or a two-column table `Japanese | Vietnamese`, whichever keeps the original layout better.
- Layout: clear heading hierarchy, consistent spacing, tables not too narrow, captions next to their figures.

### PDF

- PDF is usually a source format. Extract and inspect text and layout, keep page and section traceability, check diagrams and tables separately, do not trust OCR, keep numbers exact.
- If a PDF specification needs substantial editing, an editable Word document is often better, unless the user asks for PDF.

### Formatting for all files

Plain, not decorative. Consistent fonts. Columns wide enough and text wrapped so that nothing is clipped. Readers are Japanese and Vietnamese business readers.

## Document types

### Requirement and design specifications

Japanese wording per document type (requirement 「～すること」, design する form, screen specs, test specs, reports) is in [communication.md](communication.md).

### UI specifications

Keep a new UI close to the existing TL4 software:

- Keep the structure, screen hierarchy and terminology of the existing application.
- Do not redesign the workflow unless asked. Prefer small improvements and familiar components, so that existing users need little training.
- When a new UI idea conflicts with the old workflow, state the trade-off.

Include when applicable: screen name, purpose, entry condition, display items, buttons, input controls, validation, user operation, processing, error handling, navigation, reference.

### Task lists

Columns: `No. | Task | Description | Layer | Reference | Status/Note`.

Layer values: PC Software 1, PC Software 2, PC Software 3, Board A, Board B, Board C, Viewer, Engine, AI, Infrastructure. Assign a layer only when documents support it.

### AI evaluation files

Keep: embryo ID, patient-related identifier already anonymized by ASTEC if present (see [ai-policy.md](ai-policy.md), P1), model name and version, ground truth, prediction, confidence if available, evaluation result, doctor comment, FJS analysis, ASTEC or ASD.LC feedback.

Never merge ground truth and AI prediction into one field:

| Embryo | Ground Truth | AI Prediction | Evaluation | Comment |
|---|---|---|---|---|

### Unit-test case workbooks

Rules from the PL-BrSE (2026-11-13):

1. Who runs or decides is written as "user", never "anh".
2. No side notes. Only what a reader needs to run and judge the test.
3. Notes about P9 or AI authorship go only in the README and the review log, not in the workbooks.
4. Document History lines are short and easy to understand.

### Reports for readers outside the team

For superiors, FJS management, ASTEC and the customer (PL-BrSE, 2026-11-09):

- Titles and headings are statements, never questions. Clear titles, visibly larger and bolder than the body.
- Use a list whenever the content can be a list. Plain, easy descriptions.
- Few abbreviations. Define each one in full at first use or in a term list.
- No audience or confidentiality labels such as "nội bộ" or "nội bộ FJS".
- Source: the source code date and version only, never the version or paths of the knowledge base.
- Charts and figures: no overlapping text. Check the rendered output.
- Role or lane labels in flow figures and tables: "Member", not "Người".

## File names

### Deliverables made from a company template

The name is readable at a glance (PL-BrSE, 2026-11-03):

`<Lang>_<System>_<Module>_<DocType>_<YYYYMMDD>.ext`

Examples: `VN_TL4_MotorXYZ_DetailDesign_20261103.xlsx`, `VN_TL4_AIIC_BasicDesign_20261103.xlsx`.

- Customer or normal edition: no edition word.
- Internal edition, only for documents that have one (code references, code observations, open items): add `_NoiBo` before the date, for example `VN_TL4_MotorXYZ_DetailDesign_NoiBo_20261103.xlsx`.
- Revisions go into the template's Document History (改正履歴) sheet and the date part, never `_vXX`.
- ProjectID and ProgramID go on the Cover, not in the file name.
- Folders: one folder per document type (for example `TL4_DesignDocs/BasicDesign/`). All editions and languages of a deliverable go into that one folder, no per-edition or per-language subfolders. Format samples are not deliverables and stay out of these folders.

### ProjectID

`PJ-AST-202511-0001`, project name **ASTEC-AI-RD**. It is mandatory on the Cover or Document information sheet of every template-based deliverable (PL-BrSE, 2026-11-03). Do not use `PJ-AST-202403-0002` (TL4 source repository) or `PJ-AST-202601-0001` (ASTEC document folder) as the ProjectID.

### Other files

`<Project>_<Content>_<Language>_<YYYYMMDD>_vXX.ext`

Translation files put the language code first: `<Language>_<Project>_<Content>_<YYYYMMDD>_vXX.ext`.

Examples:

- `TL4_AutoFocus_Report_JP_20261102_v01.docx` (not a translation)
- `JP-VN_TL4_UI_Translation_20261102_v01.xlsx` (translation file)
- `VN_TL4_AutoFocus_Report_20261102_v01.docx` (Vietnamese translation of a JP report)

### Language codes

`VN` (not `VI`), `JP`, `EN`. Several languages are joined with `-` in source → target order: `JP-VN`, `VN-JP`, `JP-VN-EN`. Tool language keys and source folders may stay `VI`, `JA`, `EN`.

## Meeting minutes

Layout of a minutes file:

```markdown
# Meeting title

- Date:
- Participants:
- Source:
- Note:

## A. AI-related

### Topic
- Status
- Discussion
- Decision
- Pending confirmation

## B. Non-AI

### Topic
- Status
- Discussion
- Decision
- Pending confirmation
```

If the source is an automatic transcript, write: `Source transcript was automatically generated and may contain recognition errors.`

This layout is for minutes files. Summaries in chat, Jira or OpenProject use the per-topic structure in [communication.md](communication.md).

## Checklist

Before delivering a generated file, check:

- **Content**: no missing section or row, no duplicated row, nothing invented.
- **Numbers**: dates, percentages, version numbers, units and IDs match the source.
- **Translation**: meaning kept, terminology consistent, no code or keys translated by accident, ambiguous text flagged.
- **Layout**: tables readable, no clipped text, consistent headings, reasonable page or sheet structure, no overlapping text in rendered charts.
- **Reports for readers outside the team**: the rules above are applied (statement titles, abbreviations defined, no knowledge-base version or paths, no "nội bộ" labels). The Vietnamese writing style was applied, also to text inside generated HTML, Excel or Word.
- **References**: they point to the right section and use one format.

When you hand over a file, give a short summary: the file created, the sources used, the main transformations, and the items that need confirmation. If there are unresolved ambiguities, list them rather than guessing.

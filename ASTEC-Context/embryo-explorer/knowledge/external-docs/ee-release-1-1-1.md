---
type: reference
owner: quan-nm2
updated: 2026-12-17
sources: [doc:embryo-explorer-1.1.1, doc:EE-source-export-20261112, doc:EE-README-EXPORT, doc:POLICY-SCAN-EE, user:quan-nm2@2026-11-12]
authority: FJS
---
# Embryo Explorer release 1.1.1 and source export of 2026-11-12

The two packages from which the old KB was written (one row per source; recorded under T-20261112-04, REQ-20261112-1400 and T-20261112-11). Both are the same state: app 1.1.1, docs v0.4. "Exporter's report" below = README-EXPORT, the report that came with the source export. The Embryo workspace (separate from the ASTEC workspace) stays the source of truth and is never opened from the ASTEC workspace. Where the packages are stored is kept for the code repository, not in the context.

## Release package v1.1.1

| Item | Size | SHA-256 | Date | How it was read | Policy check |
|---|---|---|---|---|---|
| Release zip `embryo-explorer-v1.1.1.zip` (from the PL-BrSE's Downloads folder, copied by 1.1_Lead on 2026-11-12 at the PL-BrSE's request "Chép vào projects"; the task copy is identical, same SHA-256) | 932,726 B | `CBF3669813B324A03118D28BDF0A9C64FF7F29D7BA5D22449B6BC5B426DDBA90` | copied 2026-11-12 | ingested 2026-11-12; every page about the built app was written from it | see the rows below |
| ↳ `embryo-explorer-v1.1.1.html` (the app, one offline HTML file) | 2,834,928 B | `9283701E205F051303D0A6C4A59DEE34801622ACD2F433BF2CC573A899392B15` (the exporter lists the same SHA-256 for the released HTML) | build date in the file: 2026-10-30 | 2026-11-12, static analysis; not run in a browser | No class A data: no raster image (0 embedded images, 0 image tags), the real-photo collection is empty, no patient or clinic fields. No credentials (key, token, password patterns: 0). The "ChatGPT" point in the translation meta (P8) was closed by the PL-BrSE on 2026-11-12 ([decisions](../decisions.md)). CC BY-NC sources cited by the app (EU-001, EU-007, EU-008, INT-200, IMG-261): paraphrase only; no tables, figures or numeric values copied into the context |
| ↳ `ATTRIBUTION.md` (attribution of real photos and fonts) | 1,391 B | `9F4B4E5EC537BAB9A10B6A102709BAC03F26F1F24B63DAD57CE9AA26720694AC` | written by the licence check of the build | 2026-11-12 | OK |
| ↳ `THIRD-PARTY-NOTICES.txt` | 112,208 B | `C6B7F3319F793EED6D1106A6434A9299C257AD19BBA6D2FA0BD23A45190EB72E` | written by the third-party notice step of the build | 2026-11-12 (package list and licence names only) | OK: 88 packages (MIT 86, Apache-2.0 1, 0BSD 1); SIL OFL 1.1 for the fonts |

## Source export of 2026-11-12

| Item | Value |
|---|---|
| Package | `embryo-explorer-source-export-20261112.zip`, 15.8 MB, 396 files. Output of the export prompt, run by the PL-BrSE in the Embryo workspace on 2026-11-12. Zip SHA-256 starts `7222d1eb`, checked by 1.1_Lead; stored by 2.2_Dev_M (T-20261112-11 part A) |
| Stored tree | 384 files, 25,736,973 B at first; the exporter's manifest: 395 / 395 SHA-256 match. The 12 PNG screenshots were added on 2026-11-12 (see below) |
| Content | app source, content records, UI strings and translations, scripts, tests, scientific documents, research notes, design and review documents, font originals. By top-level part: the app 195 files, documents 164 stored, project scripts 5, tools 15 (font originals, toolchain seed, version list, environment script) |
| Documents in the export | Project conventions for Claude Code; hand-over note of 2026-10-27 (end of the design phase); the exporter's report (README-EXPORT: version, commands, layout, translation history, exclusions, secret scan) and manifest (SHA-256 per file). Scientific documents `embryo-development`: 12 files (00-README … 10-thuat-ngu, 04b), the source of truth for the app content. Document rules (CONVENTIONS §1–§7: frontmatter, evidence marks ✔ ⚠ 🔶 ✖, source IDs, copyright rule for research, stable anchors). Research notes: 47 files (R01–R07a, round2, the source register SOURCES with 558 records, FABLE-BRIEF, SVG sketches). Design and review documents: 103 stored (plan, phase prompts, parallel plan, offline toolchain guide, change logs; design D1–D8: information architecture, screens, data model, SVG rules, interaction, i18n, packaging, backlog; ADR-001 … ADR-009 and the technology ADRs; GATE-B2 decisions; the list of document issues; an Opus review; 44 figure files + the generator; 14 review reports: phase-2 / phase-3 reports, UI audits rounds 1–3, v1.1 proposal, device check) |
| Same state as the release | app version 1.1.1; the exporter's SHA-256 of the released HTML equals the SHA-256 of the HTML in the release zip; after the release only the change log of the app was touched (exporter's report §1) |
| Read | 2026-11-12, read only, not built, not run (T-20261112-11 part B). Pages written from it: build, content pipeline, translation pipeline, tests, safe editing |
| Second read | 2026-12-02: the content records and the Vietnamese documents 00–07 (records 376 / 376, document anchors 350 / 350; TASK-20261201-10, coverage note PhuNoiDung_v01). Written into the [embryology pages](../../../shared/knowledge/domain/embryology/README.md) (56 pages). Policy OK (KB-REQ-20261202-1322): text only, no image, author names replaced by source IDs, no facility name; scan by 1.1_Lead and 1.2_UpdateDocs |

### Policy scan of the source export (POLICY-SCAN-EE)

- 0 real credentials. One fake string in API-key form sits in a unit test of the size and secret check: test data, kept.
- No class A data in text or figures; the real-photo collection is empty; no third-party PDFs.
- **12 PNG screenshots** of the v1.1 review: the guard hook flagged one sample and the files were held. The PL-BrSE decided on 2026-11-12 with GUARD-OK G-1558 (typed in 2.2_Dev_M): "lưu 12 ảnh chụp màn hình app Embryo, không phải ảnh phôi thật". Stored: app screens, not embryo photos. SHA-256 12 / 12 listed in POLICY-SCAN-EE § Hold. Not summarised in the context.
- Internal identifiers stay in the tree and are not repeated here: the exporting machine name, an internal gateway host name, a Windows account path. Their locations are kept for the code repository, not in the context.
- ⚠️ Tables in the research notes R01\*, R02\*, round2/R2-01\*, R2-02\* were not compared with their CC BY-NC originals (EU-001, EU-007, EU-109, EU-302): internal reading only, nothing copied into the context ([Q-EEX-012](../open-questions.md#q-eex-012-research-note-tables-against-cc-by-nc-originals)).
- P8: the ChatGPT-assisted translation of 2026-10-28 is described in [translation](../translation.md#what-happened-so-far); accepted by the PL-BrSE on 2026-11-12.

## Not taken from the export

| What | Where | Why |
|---|---|---|
| Installed packages, generated files, build output, toolchain binaries (Node, pnpm, pnpm store, Playwright browsers, Python wheels, Python), backups, older release files (listed with SHA-256 in the exporter's report §7), personal Claude settings | Embryo workspace only | Excluded by the exporter: re-creatable or personal; not needed for the context |
| 12 PNG screenshots of the v1.1 review | stored with the export | App screens, not embryo photos; not summarised |
| Research notes and design / review documents | stored with the export | Not summarised in the context. Their list is kept for the code repository |

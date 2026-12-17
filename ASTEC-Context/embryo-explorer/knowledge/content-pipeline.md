---
type: explanation
owner: quan-nm2
updated: 2026-12-17
sources: [doc:EE-source-export-20261112, doc:EE-README-EXPORT, doc:EE-CONVENTIONS#7]
---
# Content pipeline: from the scientific documents to the data in the app

Read from the source export of 2026-11-12 (app 1.1.1, docs v0.4) by 2.4_Research_H on 2026-11-12 (T-20261112-11 part B). Not run in the ASTEC workspace. It confirms and details the inference of the first ingest that content records are authored as data files that a build step validates. Commands and file paths: code repository.

## Chain

```
source register SOURCES ──generate sources──▶ sources collection (generated)
documents embryo-development ──extract content──▶ draft records (drafts only)
                                   hand-written ▶ the 14 other collections
all collections ──validate / check-citations / check-facts──▶ (blocking checks)
all collections ──build content──▶ one content data file ──▶ bundled into the app
documents + SOURCES ──build docs──▶ 13 HTML documents + docs index
figure generator ──▶ 44 SVG files ──build figures──▶ figure data, shared definitions, figure styles
```

## Source of truth and rules

- Scientific statements live in the documents `embryo-development` (12 files, v0.4) and the source register SOURCES ([ee-docs-v0-4](external-docs/ee-docs-v0-4.md)). They are changed first; the app content follows (project rules, below). Problems found in the documents are logged in a list of document issues: 46 items, 27 open per the exporter's report §6 ([Q-EEX-025](open-questions.md#q-eex-025-open-document-issues)).
- The anchors in the documents are stable: never renamed or removed (document conventions §7). The `docRef` of every record points to one of them.
- Hand-written content: the collections stages, milestones, parts, phenomena, scenarios, gardner, glossary, carnegie, afterD7, cryo, ask, free, abbreviations, images. Each is a list of records in one file. Their schemas (Zod) run at build time only.
- The `sources` collection is **generated** from SOURCES plus a file of canonical overrides. The generator reads the table after each region heading (JP … IMG) and checks that it has 10 columns. Never edited by hand.
- The content extraction writes draft records from the documents. It does not overwrite records that already have a plain explanation (`explain.plain`).

## Loading and normalising

- Each collection is validated against its schema. A short value form is expanded to the full form and inherits the record's `cite` and `evidence`.
- `explain` is required for stages, milestones, parts, phenomena, scenarios, free, gardner, carnegie, afterD7, cryo, glossary.
- Value fields known to the tools: `window, icsi, ivf, istanbul2011, threshold, size, timing, rate, prognosis, ageDays, sizeMm, day, kpi`.

## Blocking checks on content

| Check | What fails the build |
|---|---|
| `validate` | any schema error in a collection |
| `check-citations` | a `docRef` that does not resolve to an existing file + anchor; a displayed record without `cite` (exempt collections and glossary excepted); `cite.src` not in the register; a `quote` on a source whose licence class is not `open`; a record marked `verified` whose source was read only as `excerpt` or `title`; `link` / `seeAlso` / `confusedWith.target` / `candidates.target` pointing to a missing record |
| `check-facts` | every number in `values[].num` (median, mean, sd, p3, p25, p75, p97, min, max; for derived values the numbers of `derived.from`) and in `onStagePct` must literally occur in the document text at the record's (or the value's own) `docRef` anchor — tolerance 0 ("orphan number") |
| `check-svg` (the figure build) | figure parsing / geometry problems; every part term of a figure needs a `parts` record and a stage's `parts` must exist in its figure; scenario keyframes must reference existing frames; phenomenon time windows; display of conflicting values |
| `check-abbr` | an abbreviation-like token in a displayed string that is not in the abbreviations, the glossary abbreviations or the milestone symbols; symbols must keep their case in en / ja |

The project rule is explicit: checks are never switched off to get a build through. All checks of the check run: [quality-and-tests](quality-and-tests.md).

## Building the content data

Loads all collections and stops on errors. Removes the authoring-only fields `researchRef` and `updated`. Computes for every source the back-links `usedIn` = sorted list of `<collection>:<id>` that cite it, resolved to the canonical source. Writes one content data file. The app imports that file directly; no schema code is in the bundle.

## Building the documents

- Embeds exactly 13 files: every numbered document (`NN-…`, `NNx-…`) of `embryo-development` plus SOURCES. Research notes and design documents never enter the bundle.
- Markdown is rendered with markdown-it, raw HTML kept (for the anchors). Internal links become app routes `/docs/<file>?a=<anchor>`; source IDs in the text become links to `/sources/<ID>`; SOURCES rows get an anchor per ID.
- Writes one HTML per document and an index `{version, hash, files[{slug, path, title, updated, toc, anchors (anchor → source line), bytes, gzip}], totalGzip, repoRoot?}`. `version` comes from the `status` field of the document frontmatter; `hash` = the first 12 hex characters of a SHA-256 over paths and contents (exporter's report §4). `repoRoot` is only in the `local` build target. Budget: 120 KB gzip in total.

## Figures

- All figures are produced by one generator in Python (standard library only). The geometry is written in the generator; there is no separate input data. 1 SVG unit = 1 µm, embryo centre at 0,0, frame box −120…120; in multi-frame files frame *i* sits at x-offset 240·i. Each part is a group with its part term; the molecular layer is marked; colours come from the figure colour variables; no text, no raster image.
- The figure build turns the 44 files into figure data (per file: stage and frames with name, drawing and terms), shared drawing definitions, and figure styles scoped to the figure element. Element IDs get a placeholder prefix that the app replaces at run time. List of files and frames: [figures](figures.md).
- Rule: change the generator, never an SVG file by hand.

## Real photos (none today)

The images collection has 0 records. The licence check (`check-licenses`) would block:

- licences other than CC0, CC BY or public domain;
- sources of class restricted or private;
- files without a record;
- images that are not WebP, larger than 150 KB, or more than 12 in total;
- missing attribution data.

It also checks that only Noto fonts generated from the font originals are used and that no font is loaded from the network. When green it writes `ATTRIBUTION.md`. In the ASTEC workspace real embryo photos are class A: see [change-and-rebuild](howto/change-and-rebuild.md).

## Third-party notices

The notice step walks the production dependencies and writes the package list shown on the About page and `THIRD-PARTY-NOTICES.txt` (licence texts, plus OFL 1.1 for the fonts).

## Open points

- ⚠️ Tables in the research notes R01\*, R02\*, round2/R2-01\*, R2-02\* were not compared with the originals of the CC BY-NC sources EU-001, EU-007, EU-109, EU-302 (exporter's report §8) ([Q-EEX-012](open-questions.md#q-eex-012-research-note-tables-against-cc-by-nc-originals)).
- Content gaps listed by the exporter (§6): 8 phenomenon windows not raised to `measured`, 22 abbreviations without anchor, focal-plane count without source ([Q-EEX-024](open-questions.md#q-eex-024-content-gaps-listed-by-the-exporter)).

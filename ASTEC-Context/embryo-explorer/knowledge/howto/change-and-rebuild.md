---
type: how-to
owner: quan-nm2
updated: 2026-12-17
sources: [doc:EE-source-export-20261112, doc:embryo-explorer-1.1.1, doc:EE-CLAUDE-md, doc:EE2-editability]
---
# Change Embryo Explorer and rebuild it safely

Written from the source export (app 1.1.1) and the released build by 2.4_Research_H on 2026-11-12 (T-20261112-11 part B). It replaces the first version, which was written from the built file alone and said "not enough to edit". The full reasoning in Vietnamese is in the task note EE2-editability. Exact commands and file paths: code repository.

## Before you start

- **With the source export the app can be edited and rebuilt properly.** Every hand-written input is present: content records, UI strings, translation memory, scientific documents, figure generator, font originals, scripts, tests, lock file.
- **What the export does not carry can be re-created**: the installed packages (from the lock file), the generated files (generate step), the toolchain binaries (Node, pnpm, Python + fontTools, Playwright browsers).
- **Not verified**: no build was run from this export in the ASTEC workspace (no Node there). The exporter reports a green check run and end-to-end run for this exact state on 2026-10-30 ([quality-and-tests](../quality-and-tests.md)).
- **Editing the built HTML by hand** stays a last resort (end of this page).
- The Embryo workspace remains the source of truth. A copy edited elsewhere must be handed back, or the two diverge.
- Which machine builds is not decided ([Q-EEX-013](../open-questions.md#q-eex-013-machine-that-builds-a-changed-version)).

## Where to make a change

| Change | Edit | Then | Blocked / warned by |
|---|---|---|---|
| Wording of a UI label | the Vietnamese UI strings | generate; translate the delta ([translation](../translation.md)) | check-i18n (warning while en / ja are partial), check-abbr |
| Wording of content text (explanations, definitions, notes) | the record in its content collection | same | validate, check-citations, check-abbr |
| A number (median, range, rate, threshold) | **first** the document text at the record's anchor in `embryo-development`, **then** the value in the content record | check run | check-facts: the number must occur in the document at that anchor; texts in other languages that repeat the number need re-translation |
| Evidence level or citation | the record's `evidence`, `cite` (+ `docRef`) | check run | check-citations (`verified` needs a source read as full text or abstract; the source ID must exist) |
| New or removed record (phenomenon, milestone, term, abbreviation …) | a record with `id`, `docRef`, `cite`, `explain`; cross-references in other records; figure reference | generate, translate, check run | validate, check-citations, check-svg (terms, scenarios, windows), check-abbr |
| New or changed source | a row of the source register SOURCES (10-column table), then generate the sources (never edit the generated sources collection) | check run | the sources generator, check-citations |
| Scientific document text | the document in `embryo-development`: keep every anchor; file ≤ about 25 KB; frontmatter per the document conventions | build the documents (the docs hash changes) | documents budget, check-facts for numbers used by the content |
| A figure | the figure generator → run it → build the figures | check run | check-svg geometry; SVG budget 400 KB |
| Layout, behaviour, new screen | the app's features, components and routes; UI strings in the Vietnamese UI strings | typecheck, lint, unit tests, end-to-end tests | steps 9–11 of the check run, Playwright |
| Colours / tokens | the app's style tokens | build, end-to-end tests (axe in light / dark) | – |
| New characters (e.g. new kanji) | nothing special: the font subsetting re-cuts the fonts from the text at the generate step | – | font budget 800 KB |
| A real photo | the images collection + the image file; only CC0, CC BY or public domain; WebP ≤ 150 KB; ≤ 12 images | check run | check-licenses. **In the ASTEC workspace real embryo photos are class A** ([AI policy](../../../shared/rules/ai-policy.md)): stop and ask the user before handling any |
| New library | the toolchain seed + the app manifest, then a new toolchain export on a networked machine | install | project rule: no package is added on the offline machine |
| Version | the `version` of the app manifest; an entry in the change log | release | – |

## Safe sequence for one change

1. Take a snapshot labelled "before …". There is no git.
2. Edit the **source** inputs above, in this order: documents before content, content before translations, generator before figures.
3. Generate, then run the check run. It must be all green; never disable a step.
4. Translate the changed strings (export / import) and run the check run again.
5. Build, then run the end-to-end tests.
6. Raise the `version`, write the change-log entry, release, and take a snapshot with the release label.
7. Hand the changed sources back to the Embryo workspace if the change was made on a copy.

## What must not be done

- Editing generated files:
  - the generated sources collection;
  - the generated Vietnamese content strings;
  - the English and Japanese locale files;
  - the generated glossary file;
  - the generated app data;
  - the font subsets;
  - the public notices;
  - the SVG files.
- Renaming or deleting an anchor in the documents.
- Switching off a check, or releasing with the skip-check option.
- Copying tables or figures from CC BY-NC sources (EU-001, EU-007, EU-109, EU-302). Paraphrase and cite.
- Running the API translation, or sending strings to a tool that the user has not approved for this project.

## Hot-patching the built HTML (emergency only)

Plain text can still be patched in the built file, with the limits found in the first ingest:

- The text sits in JavaScript string literals: no raw backtick, `${` or backslash.
- One sentence lives in three places: the Vietnamese record, the English map and the Japanese map.
- Generated parts are not updated: the source back-links, the docs index, the fonts, the notices.
- No check runs, and the next real build overwrites the patch.

With the source available there is no reason left to prefer it over a rebuild, except when no build machine can be reached.

## Open points

- Which machine builds: the original machine (offline toolchain already installed), or a networked machine with Node ≥ 22.22, pnpm ≥ 10, Python 3.12 + fontTools + brotli and the Playwright browsers. Not decided ([Q-EEX-013](../open-questions.md#q-eex-013-machine-that-builds-a-changed-version)).
- The environment script of the original machine points to that machine's tools path. On another machine use the offline setup or a normal installation ([build-and-release](../build-and-release.md#environment)).
- The first build from the export on a fresh machine has not been tried ([Q-EEX-026](../open-questions.md#q-eex-026-build-and-tests-from-the-export-not-verified)).

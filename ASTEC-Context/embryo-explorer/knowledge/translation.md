---
type: explanation
owner: quan-nm2
updated: 2026-12-17
sources: [doc:embryo-explorer-1.1.1, doc:EE-source-export-20261112, doc:EE-README-EXPORT#5, doc:EE-CHANGELOG, doc:EE-D6-i18n, doc:EE-ADR-006, user:quan-nm2@2026-11-12]
---
# Languages and translation

How the English and Japanese text of Embryo Explorer is produced, kept in sync and shown. The built app 1.1.1 was read by static analysis (2.4_Research_H, 2026-11-12, T-20261112-04); the source side was read from the source export (T-20261112-11 part B), not run. Commands and file paths: code repository.

## Languages

- `vi` = original and fallback; `en`, `ja` = translations. i18next: language `vi`, fallback `vi`, one namespace `ui`, empty strings are not returned, parameters `{name}`, no escaping.
- The embedded documents are Vietnamese only; the app does not translate them.
- For ASTEC / TL4 documents the [ASTEC glossary](../../shared/knowledge/glossary/README.md) stays the primary term source.

## Where the strings are

| Set | Keys | Shape |
|---|---|---|
| UI, Vietnamese | 584 | nested object, 38 top-level groups; written by hand, the source language |
| UI, English | 583 | same; lacks only `loc.text` (an empty string in Vietnamese) |
| UI, Japanese | 583 | same |
| Content, Vietnamese | 1,738 translatable strings | the original text lives in the content records; a generated list keys them as `content.<collection>.<id>.<field path>` |
| Content, English | 1,738 | flat map `content.<group>.<id>.<field path>` → string |
| Content, Japanese | 1,738 | same key set as English |

UI groups (Vietnamese key counts): `sources` 74, `frame` 62, `timeline` 50, `svg` 44, `about` 44, `phen` 36, `overview` 22, `nav` 21, `abbr` 20, `gardner` 15, `stage` 14, `kin` 14, `afterD7` 13, `cite` 13, `term` 12, `ask` 12, `glossary` 11, `cryo` 11, `docs` 11, `search` 9, `evidence` 9, `loc` 8, `part` 6, `figure` 5, `read` 5, `severity` 5, `mode` 4, `theme` 4, `lang` 4, `ai` 4, `footer` 4, `license` 4, `strip` 4, `page` 3, `images` 3, `app` 2, `compare` 1, `dev` 1. `svg.<file>` = figure titles, `frame.<name>` = frame captions, `term.<id>` = names of 12 marker / helper parts.

Content keys per group: phenomena 560, milestones 274, parts 238, ask 137, glossary 128, scenarios 80, gardner 63, abbreviations 61, stages 61, carnegie 60, cryo 33, afterD7 22, free 21.

## Which content fields are translated

One rule, shared by the app and the locale tools:

- always: `name`, `plain`, `note`, `population`, `look`, `short`, `long`, `observe`, `decisiveSign`, `framesNeeded`, `detail`, `features`, `hardToDetect`, `detectNotes`, `observation`, `eshre2020`, `ciray2014`, `full`;
- `tl4` only inside `explain`; `text` except inside `num`; `rule` only inside `definition`; `label` only inside `values` or `variants`;
- only strings that contain a letter;
- never: the group `sources`; the fields `cite`, `id`, `docRef`; in `glossary` the fields `vi`, `en`, `ja`, `jaAlt`, `abbr` (the glossary carries its own three languages).

At run time, on a language change the app writes the EN / JA string (or the Vietnamese original when the key is missing) over the field in the content object and rebuilds the search index.

## Translation memory

- Per language, a translation memory holds per key `{srcHash, text, reviewed?, stale?, model?, date?, terms?}`. The EN / JA strings that the app bundles are built from it; only entries whose `srcHash` still matches are used. A generated glossary file holds `{id: {vi, en, ja, jaNote, locked}}` from the glossary collection.
- **Locked terms**: glossary terms whose Vietnamese name has ≥ 3 words and maps one-to-one to en / ja are replaced before translation by a visible placeholder `⟦id|target term⟧` and restored afterwards. Shorter common terms are only given to the translator as a soft glossary.
- **srcHash** = hash of the Vietnamese string plus the target forms of the locked terms it uses. A changed source string or a changed glossary target makes the stored translation invalid.
- **Plan**: every key is `todo` (no entry), `stale` (reviewed entry whose source changed), `keep`, or `orphan`.
- **Run** (the same for the API and for import): protect → translate → compare the placeholder sets (`{x}` and `⟦…⟧`) of input and output, reject on mismatch → unprotect → write the memory.
- **Build of a locale**: entries that are missing, stale or whose `srcHash` differs are left out. The meta `status` = `placeholder` (nothing translated), `partial`, or `translated`.
- **check-i18n**: keys must match, placeholders must match, locked terms must appear verbatim, no Vietnamese diacritics left in en / ja, the meta must match the memory. Missing keys are an error only for a fully translated language; for `placeholder` / `partial` they are a warning and the app shows Vietnamese for those keys.

## Three ways to translate

| Way | Needs | Use |
|---|---|---|
| Through the Claude API | an Anthropic API key in the environment or in a local env file (an IDE auth token is rejected) | translates the delta; a dry run only prints the plan. **Never run successfully on the original machine** (no key) |
| Export package | nothing | writes a package for another machine: batches of strings with their locked terms, the glossary and a suggested model; empty answer files; a system prompt per language; a README; a manifest |
| Import | the filled answers | imports through the same run (placeholder check, srcHash, memory, locale build). A model label records which tool translated; it is shown in the footer and on the About page |

Design: documents D6-i18n and ADR-006 (AI translation at build time) of the Embryo project.

## What happened so far

From the exporter's report §5 and the change log:

| Date (app version) | Tool | Strings en / ja | How |
|---|---|---|---|
| 2026-10-28 (v1.0.2) | ChatGPT, run by the user on another machine | 2,145 / 2,145 at import; 2,106 / 2,142 still carry that label | export package, import with the model label ChatGPT |
| 2026-10-29 (v1.0.4) | Claude Fable 5.1 in an internal Claude Code session | 63 / 63 (frame labels) | export / import |
| 2026-10-29 (v1.1.0) | Claude (internal Claude Code session) | 104 / 104 (abbreviation meanings, UI) | export / import |
| 2026-10-30 (v1.1.1) | Claude Fable 5.1, internal | 16 / 16 new strings + case fixes of symbols and 24 keys | direct edit of the memory |

- Total 2,321 keys per language, `reviewed: false` for all: no expert review yet.
- What was sent to ChatGPT (once, 2026-10-28): the 2,145 Vietnamese app strings (UI labels and educational content text) in batches, with the vi / en / ja glossary of each batch, the system prompt and a README. No patient data, images, keys or personal data (exporter's statement). The PL-BrSE confirmed on 2026-11-12 that this ChatGPT-assisted translation is not a problem ([Q-EEX-021](open-questions.md#q-eex-021-chatgpt-in-the-translation-meta-p8)).

## Coverage in the built app 1.1.1

- Applying the rule above to the content gives 1,738 translatable strings; English misses 0, Japanese misses 0, no orphan keys.
- 184 English and 165 Japanese strings are identical to the Vietnamese original. `Suy luận:` mostly symbols, proper names and numbers (not checked one by one).

## Translation status (meta of each language)

| Field | EN | JA |
|---|---|---|
| `by` | ai | ai |
| `status` | translated | translated |
| `date` | 2026-10-29 | 2026-10-29 |
| `reviewed` / `reviewedKeys` | false / 0 | false / 0 |
| `translatedKeys` / `total` | 2,321 / 2,321 | 2,321 / 2,321 |
| `model` | a "+"-joined list that names the ChatGPT and Claude Fable 5.1 (internal) runs (table above) | same kind of list |

- 2,321 = 583 UI keys + 1,738 content keys.
- The meta date 2026-10-29 differs from the run dates ([Q-EEX-020](open-questions.md#q-eex-020-date-of-the-translation)).
- While `reviewedKeys < total` the app shows the pill "AI translation – not reviewed" and a footer line with model, date and reviewed percentage. A language whose meta is missing or `placeholder` shows Vietnamese with a "Not translated" notice.
- About page: English and Japanese are translated by AI at build time and keep the terms of the glossary (`locked` terms); translating through the API needs an API key.

## Consequences when editing text

1. Change a Vietnamese string (UI string or content text) → generate → the en / ja entries of that key drop out, the language becomes `partial`, `check-i18n` warns, the app shows the Vietnamese text for that key and keeps the "AI translation – not reviewed" notice.
2. Translate the delta: export → translate → import with the model label of the tool; then run the checks.
3. Changing a glossary target term (en / ja column) invalidates every string that uses the locked term.
4. Abbreviations and symbols must keep their case in en / ja (`check-abbr`), e.g. milestone symbols.
5. Size: the locale files are at 443 of 450 KB of their budget ([build-and-release](build-and-release.md#size-budgets-and-secret-scan)); long additions need the budget raised or the text shortened.

## Consequences for translation work in the ASTEC workspace

- The app's EN / JA text is unreviewed AI output: do not quote it as an approved translation. 21 Japanese glossary terms are flagged `unverified` ([Q-EEX-016](open-questions.md#q-eex-016-unverified-japanese-glossary-terms)).
- Do not run the API translation or send strings to a tool the user has not approved for this project.

---
type: reference
owner: quan-nm2
updated: 2026-12-17
sources: [doc:embryo-explorer-1.1.1, doc:EE-source-export-20261112]
---
# Screens and behaviour of Embryo Explorer 1.1.1

Read from the built app 1.1.1 by static analysis, not run in a browser (2.4_Research_H, 2026-11-12, T-20261112-04). What the app is and its version: [system-overview](system-overview.md). Content behind the screens: [content-model](content-model.md), [content-catalogue](content-catalogue.md).

## Routes

The single-file build uses a hash router: every address has the form `#/…`. URL parameters are the state of each page.

| Route | Page | URL parameters |
|---|---|---|
| `/` | Overview: 8 stage tiles, main milestones, stage table, shortcuts | – |
| `/timeline` | Time-lapse Explorer: scenario player 0–170 hpi, time axis, cell-count staircase, "possible phenomena now", nearest milestone, observation-limit simulation | `sc`, `t`, `method` (icsi / ivf), `axis` (hpi / tpnf), `era` (2025 / 2011), `zoom` (all 0–170 / early 0–72 / late 60–170), `interval` (0 / 5 / 10 / 15 / 20 / 30 min), `fp` (focal plane 1–7) |
| `/stage/:stageId` | Stage page — `noan`, `hop-tu`, `phan-cat`, `phoi-dau`, `phoi-nang`, `sau-d7`: interactive figure, layer switches (molecular, HMC style), part list, phenomena, previous / next | `tab`, `exp` |
| `/phenomena` | Library of 42 phenomena with filter and sort | `q`, `g`, `sev`, `sort` |
| `/phenomena/:id` | Phenomenon detail: definition and variants, frame strip, "confused with" + decisive sign, numbers (rate, prognosis), run scenario, compare link | – |
| `/ask` | "What do I see?": stage → observation → candidate phenomena | `st`, `ob` |
| `/compare` | Two scenarios side by side at the same time | `a`, `b`, `t`, `fp`, `interval` |
| `/tools/gardner` | Gardner code builder (e.g. `4AA`), 7 ranking rules, copy code | `code` |
| `/tools/kinetics` | Calculator: enter milestone times → indexes vp, cc2, cc2b, cc3, ecc3, s2, s3, tB−tSB; warns on cc2 < 5 h and on out-of-order input | – |
| `/after-d7` | After D7: 6 implantation steps, Carnegie stage bar CS1–CS23, 14-day line | – |
| `/cryo` | Cryopreservation: 8 steps, KPI, post-warm | – |
| `/glossary` | Glossary (75) and abbreviation table (61) | `q`, `f` |
| `/sources`, `/sources/:id` | Source registry with filters; source detail with back-links | `q`, `region`, `lic`, `read`, `all` |
| `/docs`, `/docs/:file` | Viewer for the 13 embedded Vietnamese documents ([ee-docs-v0-4](external-docs/ee-docs-v0-4.md)) | `a` (anchor) |
| `/about` | About, versions, translation status, licences, testing, how to report an error | `a` |
| `/dev/svg` | Developer gallery of all figures ([figures](figures.md)) | `file`, `size` |
| `*` | Not found | – |

Navigation: main items Overview / Time-lapse / Phenomena / Ask; group "Tools" (Gardner, Kinetics, After D7, Cryo); group "Lookup" (Glossary, Sources, Docs); on mobile a bottom bar with a "More" sheet.

## Shared features

| Feature | Detail |
|---|---|
| Language | `vi` (original), `en`, `ja`; Vietnamese is the fallback; UI strings take parameters in the form `{name}` ([translation](translation.md)) |
| Reading mode | `explain` / `deep` — deep adds P3–P97, RR / OR, ESHRE / Ciray definitions, disagreeing sources |
| Theme | auto / light / dark |
| Search | Ctrl / Cmd + K; fuzzy search (fuse.js) over glossary terms, phenomena, milestones, abbreviations, stages; threshold 0.3, diacritics ignored, max 12 hits; index built at run time |
| Abbreviation linking | Displayed text is scanned at run time; abbreviations, glossary abbreviations and milestone symbols become buttons with tooltip and link |
| Evidence and citation | Evidence badge on every sourced item; citation chip `[source ID · location]` opens a popover with source, licence note, link, values per source |
| AI-translation notice | In `en` / `ja` a pill "AI translation – not reviewed" in header and footer links to `/about?a=translation` |
| Interactive figures | Hover / tap a part → term tooltip; 20 µm scale bar |
| Highlight | `?hl=<id>` flashes the target element for 2 s |

## Persisted state

- Browser storage holds only three settings: `embryo.lang`, `embryo.mode`, `embryo.theme`. Nothing else is stored.
- URL parameters are the state of every page; internal links carry `lang`, `mode`, `t`, `method`, `axis` over. A link copied from the address bar reproduces the view.

## Offline and security

- Content Security Policy of the single file: `default-src 'self'; img-src 'self' data:; font-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; connect-src 'none'; frame-src 'none'; object-src 'none'; base-uri 'none'`. Referrer policy `no-referrer`; page language `vi`.
- The app makes no network request. Outgoing links are plain links that open in a new tab without opener or referrer, to the source URLs.
- The built file holds the app, all content, the translations, the 13 documents, the figures and three fonts. Its internal layout belongs to the code repository.

## Libraries

88 packages (MIT 86, Apache-2.0 1, 0BSD 1): react 19.3.1, react-dom 19.3.1, react-router 8.5.0, radix-ui 1.8.1 (+ 60 `@radix-ui/*`), @floating-ui/react 0.27.20, i18next 26.5.11, react-i18next 17.1.9, fuse.js 7.5.0 (Apache-2.0), tslib 2.8.1 (0BSD). Listed in the app and in `THIRD-PARTY-NOTICES.txt` ([ee-release-1-1-1](external-docs/ee-release-1-1-1.md)).

## Fonts and styles

- Noto Sans (variable 400–700, 77,844 B woff2), Noto Sans JP 400 (139,524 B) and 700 (142,448 B); subsets cut to the characters the app uses; SIL OFL 1.1. Fallback: system UI font, sans-serif.
- Theme colours are variables: base colours (background, surface, text, accent …), 12 evidence colours, 5 severity colours, 27 figure colours. One print style block.

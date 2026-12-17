---
type: explanation
owner: quan-nm2
updated: 2026-12-17
sources: [doc:embryo-explorer-1.1.1, doc:EE-source-export-20261112, doc:EE-README-EXPORT, user:quan-nm2@2026-11-12, user:quan-nm2@2026-11-26]
---
# embryo-explorer: overview

Embryo Explorer is an internal, offline, single-file web app. It teaches TL4 software staff (developers, testers, data annotators) how an IVF embryo develops from Day 0 to Day 7: timing, morphology, and the phenomena to recognise for annotation and for "Detect embryo" models. It is not for patients, not a medical device, and for internal use only ("App: internal use only, no external distribution", About page). No biomedical background is needed.

- Tagline (English): "IVF embryo development D0–D7 – internal visual guide".
- Disclaimers on the About page: internal educational material, no substitute for medical advice or an embryologist's decision; figures are drawings unless marked as real photos; values come from docs v0.4 with their sources; items marked "needs check" were not checked against the original.

The embryology it teaches is in the shared [embryology pages](../../shared/knowledge/domain/embryology/README.md). This scope describes the app itself: what it contains, how its content and translations are produced, how it is checked, built and changed.

## Relation to ASTEC

- Since 2026-11-26: an internal project that belongs to ASTEC and shares the ASTEC context: the [AI policy](../../shared/rules/ai-policy.md), the rules, the glossary (the PL-BrSE, verbatim: "dự án nội bộ thuộc ASTEC, share cùng context ASTEC"; KB-REQ-20261126-1705 #5). It is not a deliverable to ASTEC. Owner and context leader: quan-nm2. See also [project-overview](../../shared/knowledge/project-overview.md).
- Two earlier statements of 2026-11-12 are superseded and kept as history in [decisions](decisions.md).
- For ASTEC / TL4 terms, the [ASTEC glossary](../../shared/knowledge/glossary/README.md) stays the primary term source; the app's own names and translations are candidates only.

## Source of truth

- The app was built in a separate workspace, the **Embryo workspace**, outside the ASTEC workspace. It stays the source of truth. The ASTEC workspace must not open it; data from there is requested with a prompt that the user pastes into a session of the Embryo workspace (the PL-BrSE, 2026-11-12).
- What the context describes was read from two packages of the same state: the release v1.1.1 and the source export of 2026-11-12 ([external-docs](external-docs/README.md)).
- Inside the project, the scientific documents (docs v0.4) and the source register come first; the app content follows them. Every number and definition in the content needs a citation and a reference to an anchor in the documents, and the checks that enforce this block the build and are never switched off.
- A copy edited outside the Embryo workspace must be handed back, or the two diverge.

## Main functions

| Function | What it does |
|---|---|
| Overview | 8 stage tiles, main milestones, stage table, shortcuts |
| Time-lapse Explorer | Plays a development scenario from 0 to 170 hpi with a time axis, cell-count staircase, the phenomena possible at that time, the nearest milestone, and a simulation of the observation limit |
| Stage pages | Interactive figure of each stage with layers, part list, phenomena |
| Phenomena library | 42 phenomena with filter, detail page, "confused with" and the decisive sign |
| What do I see? | From a stage and an observation to the candidate phenomena |
| Compare | Two scenarios side by side at the same time |
| Tools | Gardner code builder, kinetics calculator, after D7 (implantation, Carnegie stages), cryopreservation |
| Lookup | Glossary and abbreviations, source registry, viewer for the 13 embedded documents |
| About | Versions, translation status, licences, testing, how to report an error |

Every sourced item shows its evidence mark; values carry a citation chip that opens the source. The screens in detail: [app-screens](app-screens.md). Content: [content-model](content-model.md), [content-catalogue](content-catalogue.md), [figures](figures.md).

## Content of app 1.1.1

| Group | Count |
|---|---|
| Stages | 10 |
| Milestones | 37 |
| Parts (structures in figures) | 47 |
| Phenomena | 42 |
| Gardner items | 21 |
| Glossary terms | 75 |
| Sources | 558 (41 cited) |
| Carnegie stages | 23 |
| Scenarios | 13 (217 keyframes) |
| Implantation steps | 6 |
| Cryo steps | 8 |
| "Ask" observations | 26 |
| Look-alikes | 7 |
| Abbreviations | 61 |
| Real images | 0 |

- **Evidence marks** used by the app (keep them when quoting): ✔ `verified` (source read), ⚠ `needs-check`, 🔶 `conflict` (sources disagree), ✖ `contradicted` (old value corrected).
- Evidence level of the content items: needs-check 95, verified 94, conflict 18. Roughly half of the statements were not checked against the original source by the authoring workspace.
- Source IDs use seven prefixes: JP, EU, US, INT, VN, DS, IMG ([sources registry](../../shared/knowledge/domain/embryology/sources-registry.md)).
- Figures are drawings made by a generator, not real embryo photos: 44 figure files with 90 frames.

## Languages

Vietnamese is the original. English and Japanese are AI translations, not reviewed by an expert (0 of 2,321 strings reviewed). The embedded documents exist in Vietnamese only. Detail: [translation](translation.md).

## Technology

- One HTML file that works offline. The app never calls the network at run time and uses no CDN.
- Stack: Vite 8 + React 19 + TypeScript 7 + Tailwind v4, bundled into one file (vite-plugin-singlefile), no source map. Content in 15 collections validated with Zod at build time. Documents rendered with markdown-it. Figures from a Python generator. Fonts cut to the characters used, with fontTools. Tests: vitest and Playwright.
- No git in the project (company policy: a global post-commit hook logs commits). History = zip snapshots and change logs.

## Version in delivery

| Item | Value |
|---|---|
| App version | 1.1.1 |
| Build date | 2026-10-30 |
| Docs version / hash | v0.4 / `4f5cc4311eff` (documents dated 2026-10-27) |
| Content hash | computed at run time: FNV-1a 32-bit over the serialised content |
| Build target | `single` (one HTML file, offline). The code also knows `static` and `local` |
| Test statement (About page) | Playwright: Chromium, Edge, WebKit, mobile emulation, dark mode, reduced motion, print. Not tested on real iPhone / iPad / Mac or Firefox |

## Verification status

- **Exporter's status** for this state (2026-10-30): the check run with 11 steps green; e2e 371 pass / 37 skip / 0 fail. Reported by the exporter, not re-run ([quality-and-tests](quality-and-tests.md)).
- **Not verified in the ASTEC workspace:** no build or test was run from the source export (no Node toolchain there). The built app was analysed statically, not run in a browser.
- **Editability:** with the source export the app can be edited and rebuilt properly; the missing parts (installed packages, generated files, toolchain binaries) can be re-created. Not verified by a build. The first verdict (built file alone not enough) is superseded ([decisions](decisions.md)).

## Not described in this context

- The research notes (47 files) and the design and review documents of the Embryo workspace are not summarised. ⚠️ Tables in the research notes R01\*, R02\*, round2/R2-01\*, R2-02\* were not compared with their CC BY-NC originals: internal reading only ([Q-EEX-012](open-questions.md#q-eex-012-research-note-tables-against-cc-by-nc-originals)).
- How each screen is implemented in code. That belongs to the code repository.

## Dependencies on other scopes

- No interface with another scope. The app's embryology content is the source of the shared [embryology pages](../../shared/knowledge/domain/embryology/README.md), which TL4 and AI work read.
- The TL4 label names in the app are a proposal of the Embryo project, not an agreed TL4 scheme ([Q-EEX-014](open-questions.md#q-eex-014-tl4-label-names-in-the-app)).

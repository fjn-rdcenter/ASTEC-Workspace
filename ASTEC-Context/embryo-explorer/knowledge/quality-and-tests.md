---
type: reference
owner: quan-nm2
updated: 2026-12-17
sources: [doc:EE-source-export-20261112, doc:EE-README-EXPORT#1, doc:EE-README-EXPORT#6, doc:EE-CHANGELOG, doc:embryo-explorer-1.1.1]
---
# Quality and tests

The safety net of Embryo Explorer, read from the source export (app 1.1.1) by 2.4_Research_H on 2026-11-12 (T-20261112-11 part B). **Not run in the ASTEC workspace.** Commands and test file names: code repository.

## Results reported by the exporter

For the state of app 1.1.1 (exporter's report §1):

- The check run: 11 steps green on 2026-10-30 08:04.
- End-to-end tests: **371 pass / 37 skip / 0 fail** (2026-10-30).

Neither was re-run in the ASTEC workspace ([Q-EEX-026](open-questions.md#q-eex-026-build-and-tests-from-the-export-not-verified)).

## The check run: 11 blocking steps

| # | Step | Checks |
|---|---|---|
| 1 | validate | schemas of all content collections |
| 2 | check-citations | document anchors, cited sources, licence / read-level rules, cross-links |
| 3 | check-facts | every number of the content occurs in the documents at its anchor |
| 4 | check-svg | figure structure and geometry, terms, scenarios, windows |
| 5 | build-docs | documents render, anchors, size budget |
| 6 | check-licenses | images and fonts; writes `ATTRIBUTION.md` |
| 7 | check-i18n | locale keys, placeholders, locked terms, meta |
| 8 | check-abbr | abbreviation dictionary coverage, symbol case in en / ja |
| 9 | typecheck | TypeScript |
| 10 | lint | Biome lint and format |
| 11 | test | unit tests (vitest) |

- All steps run even after a failure, and a summary is printed. When everything is green a check-ok marker is written (date + step names); otherwise the marker is removed and the run fails.
- The marker is the gate for a release and for milestone snapshots ([build-and-release](build-and-release.md)).
- Details of steps 1–8: [content-pipeline](content-pipeline.md), [translation](translation.md).

## Unit tests (vitest)

- They run in a Node environment and cover three areas: the build and check scripts (9 test files), the script library (6), and the app (13: content, schema, About metadata, documents, source back-links, timeline logic and windows, kinetics, tools, abbreviations, smoke).
- One test of the size and secret check contains a fixed fake string in API-key form, used to test the leak detector. It is not a credential (policy scan, [ee-release-1-1-1](external-docs/ee-release-1-1-1.md)).

## End-to-end tests (Playwright)

- They run against the built single file, opened from disk. Every request that is not a local file, `data:` or `blob:` is recorded and aborted, and the tests assert zero network requests. So the build must come first.
- **Browsers tested:**
  - Chromium (Desktop Chrome);
  - WebKit (Desktop Safari);
  - mobile emulation (Pixel 7);
  - Microsoft Edge when it is installed. Edge runs only the single-file, shell and i18n specs.

  Locale `vi-VN`, timeout 30 s, fully parallel.
- **Not tested:** Firefox (not part of the offline package).
- **17 specs:**
  - 10 functional areas: single file, shell, i18n, figure, figure variants, timeline, phenomena, glossary, sources and documents, tools;
  - 7 regression sets per release: v1.0.1, v1.0.3, v1.0.4, v1.1.0, v1.1.1, v1.1.1 abbreviations, v1.1.1 stage.
- Accessibility: axe (`@axe-core/playwright`) is a development dependency. The change log reports axe runs in light and dark themes and with reduced motion.
- The components carry test IDs for these tests (visible in the built file).
- The About page states the tested set as: Chromium, Edge, WebKit, mobile emulation, dark mode, reduced motion, print ([system-overview](system-overview.md#version-in-delivery)).

## At the end of the build

The size check (budgets, plus a scan for strings in API-key form) fails the build on a violation ([build-and-release](build-and-release.md#size-budgets-and-secret-scan)).

## Not covered

Stated in the About page text and in the exporter's report §6:

- No test on real iPhone, iPad or Mac devices, on Firefox, or with screen readers (NVDA, VoiceOver).
- No expert review of the scientific content or of the en / ja translations ([Q-EEX-017](open-questions.md#q-eex-017-expert-review-of-the-content-and-translations)).
- Known test debt: 4 fixed waits (`waitForTimeout`) in the end-to-end tests ([Q-EEX-027](open-questions.md#q-eex-027-fixed-waits-in-the-end-to-end-tests)).

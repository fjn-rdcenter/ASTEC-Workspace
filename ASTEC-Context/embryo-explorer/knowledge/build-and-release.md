---
type: explanation
owner: quan-nm2
updated: 2026-12-17
sources: [doc:EE-source-export-20261112, doc:EE-README-EXPORT, doc:EE-OFFLINE-TOOLCHAIN, doc:EE-VERSIONS, doc:EE-CLAUDE-md]
---
# Build and release

How Embryo Explorer is installed, generated, built and released. Read from the source export (app 1.1.1) by 2.4_Research_H on 2026-11-12 (T-20261112-11 part B). **Nothing here was run in the ASTEC workspace** (no Node installed there). The behaviour is quoted from the source and from the exporter's report §2. Exact commands, scripts, paths and environment variables: code repository.

## Project rules stated in the source

The project conventions of the Embryo workspace say:

- The deliverable is one HTML file (the main build). The app never calls the network at run time; no CDN.
- Source of truth: the documents `embryo-development` and the source register SOURCES. Every number and definition in the content needs a citation and a reference to an existing document anchor. The checks block the build and must not be switched off ([content-pipeline](content-pipeline.md)).
- Figures: change the generator, never the SVG files by hand.
- CC BY-NC sources (EU-001, EU-007, EU-109, EU-302): paraphrase and cite only.
- No git (company policy); history by zip snapshots. No package is added directly on the offline machine: new libraries go through the toolchain seed and a new toolchain export.
- A milestone closes with a green check run, build and end-to-end run, a change-log entry, and a snapshot.

## Toolchain

| Tool | Version on the original machine | Required |
|---|---|---|
| Node.js | v24.22.1 (portable zip) | ≥ 22.22 |
| pnpm | 10.34.9 | ≥ 10 |
| Python | 3.12.6 + fontTools 4.67 (+ brotli) | for the font subsetting (part of the generate step) and the figure generator (standard library only) |
| Playwright browsers | chromium-1248, webkit-2370; Edge if installed | for the end-to-end tests |
| Windows `tar.exe` (bsdtar) | Windows 10 or later | the release writes its zip with it |

Resolved package versions (version list of the Embryo workspace): react 19.3.1, react-dom 19.3.1, react-router 8.5.0, radix-ui 1.8.1, @floating-ui/react 0.27.20, i18next 26.5.11, react-i18next 17.1.9, fuse.js 7.5.0; development: vite 8.3.5, vite-plugin-singlefile 2.3.4, typescript 7.0.2, tailwindcss 4.3.3, @tailwindcss/vite 4.3.3, vitest 5.0.5, @playwright/test 1.64.1, @axe-core/playwright 4.14.0, @biomejs/biome 2.6.3, zod 4.6.7, yaml 2.9.1, markdown-it 15.0.3, gray-matter 4.0.3, subset-font 2.9.0, tsx 4.23.15, @anthropic-ai/sdk 1.3.0. Lint and format: Biome.

## Environment

- The original machine has no registry access. Its toolchain lives in a tools folder of the project; the binaries were not exported. Each shell loads an environment script that sets the paths to the portable Node and pnpm, the Playwright browsers, the offline package store, offline mode, the font originals, and the proxy setting.
- ⚠️ The environment script of the original machine contains that machine's absolute tools path. On another machine the offline setup script rewrites it, or it is not needed when Node, pnpm and Python are installed normally (the font subsetting then falls back to the font originals in the project).
- **Offline toolchain package**: built on a networked machine. It holds the Node zip, pnpm, the package store from the toolchain seed, the Playwright browsers, the Python wheels, the Noto fonts and the version list (0.7–1 GB), and is installed on the offline machine with a verify step (offline toolchain guide §1–§3). A new library = edit the toolchain seed and the app manifest, then export again without browsers; never add a package on the offline machine.

## Steps

| Step | What it does |
|---|---|
| Install | restores the packages from the lock file (offline on the original machine) |
| Generate | figures → content → locales → third-party notices → documents → font subsets; fills the generated files, locales, notices and fonts |
| Development server | generate, then Vite (static target, browser router) |
| Build (main product) | generate → bundle with the `single` target → rename the output to `embryo-explorer-v<version>.html` → size check |
| Other targets | `static` (development only) · `local` (local variant with "Open in VS Code" links) |
| Check run | 11 blocking steps; writes the check-ok marker when all are green ([quality-and-tests](quality-and-tests.md)) |
| Unit / end-to-end tests | vitest · Playwright on the built single file (needs the build first) |
| Release | needs the check-ok marker; builds `single`, copies it to the releases folder as `embryo-explorer-v<version>.html`, writes the zip (HTML + `ATTRIBUTION.md` + `THIRD-PARTY-NOTICES.txt`) and `SHA256SUMS.txt`, keeps the 3 newest versions |
| Snapshot | zips the project into the backups folder (replaces git) |

## Build targets

| Target | Router | Script CSP | Output | Use |
|---|---|---|---|---|
| `single` | hash (`#/…`) | `'self' 'unsafe-inline'` | one HTML file, all assets inlined (inline limit 100 MB, single-file plugin) | the product handed to readers |
| `static` | browser | `'self'` | a static site | development only |
| `local` | browser | `'self'` | a local site | local viewing with VS Code links (only this target puts the repository root into the docs index) |

CSP for all targets: `default-src 'self'; img-src 'self' data:; font-src 'self' data:; style-src 'self' 'unsafe-inline'; connect-src 'none'; frame-src 'none'; object-src 'none'; base-uri 'none'`, plus the script CSP of the target. It is inserted only at build time. The CSP of the delivered file: [app-screens](app-screens.md#offline-and-security).

## What ends up in the version line

- App version = the `version` of the app manifest. It also names the output file and the release files.
- Build date = the day of the build. So a rebuild of unchanged source is **not byte-identical** to the released file.
- Docs version and hash come from the docs index ([content-pipeline](content-pipeline.md#building-the-documents)). The content hash is computed in the app from the content data (FNV-1a 32-bit).

## Size budgets and secret scan

Run at the end of every build:

- Single file: warning above 6 MB, error above 8 MB.
- SVG data: error above 400 KB.
- Budgets: CSS without fonts 120 KB, fonts as base64 800 KB, content data 600 KB, documents HTML 500 KB, locales 450 KB.
- The build also fails when the bundle contains a string in Anthropic-API-key form.
- Exporter's note: the locales are at 443 of 450 KB (exporter's report §6).

## Fonts

- The subsetting reads only the two font originals Noto Sans (variable width and weight) and Noto Sans JP (variable weight).
- It collects every character used in the content, the locales, the app source, the documents and SOURCES.
- It writes three woff2 files: Noto Sans variable 400–700, Noto Sans JP 400, and Noto Sans JP 700 when the regular file is ≤ 350 KB. A small font list goes with them.
- It is skipped when the character set is unchanged.
- Current subsets: 1,095 Latin / Vietnamese characters, 934 Japanese characters. New characters are picked up automatically at the next generate step.
- Of the 10 font originals in the project (+ OFL licence), the app uses only these two.

## History without git

- There is no repository: company policy (a global post-commit hook logs commits).
- The snapshot zips the project into the backups folder. It excludes the toolchain, build output, env files and key files, and keeps 20 snapshots. It can list, diff, and restore into an empty folder.
- A milestone label is refused unless the check-ok marker is newer than every source file.
- Change log: the app change log, plus earlier change logs per milestone.

## Open points

- Not verified: that install, generate, build, check run and end-to-end tests pass from this export on a fresh machine. The exporter states the check run (11 steps) green and e2e 371 pass / 37 skip / 0 fail on 2026-10-30 (exporter's report §1) ([Q-EEX-026](open-questions.md#q-eex-026-build-and-tests-from-the-export-not-verified)).
- Which machine builds a changed version ([Q-EEX-013](open-questions.md#q-eex-013-machine-that-builds-a-changed-version)).
- Internal identifiers in the source (machine name, gateway host, Windows account path) are not secrets and are not repeated here ([ee-release-1-1-1](external-docs/ee-release-1-1-1.md)).

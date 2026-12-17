# ASTEC context

This repository holds the ASTEC project context for Claude Code and the project team. The structure, conventions, and workflow are described in the `docs/` folder of the ctxpack plugin.

- Current version: `VERSION`.
- Changes by version: `CHANGELOG.md`.
- Tool configuration (scopes, ID prefixes, always-read files): `ctxpack.json`.

## Scopes

<!-- ctxpack:scopes:start -->
| Scope | ID prefix | Owner | Context leader | Repo code |
|---|---|---|---|---|
| `astec-ai` | `AAI` | AIIC | hoc-nt | astec-ai-rd-adapter |
| `embryo-explorer` | `EEX` | quan-nm2 (internal ASTEC project, shares the ASTEC context) | quan-nm2 | Embryo Explorer (separate Embryo workspace) |
| `image-intelligence` | `IMG` | Viewer: Khối 3. Other parts not confirmed | huy-nv2 | Viewer, Engine, Transfer, EMR API, Installer |
| `lifewhisperer` | `LW` | AIIC | huy-nv2 | lifewhisperer-module |
| `tl4` | `TL4` | Khối 3 (app, UI) + AIIC (XYZ motor, image processing), split by function | quan-nm2 | TL-4 CCM CHRONOS |
<!-- ctxpack:scopes:end -->

## Contributing

Every change goes through a PR into `main`. Run `/ctxpack:check` before you open the PR. Do not put a `CLAUDE.md` file in this repository.

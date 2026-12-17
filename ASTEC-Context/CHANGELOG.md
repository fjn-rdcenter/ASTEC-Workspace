# Changelog

Each version lists its changes with a scope label, `[shared]` or `[<scope>]`. A change that renames, moves, or deletes a file in `always_read` also carries `[BREAKING]`. Newest first.

## Unreleased

- [shared] Add development PC configuration of 5 products (DEV-PC) in knowledge/external-docs; record the TL-4 Qt version conflict (6.9.3 / 6.10.2 / 6.9.1)
- [shared] Add rule context-changes and template context-change-request: members only read, send requests with [USER] / [DOC] / [CODE] labels to the context leader, who opens the PR
- [shared] Add Viewer, Engine and Transfer database file names to the cross-system investigation how-to
- [shared] Update the TL4 AIIC design documents line in system-overview to rev 0.04
- [shared] Fix a broken link in domain/embryology/index.md
- [shared] Add editions and dates of TL4 vendor documents, slice imaging and Embryo Pod to the external documents register
- [tl4] Restore the power-off order and other dropped facts of the TRANSPORT notes
- [tl4] Update the BD / DD revision history to rev 0.04 (2026-11-26, internal only) in aiic-basic-design, system-overview and C-92, C-93
- [tl4] Restore the library steps and Copilot environment names in env-setup; rewrite C-55 with all three Qt versions
- [tl4] Add the internal conflicts of DSD0011 (pressure changeover delay 5 min vs 1 min) with a pointer to C-71; rewrite C-69 and C-70 at behaviour level
- [tl4] Add back-references to design-vs-software conflicts in 17 external document pages
- [image-intelligence] Add the database file names (Viewer database.sqlite3, Engine database400.sqlite3, Transfer database_transfer.sqlite3) to internal-channels and engine-settings
- [image-intelligence] Add the old Viewer build-PC setup guide (VW-INSTALL) as viewer-install-guide-old
- [image-intelligence] Add component facts from the old index to system-overview (CNTK 2.3, EMR API FastAPI, Transfer mails, WiX v4 installer)
- [embryo-explorer] Add scope embryo-explorer (prefix EEX; owner and context leader quan-nm2; internal ASTEC project, code in the separate Embryo workspace)
- [embryo-explorer] Migrate the Embryo Explorer app knowledge from KB 2026.12.02-05: system overview, decisions, open questions Q-EEX-001…027, app screens, content model and catalogue, figures, content pipeline, translation, quality and tests, build and release, how-to change and rebuild, external docs (release 1.1.1, docs v0.4)

## 2026.12.10-01 (2026-12-10)

- [shared] Init context repo with profile astec
- [shared] Migrate rules
- [shared] Migrate glossary
- [shared] Migrate project and system overview
- [shared] Migrate interfaces
- [shared] Migrate registers
- [shared] Migrate domain and howto
- [image-intelligence] Migrate scope knowledge
- [shared] Add FJS templates
- [astec-ai] Migrate model pages and time axis
- [astec-ai] Migrate timeline, roadmap, targets and customer Q&A
- [astec-ai] Migrate research, bovine evaluation, model explanation and overview
- [tl4] Migrate external documents and design-vs-software list
- [tl4] Add scope README and open questions
- [tl4] Migrate topics, decisions and overview
- [lifewhisperer] Migrate external documents, overview and open questions

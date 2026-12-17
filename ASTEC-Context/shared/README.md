# Shared

Content shared by every ASTEC scope. Put content here only when two or more scopes need it.

## Always read

These files are loaded into every Claude Code session (the list comes from `ctxpack.json`):

<!-- ctxpack:always-read:start -->
- `README.md`
- `shared/README.md`
- `shared/rules/ai-policy.md`
- `shared/knowledge/glossary/core.md`
<!-- ctxpack:always-read:end -->

## Answering from the context

- Source priority: documents the user provides, then the current conversation, then this context, then inference only when it cannot be avoided ([knowledge/README.md](knowledge/README.md#source-priority)).
- Sources disagree: say so in the first sentence. Give each value with its source and date, and the open question or conflict ID. Do not pick one unless a recorded decision picks it.
- Mark every inference `Suy luận: ...` / `推測: ...`. Keep Fact, Assumption and Recommendation apart.
- A model page lists the conflicts of its own sources. Check the open questions of the scope and the timeline for conflicts between reports.
- Answer what was asked. Leave out rules and details that the question does not need.

## When you need

| When you need | Open |
|---|---|
| AI, translation, and document rules | `rules/README.md` |
| To correct or add to the context (members only read it) | `rules/context-changes.md` |
| VI, JA, and EN terms | `knowledge/glossary/README.md` |
| Parties, the AIIC and Khối 3 teams, who owns what | `knowledge/project-overview.md` |
| System blocks and the TL4 → NAS → Engine → Viewer flow | `knowledge/system-overview.md` |
| The contract between two scopes | `knowledge/interfaces/README.md` |
| Customer requests, meeting minutes, open questions, source documents | `registers/README.md` |
| Document templates, FJS Excel templates | `templates/README.md` |

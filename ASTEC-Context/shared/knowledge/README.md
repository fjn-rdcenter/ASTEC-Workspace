# Knowledge (shared)

| File or folder | Content | Read when |
|---|---|---|
| `glossary/` | VI, JA, and EN terms by group. `glossary/core.md` is always loaded | You need a term that is not in `core.md` |
| `project-overview.md` | Parties, AIIC and Khối 3, ProjectID, ownership, OpenProject projects | You need to know who does what and who approves |
| `system-overview.md` | TL4 blocks and flows, Image Intelligence components, AI models, versions | The task touches several blocks |
| `interfaces/` | Contracts between two scopes | The task touches the boundary with another scope |
| `domain/` | Embryology, annotation methods, clinic data structure, AI R&D process | You need business or scientific background |
| `howto/` | Shared procedures, such as investigating an issue across parts | You investigate or operate across parts |
| `external-docs/` | Summaries of external documents that cover several products, such as the development PC configuration | You set up a developer PC or need the tool versions of a product |

## Not in this context

- Claude productivity report of the 4 teams: moved to its own area in KB 2026.11.11-02 and not migrated here. The 50 % / 35 % automation thresholds are no longer used (dropped by decision of 2026-11-11).

## Source priority

Which source to trust, in this order:

1. Documents and files the user provides.
2. Information stated in the current conversation.
3. This context.
4. Inference, only when it cannot be avoided.

- Never fill a gap with general knowledge in silence. Mark every inference: `Suy luận: ...` or `推測: ...`. Say when confidence is low.
- Never invent specifications, parameter values, workflows, UI behavior, requirements, AI results, meeting decisions, names or responsibilities.
- Short references: `(TL4 - 3.5)` or `(DocumentShortName - Section)`.

When two sources disagree and one must be chosen:

1. A source that can be checked (a document, the delivered software).
2. A dated statement of a person (`user:<account>@<date>`).
3. An inference.

Within the same kind, the newer source wins and the older one stays as history. Record the conflict in the open questions of the scope or of `shared/`, and ask the owner of that part ([project-overview.md](project-overview.md)).

### Software versus old design

For the behavior of the software, the latest delivered source wins over the old design documents. The old customer designs (Pulstec and ASTEC specifications, manuals) are background and terminology. When they differ from the software, record the difference. Do not treat it as a software bug.

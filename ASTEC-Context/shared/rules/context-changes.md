---
id: SH-RULE-CHANGE
title: How members request a change to the context
owner: quan-nm2
status: draft
version: 0.1
updated: 2026-12-15
sources: [doc:astec-kb-member-CLAUDE-template, doc:ctxpack-howto-contribute-context-change]
---
# How members request a change to the context

This rule applies to every ASTEC member and to the Claude Code sessions they run. It replaces the "New facts or corrections" part of the old member `CLAUDE.md` template. This repository has no `CLAUDE.md` file, so the rule lives here.

## Members read, they do not edit

- A member **only reads** the context. Do not edit the context directly: not the `context/` copy in a project repo (the scope guard blocks it), and not this repository.
- When the context is wrong, incomplete or out of date, write a **change request** and send it to the context leader of the scope.
- A Claude Code session that finds wrong context writes the request for the member. It does not edit the context.

## Write the change request

Use the template [context-change-request.md](../templates/context-change-request.md).

1. **One fact per line.** Each line starts with the label of its source:

	| Label | The fact comes from | Add |
	|---|---|---|
	| `[USER]` | A person stated or confirmed it | Account and date, for example `quan-nm2 2026-12-15` |
	| `[DOC]` | A document | Document code or file name and section, sheet or cell |
	| `[CODE]` | The delivered software, read or run | Software version, and the behaviour observed. The code location goes to the code repo, not into the context |

	An inference that nobody has confirmed goes only under **Open points**, marked `Inference:` (`Suy luận:`). It is never a fact line.
2. **Write the context version you read**: the content of `VERSION` (in a project repo, `context/VERSION` or the version in the context section of its `CLAUDE.md`), for example `context 2026.12.10-01`.
3. Name the page you want changed, and quote the current text when you correct it.
4. Never write credentials or class A data in a request ([ai-policy.md](ai-policy.md)). Use `[MASKED]`.

## Send it to the context leader of the scope

| Scope | Context leader |
|---|---|
| `shared/` | huy-nvq |
| `tl4` | quan-nm2 |
| `image-intelligence` | huy-nv2 |
| `lifewhisperer` | huy-nv2 |
| `astec-ai` | hoc-nt |

The table follows [project-overview.md](../knowledge/project-overview.md) and the scope table in the root `README.md`. When the two differ, the root `README.md` wins.

## Who opens the PR

The process changed with this repository: the old knowledge base had no PRs, and the context leader edited the pages after a request. Now every change goes into the repository through a PR.

- **The context leader of the scope** turns the request into a change and opens the PR. A member opens a PR only when the context leader asks for it.
- Reviewers come from `CODEOWNERS`: today `@team-leads` for every folder.
- Target branch: `main` of ASTEC-Workspace. Until the context branch `feat/context` is merged into `main`, the target is `feat/context`.
- The context leader converts the source labels into the page frontmatter: `[USER]` → `user:<account>@<YYYY-MM-DD>`, `[DOC]` → `doc:<code>#<section>`. A `[CODE]` fact is written as behaviour of the delivered software.
- A member who cannot reach the context leader opens an issue in the ASTEC-Workspace repository with the same request text.

How to make and check the change: `howto-contribute-context-change.md` in the `docs/` folder of the ctxpack plugin.

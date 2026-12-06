---
name: agents-md
description: Create, update, or prune minimal AGENTS.md files. Use when authoring, editing, auditing, or compressing AGENTS.md or CLAUDE.md.
---

Every line in `AGENTS.md` is loaded on every turn. Only add instructions that prevent mistakes the agent would otherwise make.

## Keep only high-signal context
- **Non-discoverable commands:** exact setup, test, lint, build, or release commands (package manager, filters, custom scripts).
- **Invariants & landmines:** hard constraints, generated-file warnings, and non-obvious workflow rules.
- **Crisp pointers:** short routing hints telling the agent *when* to read scoped docs, skills, or nested `<dir>/AGENTS.md` files.

## Cut ruthlessly
- **No repo tours:** omit directory trees, stack overviews, and anything obvious from manifests, `README.md`, or CI configs.
- **No linter duplication:** let linters and formatters enforce code style.
- **No no-ops:** delete any sentence that doesn't change behavior relative to the model's defaults (e.g., "write clean code", "handle errors").
- **Stay minimal:** target under 50 lines at the root; move narrow rules to skills or nested `AGENTS.md` files.

## Workflow
1. Read repo manifests, CI workflows, and existing `AGENTS.md` / `CLAUDE.md` before writing; verify every command exists.
2. When updating, resolve contradictions and delete stale or redundant rules before adding new ones.
3. If `CLAUDE.md` is also needed, symlink `CLAUDE.md -> AGENTS.md` instead of duplicating.

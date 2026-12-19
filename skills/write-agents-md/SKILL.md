---
name: write-agents-md
description: Create, update, or prune minimal AGENTS.md files. Use when authoring, editing, auditing, or compressing AGENTS.md or CLAUDE.md.
---

# AGENTS.md

Every line in `AGENTS.md` loads every turn; keep only rules that prevent mistakes.

1. Read repository manifests, CI workflows, and existing `AGENTS.md` or `CLAUDE.md` files first, and verify every command exists.
2. When updating, resolve contradictions and delete stale or redundant rules before adding new ones.
3. Symlink `CLAUDE.md` to `AGENTS.md` when both are needed.

- Include exact non-discoverable setup, test, lint, build, or release commands with their package manager, filters, and custom scripts.
- Include invariants, generated-file warnings, non-obvious workflow rules, and pointers saying when to read scoped documents, skills, or nested `<dir>/AGENTS.md` files.
- Omit directory trees, stack overviews, facts in manifests, `README.md`, or CI configs, linter or formatter style rules, and no-ops such as "write clean code" or "handle errors".
- Target under 50 lines at the root; move narrow rules to skills or nested `AGENTS.md` files.

Finish when every command is verified, no rule duplicates manifests or linters, and every line changes behavior.

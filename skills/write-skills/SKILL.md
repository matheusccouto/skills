---
name: write-skills
description: Use when deciding whether a skill should exist, creating, auditing, editing, merging, or retiring skills. Not for general prose, AGENTS.md, CLAUDE.md, or syncing upstream skill packages.
---

# Write skills

## Decide

- Skip creating a skill when the base model already solves the task, the task is a one-off, or a linter, hook, or script can enforce the rule.
- Put repo-wide invariants and short file indexes in `AGENTS.md`.
  Put on-demand workflows, domain gotchas, output templates, and tool wrappers in skills.
- Update or merge an existing skill when one already covers the same job, because overlapping skills degrade compliance.
- Ground every skill in observed failures, user corrections, or real artifacts; never invent one from model priors.

## Design

Invoke `write-for-agents` for prose, context pointers, and progressive disclosure.

- Pick a self-descriptive hyphen-case `name` matching the directory, because some clients hide descriptions in the initial catalog.
- Write a single-line `description` with triggering conditions, symptoms, and negative boundaries only.
  Omit workflow summaries from `description`, because agents treat them as shortcuts and skip `SKILL.md`.
- Restrict YAML frontmatter to standard keys: `name`, `description`, `license`, `compatibility`, `metadata`, and `allowed-tools`.
- Omit `README.md`, `CHANGELOG.md`, and unused directories from the skill folder.
- Keep `## Gotchas` inside `SKILL.md`, because agents will not open `references/` for a trap they do not expect.
- Keep `references/` one level deep from `SKILL.md`.
- Add `scripts/` only for deterministic work.
  Write standalone Python scripts with PEP 723 `# /// script` headers for `uv run`, or call published CLIs with pinned `uvx`.
  Make scripts non-interactive with concise stdout.

## Verify

1. Confirm the base model fails a realistic task without the skill.
2. Run a fresh subagent with no conversation history to audit `SKILL.md` for undefined terms, ambiguities, and no-ops.
   Have it test trigger prompts against near-miss non-triggers.
3. Run `unslop` or `riff` on prose-heavy skills when available.

## Maintain

- Append observed failures to `## Gotchas`.
- Move repeated mechanical rules into linters, hooks, or scripts, and delete the replaced prose.
- Retire skills built for model limitations once newer models pass without them.

---
name: write-skills
description: Create, audit, edit, merge, or retire skills, and decide whether a skill should exist.
---

# Write skills

## Decide

- Skip creating a skill when the base model already solves the task, the task is a one-off, or a linter, hook, or script can enforce the rule.
- Put repo-wide invariants and short file indexes in `AGENTS.md`.
  Put on-demand workflows, edge cases, output templates, and tool wrappers in skills.
- Update or merge an existing skill when one already covers the same job, because overlapping skills degrade compliance.
- Ground every skill in observed failures, user corrections, or real artifacts; never invent one from model priors.

## Design

Invoke `write-for-agents` for prose, context pointers, and progressive disclosure.

- Pick a self-descriptive hyphen-case `name` matching the directory, because some clients hide descriptions in the initial catalog.
- Write a single-line `description` with positive triggering conditions and symptoms only.
  Omit workflow summaries from `description`, because agents treat them as shortcuts and skip `SKILL.md`.
- Restrict YAML frontmatter to standard keys: `name`, `description`, `license`, `compatibility`, `metadata`, and `allowed-tools`.
- Keep only `SKILL.md` and required resource directories such as `scripts/`, `references/`, `assets/`, or `agents/`; omit `README.md`, `CHANGELOG.md`, and unused folders.
- Keep non-obvious traps and caveats inside `SKILL.md`, because agents will not open `references/` for a failure they do not expect.
- Keep `references/` one level deep from `SKILL.md`.
- Add `scripts/` only for deterministic work.
  Write standalone Python scripts with PEP 723 `# /// script` headers for `uv run`, or call published CLIs via `uvx`, pinning package versions when output must stay fixed.
  Make scripts non-interactive with concise stdout.

## Verify

1. Confirm the target task fails on the baseline without the skill, or on the prior skill before an edit, and passes with the updated skill.
2. Run a fresh subagent with no conversation history to audit `SKILL.md` for undefined terms, ambiguities, and no-ops.
   Have it test trigger prompts against near-miss non-triggers, and resolve every finding and misrouted prompt.
3. When `riff` is available and a skill contains multi-paragraph prose or user-facing templates, run `riff` and fix or justify each finding; leave human-prose cadence flags such as `CLR005` and `CLR006` unfixed where terse formatting requires them.

## Maintain

- Add newly observed failure modes to `SKILL.md` as targeted rules.
- Move repeated mechanical rules into linters, hooks, or scripts, and delete the replaced prose.
- Retire skills built for model limitations once newer models pass without them.

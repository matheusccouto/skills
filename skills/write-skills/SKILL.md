---
name: write-skills
description: Use when deciding whether a skill should exist, designing or creating an Agent Skill, or auditing, editing, merging, and retiring skills. Not for general prose, AGENTS.md, CLAUDE.md, or syncing upstream skill packages.
---

# Write skills

## Decide

- Skip creating a skill when the base model already solves the task, the task is a one-off, or a linter, hook, or script can enforce the rule deterministically.
- Put repo-wide invariants and short file indexes in `AGENTS.md`.
  Put on-demand workflows, domain gotchas, output templates, and tool wrappers in skills.
- Update or merge an existing skill when one already covers the same job, because overlapping skills degrade compliance.
- Ground every skill in observed failures, execution traces, user corrections, or real artifacts; never invent one from model priors.

## Design

Invoke `write-for-agents` when installed for prose craft, context pointers, and progressive disclosure.

- Pick a self-descriptive hyphen-case `name` matching the directory, because some clients hide descriptions in the initial catalog.
- Default to manual-only, using `disable-model-invocation: true` and a one-line human summary, unless the agent or another skill must invoke the skill autonomously.
- For model-invoked skills, write a single-line `description` with triggering conditions, symptoms, and negative boundaries only.
  Omit workflow summaries from `description`, because agents treat them as shortcuts and skip `SKILL.md`.
- Restrict YAML frontmatter to `agentskills.io` keys, namely `name`, `description`, `license`, `compatibility`, `metadata`, and `allowed-tools`, plus `disable-model-invocation` when manual-only.
- Omit `README.md`, `CHANGELOG.md`, and unused directories from the skill folder.
- Keep `## Gotchas` inside `SKILL.md`, because agents will not open `references/` for a trap they do not expect.
- Keep `references/` one level deep from `SKILL.md`, and state in `SKILL.md` when to read each file.
  Place reference shared by manual-only skills in a plain external file outside the skill system.
- Add a manual-only router skill when manual-only skills outgrow human memory.
- Add `scripts/` only for deterministic work.
  Make scripts self-contained, non-interactive, concise on stdout, and clear in `--help` and stderr, declaring dependencies inline via PEP 723 with `uv run` or pinned `uvx`.

## Verify

1. Confirm the base model fails or misses requirements on a realistic task without the skill.
2. Run a fresh subagent with no conversation history to audit `SKILL.md` word by word for undefined terms, ambiguities, and no-ops, and to test trigger prompts against near-miss non-triggers.
3. Delete any sentence or file whose removal changes no behavior, and polish prose-heavy skills with `unslop` or `riff` when available.
4. Reserve formal multi-trial baseline evals for high-stakes or heavily reused skills.

## Maintain

- Append observed failures to `## Gotchas` and keep general prose short.
- Move repeated mechanical rules into linters, hooks, or scripts, and delete the replaced prose.
- Retire skills built for model limitations once newer models pass without them, and prune stale instructions when tools or APIs change.

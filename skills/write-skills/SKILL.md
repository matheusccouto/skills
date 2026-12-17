---
name: write-skills
description: Use when deciding whether a skill should exist, designing or creating a new Agent Skill, or auditing, editing, merging, and retiring existing skills. Not for general prose, project instruction files like AGENTS.md or CLAUDE.md, or syncing upstream skill packages.
---

# Write skills

## Decide

- Skip writing a skill when the base model already solves the task, the task is a one-off, or a linter, hook, or script can enforce the rule deterministically.
- Put repo-wide, always-needed project invariants and short file indexes in `AGENTS.md`.
  Reserve skills for on-demand workflows, domain gotchas, output templates, and tool wrappers.
- Update or merge an existing skill when an overlapping skill already covers the same job, because competing same-job skills degrade compliance.
- Ground every skill in observed failures, execution traces, user corrections, or real artifacts; never invent one from generic model priors.

## Design

If the `write-for-agents` skill is installed, invoke it for prose craft, context pointers, progressive disclosure, and invocation rules.

- Choose a self-descriptive hyphen-case `name` that matches the directory name, because some clients hide descriptions from the initial catalog.
- Write a single-line `description` stating only triggering conditions, symptoms, and negative boundaries against competing skills.
  Never summarize the workflow in `description`, because agents treat a summary as a shortcut and skip reading `SKILL.md`.
- Keep YAML frontmatter to standard `agentskills.io` keys: `name`, `description`, `license`, `compatibility`, `metadata`, and `allowed-tools`, plus `disable-model-invocation: true` for manual-only skills.
- Omit `README.md`, `CHANGELOG.md`, and unused folders from the skill directory.
- Put `## Gotchas` inside `SKILL.md`, because the agent will not look up an unexpected trap hidden in `references/`.
- Keep `references/` at most one level deep from `SKILL.md`, and state in `SKILL.md` when to read each file.
- Add `scripts/` only when deterministic reliability beats prose.
  Make scripts self-contained, non-interactive, concise on stdout, and clear in `--help` and stderr diagnostics.
  Declare dependencies inline, such as PEP 723 with `uv run` or pinned `uvx`.

## Verify

1. Confirm the base model fails or misses key requirements on a realistic task without the skill.

2. Run a subagent with no prior conversation history to audit `SKILL.md` word by word for undefined terms, ambiguities, and no-ops, and to test trigger prompts against near-miss non-triggers.

3. Apply the deletion test to every sentence and file, and remove anything whose absence changes no behavior.
   If `unslop` or `riff` is available, use it when polishing prose-heavy skills.

4. Run formal multi-trial baseline evals only for high-stakes or heavily reused skills.

## Maintain

- Append newly observed failure modes to `## Gotchas` and keep general prose short.
- Move repeated mechanical prose rules into linters, hooks, or scripts, and delete the replaced prose.
- Retire skills written to work around model limitations once newer models pass the baseline without them.
- Prune stale instructions whenever underlying tools or APIs change.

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

## Verify and audit

Use this section after writing or editing a skill, and when auditing one skill or a batch.

1. Read each skill alongside its neighboring skills to spot overlap and competing triggers.
2. Check triggering before reading the body.
   Use a fresh subagent that sees only skill descriptions and ordinary requests that name no skill, including near-misses that a neighbor could claim.
   If no fresh subagent is available, state that triggering was judged by reading.
3. Check the facts each skill states, including commands, limits, traps, and whether the description matches the body.
   Use the cheapest read-only check available, skip commands with side effects, and mark unverifiable claims as unverified.
4. Run a behavioral test when writing a new skill, changing behavior, or resolving a doubt that reading cannot settle.
   Write the judging criterion before running tests.
   Run fresh subagents with and without the skill, multiple times per arm, on ordinary requests that name no skill, and judge results blind.
   Remove the skill description from the baseline arm when possible, or disclose that the baseline omitted only the body.
   Reuse real historical failures when available, and keep private content local unless the owner allows an external judge.
   For skills that carry facts a model cannot know, check whether those facts remain true.
5. Run `riff` when available on skills with multi-paragraph prose or user-facing templates, and fix or justify each finding.
   Leave cadence flags such as `CLR005` and `CLR006` unfixed where terse formatting requires them.

## Audit verdicts and reporting

- Keep a skill silently as the default.
- Propose the smallest change that fixes the verified problem, and narrow a trigger before cutting a skill.
- Apply cut-level evidence to merges because a merge deletes a skill.
  Cut only when the prevented error stops returning without the skill, the central premise fails, or the skill harms every case where it fires.
  Rare use alone never justifies a cut.
- Use numbers to support a finding, and leave out composite scores, rankings, and automatic cut thresholds.
- Revisit a verdict the owner already rejected only when new evidence appears.
- Stop at proposals and wait for owner approval before editing any skill.
- Report only exceptions ready for a decision.
  For each exception, give the verdict, the exact proposal, the evidence, and what happens if left unchanged.
  State clearly what you did not test or verify.

## Maintain

- Add newly observed failure modes to `SKILL.md` as targeted rules.
- Move repeated mechanical rules into linters, hooks, or scripts, and delete the replaced prose.
- Retire skills built for model limitations once newer models pass without them.

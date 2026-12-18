---
name: write-skills
description: Create, audit, edit, merge, or retire skills, or decide whether a skill should exist. Use when skills overlap, misfire, fail to trigger, or bloat context.
---

# Write skills

## Decide

- Skip a skill when the base model solves the task, the task is a one-off, or a linter, hook, or script enforces the rule.
- Put repo-wide invariants and short file indexes in `AGENTS.md`.
  Put on-demand workflows, edge cases, output templates, and tool wrappers in skills.
- Update or merge an existing skill when one covers the same job.
- Ground every skill in observed failures, user corrections, or real artifacts.

## Design

Invoke `write-for-agents` for prose, context pointers, and progressive disclosure.

- Use a self-descriptive hyphen-case `name` matching the directory.
- Write a single-line `description` with positive triggering conditions and symptoms only, without workflow summaries.
- Use broad, pretrained category terms for triggering concepts so agents match unlisted cases.
- Frame audit descriptions and criteria neutrally by naming the check or property under review.
- Restrict YAML frontmatter to `name`, `description`, `license`, `compatibility`, `metadata`, and `allowed-tools`.
- Keep only `SKILL.md` and required directories such as `scripts/`, `references/`, `assets/`, or `agents/`.
- Keep non-obvious traps and caveats in `SKILL.md`.
- Keep `references/` one level deep from `SKILL.md`.
- Add `scripts/` only for deterministic work.
  Write standalone Python scripts with PEP 723 `# /// script` headers for `uv run`, or call published CLIs via `uvx`.
  Pin package versions when output must stay fixed.
  Make scripts non-interactive with concise stdout.

## Verify and audit

Run this section after writing or editing a skill, or when auditing one skill or a batch.

1. Check triggering before reading the body.
   Use a fresh subagent that sees only skill descriptions.
   Send ordinary requests that name no skill, including near-misses a neighbor could claim.
   Continue until every target skill and near-miss has a trigger result.
   If no fresh subagent is available, state that you judged triggering by reading.
2. Read each skill alongside neighboring skills and record every overlap and competing trigger.
3. Check every stated fact: commands, limits, traps, and description-to-body match.
   Use the cheapest read-only check and skip commands with side effects.
   Leave every claim verified or marked unverified.
4. Run a behavioral test when writing a new skill, changing behavior, or resolving a doubt reading cannot settle.
   Write the judging criterion first.
   Run fresh subagents with and without the skill, at least twice per arm, on ordinary requests that name no skill.
   Judge every run blind against the criterion.
   Omit the skill description from the baseline arm when possible, or disclose that the baseline omitted only the body.
   Reuse real historical failures when available.
   Keep private content local unless the owner allows an external judge.
   Finish when every run is blind-judged against the criterion and any baseline disclosure is recorded.
5. Run `riff` when available on skills with multi-paragraph prose or user-facing templates, and fix or justify each finding.
   Leave sentence-length or cadence warnings (such as `CLR005` and `CLR006`) unfixed where terse instruction formatting requires them.

## Audit verdicts and reporting

- Keep a skill silently by default.
- Propose the smallest change that fixes the verified problem.
  Narrow a trigger before cutting a skill.
- Require the same evidence as a cut before merging two skills.
  Cut only when the prevented error stops returning without the skill, the central premise fails, or the skill harms every case where it fires.
  Rare use alone never justifies a cut.
- Support findings with raw counts (runs, failures, lines, or tokens).
  Leave out composite scores, rankings, and automatic cut thresholds.
- Revisit a rejected verdict only when new evidence appears.
- During an audit, stop at proposals and wait for owner approval before editing any skill.
- Report only exceptions ready for a decision.
  For each exception, give the verdict, the exact proposal, the evidence, and the outcome if left unchanged.
  State what you did not test or verify.

## Maintain

- Add newly observed failure modes to `SKILL.md` as targeted rules.
- Move repeated mechanical rules into linters, hooks, or scripts, and delete the replaced prose.
- Retire skills built for model limitations once newer models pass without them.

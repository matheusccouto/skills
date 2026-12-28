---
name: write-skills
description: Create, audit, edit, merge, or retire skills, or decide whether a skill should exist. Use when skills overlap, misfire, fail to trigger, or bloat context.
---

# Write skills

This skill governs the life of a skill: deciding whether it should exist, designing it, verifying it, auditing it against its neighbors, and retiring it.
It serves the agent writing or reviewing skills in a collection, where a wrong trigger or a mutilated prune costs every future run.

## Decide

- Skip a skill when the base model solves the task, the task is one-off, or a linter, hook, or script enforces the rule.
- Put repository-wide invariants and short file indexes in `AGENTS.md`, the always-loaded repo instructions file; put on-demand workflows, edge cases, output templates, and tool wrappers in skills.
- Update or merge an existing skill covering the same job, and ground every skill in observed failures, user corrections, or real artifacts.
- Capture intent before drafting: what the skill enables, when it triggers, and what it produces.
  Extract answers from the conversation and artifacts first; ask only for the gaps.

## Design

Invoke `write-for-agents` for prose, pointers, and progressive disclosure.
Draft in natural order: purpose and audience, process overview, decisions in dependency order, procedure, gotchas last.
Prefer underfit to overfit: principles over use-case catalogs, boundary cases in evals, setup and local paths in a README rather than the skill text.
Hold the agreed scope: say plainly when you propose merging, dropping, or renaming a skill, and keep what the user already removed (examples, language limits, negations, genre sections) removed unless he asks for it back.

- Match a self-descriptive hyphen-case `name` to the directory, restricting YAML frontmatter to `name`, `description`, `license`, `compatibility`, `metadata`, and `allowed-tools`.
- Write a single-line `description` of positive triggers and symptoms only, without workflow summaries, using broad pretrained category terms so agents match unlisted cases.
- Frame audit descriptions and criteria neutrally by naming the check or property under review.
- Keep only `SKILL.md` and needed `scripts/`, `references/`, `assets/`, or `agents/` directories, with non-obvious traps and caveats in `SKILL.md` and `references/` one level deep.
- Leave third-party tools vanilla and pinned; add no mode or wrapper feature the user did not ask for.
- Add `scripts/` only for deterministic work: non-interactive standalone Python with PEP 723 `# /// script` headers for `uv run` or published CLIs via `uvx`, pinning versions when output must stay fixed and keeping stdout concise.

## Verify and audit

Run after creating, editing, or auditing skills.
When no fresh subagent exists, disclose reading-only judgment.

1. Test triggering before reading bodies with a fresh subagent seeing only descriptions, sending ordinary requests that name no skill including neighbor near-misses until every target and near-miss has a result.
2. Cold-read each new or rewritten skill with a fresh subagent seeing only the body: it states what the skill is for, the sequence of the work, and every term it cannot define from the text.
   Fix the skill when it cannot.
3. Read each skill beside neighbors and record overlaps and competing triggers.
4. Verify every stated fact, command, limit, trap, and description-to-body match with the cheapest read-only check, skipping commands with side effects, and leave each claim verified or unverified.
5. Run a behavioral test for new skills, behavioral changes, or doubts reading cannot settle.
   Write the judging criterion first, run fresh subagents with and without the skill at least twice per arm on ordinary prompts that name no skill, and blind-judge every run against the criterion.
   If the baseline passes, the task proves nothing; make it fail without the skill.
   Omit the description from the baseline arm when possible or disclose that the baseline omitted only the body; reuse real historical failures when available, and keep private content local unless the owner allows an external judge.
   Finish when every run is blind-judged against the criterion and any baseline disclosure is recorded.
   For subjective quality evals, read `run_evals_with_decision_judge` first; a calibrated decision model judges, not a pairwise LLM vote.
6. Run `riff`, the prose linter, when available on skills with multi-paragraph prose or user-facing templates, fixing or justifying each finding and leaving sentence-length or cadence warnings such as `CLR005` or `CLR006` unfixed where terse instruction formatting requires them.

## Audit decisions and reporting

- Keep skills silently by default, propose the smallest fix for the verified problem, and narrow triggers before cutting.
- Require cut-level evidence before merging; cut only when the prevented error stops returning without the skill, the central premise fails, or the skill harms every firing case.
  Rare use alone never justifies a cut.
- Back findings with raw counts of runs, failures, lines, or tokens without composite scores, rankings, or automatic cut thresholds; revisit rejected decisions only on new evidence.
- During an audit, stop at proposals until the owner approves edits.
- Report only decision-ready exceptions with the decision, exact proposal, evidence, and outcome if unchanged, plus what remained untested or unverified.
- Report the finished skill against the plan, naming what changed from what was agreed and where the single current copy lives.

## Maintain

Add newly observed failures to `SKILL.md` as targeted rules.
Move repeated mechanical rules into linters, hooks, or scripts and delete the replaced prose.
Retire skills built for model limitations once newer models pass without them.


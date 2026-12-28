---
name: write-skills
description: Create, audit, edit, merge, or retire skills, or decide whether a skill should exist. Use when skills overlap, misfire, fail to trigger, or bloat context.
---

# Write skills

This skill governs a skill's lifecycle: deciding whether it should exist, designing it, verifying it, auditing it against neighbors, and retiring it.
It serves the agent authoring or auditing skills in a shared collection, where a misfiring trigger or a mutilated prune degrades every future run.
Work follows that lifecycle in order, ending with traps that invalidate skills or evals.

## Target outcome

A finished skill earns its place in the collection when every property holds:

- Its scope is grounded in observed failures, user corrections, or real artifacts, and cannot be solved better by the base model, `AGENTS.md`, or a deterministic linter, hook, or script.
- Its `description` routes accurately on ordinary requests without colliding with neighboring skills or exceeding harness listing budgets.
- A fresh agent reading only the body can state the skill's purpose, sequence of work, and every term used without guessing.
- Its body stays portable, minimal, and principle-driven, delegating fragile deterministic steps to vanilla scripts and branch-specific detail to shallow `references/` files.
- Its behavioral effect is verified blind against a failing baseline on unprompted, non-leaking tasks, and the finished artifact matches the agreed scope.

## Decide

- Skip a skill when the base model solves the task reliably, the task is one-off, or a linter, hook, or script can enforce the rule mechanically without burning prompt context.
- Put repository-wide invariants and compact routing indexes in `AGENTS.md`, because always-loaded context eliminates non-triggering on horizontal rules; put on-demand workflows, templates, and tool wrappers in skills.
- Classify the skill as capability-uplift (compensates for a current model gap) or encoded-preference (enforces user or team taste), because only capability-uplift skills should retire as models improve.
- Decide whether the skill auto-triggers or stays manual-only, reserving manual-only invocation for destructive, side-effecting, or human-timed workflows to shrink the auto-trigger pool and prevent accidental firing.
- Update or merge an existing skill covering the same job before adding a new one, grounding every skill in observed failures, user corrections, or real artifacts.
- Extract intent (what the skill enables, when it triggers, and what it produces) from the conversation and artifacts first, asking the user only for unresolved gaps.
- Finish `Decide` only when existence, placement (`AGENTS.md` vs. skill), invocation mode, and scope are settled.

## Design

Invoke `write-for-agents` for prose hierarchy, degrees of freedom, framing, and pruning; apply only skill-specific packaging rules here.
Hold the agreed scope across every edit: state plainly when proposing a merge, drop, or rename, and keep items the user previously removed (such as prose examples, language limits, or extra sections) out unless requested back.

- Match a self-descriptive hyphen-case `name` to the skill directory, restricting YAML frontmatter to the standard fields (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`) plus `disable-model-invocation: true` on manual-only skills where the harness supports it.
- Write a single-line `description` under 250 characters with front-loaded positive triggers and symptoms only, without workflow summaries or pushy phrasing, because harnesses truncate long descriptions and evict low-use skills under tight listing budgets.
- Keep only `SKILL.md` and needed `scripts/`, `references/`, or `assets/` directories one level deep, placing harness-specific extensions or setup steps in a README rather than the skill text so the skill stays portable.
- Prevent skills from creating loose Markdown files in user workspaces, keeping outputs in requested targets or standard streams.
- Leave third-party tools vanilla and pinned, adding `scripts/` only for fragile deterministic work: non-interactive standalone Python with PEP 723 `# /// script` headers for `uv run` or published CLIs via `uvx`, concise stdout, and instructions to invoke `--help` before reading script source so code stays out of context.
- Finish `Design` only when frontmatter, directory layout, portability, and agreed scope all pass inspection.

## Verify

Run after creating, editing, or auditing skills, ordered from cheapest static checks to behavioral tests so prose edits never invalidate completed runs.
When no fresh subagent exists, disclose reading-only judgment.

1. Static, prose, and fact check: verify every stated fact, command, limit, trap, and description-to-body match with the cheapest read-only check (skipping commands with side effects and marking each claim verified or unverified), then run an `unslop` pass and `riff`, the prose linter, when available, fixing or justifying each finding while keeping terse instruction cadence where required.
2. Trigger test: before reading bodies, send ordinary requests naming no skill, including neighbor near-misses, to a fresh subagent seeing only descriptions until every target and near-miss has a result.
3. Cold-read and neighbor check: have a fresh subagent seeing only the body state the skill's purpose, sequence of work, and any undefined terms (fixing gaps before continuing), then read the skill beside neighbors to record overlaps and competing triggers.
4. Behavioral test: run for new skills, behavioral changes, or doubts reading cannot settle.
   Write a neutral judging criterion naming the property under review first, then run fresh subagents with and without the skill at least twice per arm on ordinary prompts that name no skill and leak no rules or terminology from the skill body.
   Make the baseline fail without the skill, because a passing baseline proves no lift; omit the description from the baseline arm when possible or disclose body-only omission, reuse real historical failures when available, and keep private content local unless the user approves an external judge.
   Blind-judge every run against the criterion, using the decision-judge eval workflow when available, a calibrated decision model rather than a pairwise LLM vote, for subjective quality.
   Finish `Verify` only when static checks, trigger results, cold-read fixes, and blind-judged behavioral runs with baseline disclosures are recorded.

## Audit and report

- Keep passing skills silently by default, reporting only decision-ready exceptions with the decision, exact proposal, raw-count evidence (runs, failures, lines, or tokens, never composite scores, rankings, or automatic cut thresholds), outcome if unchanged, and anything left untested or unverified.
- Stop at proposals during an audit until the user approves edits, proposing the smallest verified fix and narrowing triggers before cutting.
- Require cut-level evidence before merging; cut only when the prevented error no longer recurs without the skill, the central premise fails, or firing cases show net harm; rare use alone never justifies a cut, and rejected decisions reopen only on new evidence.
- For created or edited skills, report the finished skill against the agreed plan, naming any deviation and where the single current copy lives.

## Maintain

- Add newly observed failures to `SKILL.md` as targeted rules, and move repeated mechanical rules into linters, hooks, or scripts while deleting the replaced prose.
- Retire capability-uplift skills once newer models pass their behavioral evals without them, while auditing encoded-preference skills for continued fidelity.

## Gotchas

- Pushy descriptions buy single-skill recall at the cost of multi-skill collisions and listing-budget eviction in dense collections; fix undertriggering with sharper front-loaded triggers, manual-only flags on non-auto skills, or `AGENTS.md` routing pointers.
- Running prose linters after behavioral evals invalidates the evals; finalize wording before spending behavioral runs.
- Reusing phrasing or edge-case terms from the skill body inside eval prompts leaks the rubric and inflates apparent lift.
- Cold-read LLM judges reward length and completeness over execution performance; treat cold-read as a legibility gate, never as proof of behavioral gain.

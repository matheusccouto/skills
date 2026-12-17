---
name: writing-for-agents
description: Write or edit documents an agent consumes, including skills, AGENTS.md, CLAUDE.md, and pointer-linked docs.
metadata:
  upstream: https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/productivity/writing-for-agents
---

# Writing for agents

When the document is a skill, read [`SKILL-MECHANICS.md`](SKILL-MECHANICS.md) for frontmatter, invocation choice, and router skills.

## Context pointers

A context pointer names out-of-context material and states when to load it, such as a skill description or a line in `AGENTS.md`.
Wording decides trigger reliability, so sharpen a weak pointer before inlining its target.

- Front-load the leading word where triggering happens.
- Keep one trigger per distinct branch and collapse synonyms.
- Cut identity the body already states.

## The two loads

- Context load is the token and attention cost paid every turn by always-loaded material.
- Cognitive load is what the human must remember to invoke. Spend it only when human judgment is needed.

Material behind a pointer avoids context load for the cost of one pointer line.

## Information hierarchy

Documents mix steps, which run in order, and reference, which the agent consults on demand.
Rank material by how immediately every run needs it:

1. In-file steps sit at the top.
2. In-file reference sits below steps as a flat peer-set.
3. Disclosed reference lives in separate files behind pointers and loads only when its branch fires.

Inline what every branch needs, and push branch-specific reference behind a pointer.
Excess in-file reference buries steps and makes following them unreliable, while over-disclosing hides needed rules.
Co-locate each concept's definition, rules, and caveats under one heading so reading one part brings its neighbors.

## Steps and completion criteria

End each step on a checkable, exhaustive completion criterion.

- Clarity separates done from not-done and resists premature completion pulled by visible later steps.
  Sharpen the bound first.
  Only if the bound stays fuzzy and you observe rushing, split the sequence across a real context boundary such as a handoff or subagent.
  Inline calls keep later steps in context and clear nothing; keep separate sequences split for the same reason.
- Demand drives thorough legwork.
  Prefer exhaustive bars like "every modified model accounted for" over weak ones like "produce a change list".
  Exhaustive bars bind flat reference too, such as "every rule applied".

## Leading words and positive framing

Use compact pretrained concepts as leading words, such as "tight" instead of "fast, deterministic, low-overhead".
Reach for an existing word before coining a new one.
Reuse the same leading word across prompts, pointers, and the body so the agent triggers it reliably.

State the positive target behavior so the forbidden behavior never enters context.
Keep a prohibition only as a hard guardrail paired with the positive target.

## Pruning

- Keep each meaning in a single source of truth and delete duplicates.
- Leave cheap one-file or one-command lookups to the environment, such as `--help` or `package.json`.
  Cache only unwritten conventions, rationale, and gotchas.
- Delete lines that no longer bear on the task so stale rules do not pile up.
- Delete whole sentences the model already obeys by default.
  Settle no-op debates by running the document.
  Replace weak leading words with stronger ones when they fail to beat the default.

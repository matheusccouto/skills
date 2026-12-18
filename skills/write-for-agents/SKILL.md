---
name: write-for-agents
description: Write or edit agent prompts, pointer-linked reference docs, and task specs an agent executes.
metadata:
  upstream: https://github.com/mattpocock/skills/tree/321658273cb1d20b76026717d027d505790106d4/skills/productivity/writing-for-agents
---

# Write for agents

## Context pointers

A context pointer names out-of-context material and states when to load it, such as a skill description or a line in `AGENTS.md`.
Wording decides trigger reliability, so sharpen a weak pointer before inlining its target.

- Front-load the primary trigger verb or keyword where matching happens.
- Keep one trigger per distinct branch and collapse synonyms.
- Omit summaries that belong in the target body; state only enough to route when to load it.

## The two loads

- Context load is the token and attention cost paid every turn by always-loaded material.
- Cognitive load is what the human must remember to invoke; rely on it only when human judgment decides the branch.

Material behind a pointer avoids context load for the cost of one pointer line.

## Information hierarchy

Documents combine ordered steps, unconditional reference, and branch-specific reference.
Order material by how immediately every run needs it:

1. In-file steps sit at the top when the document runs a sequence.
2. Unconditional reference sits below steps, or alone in a reference-only doc, as a flat peer-set.
3. Disclosed reference lives in separate files behind pointers and loads only when its branch fires.

Inline what every branch needs, and push branch-specific reference behind a pointer.
Excess in-file reference buries steps and makes following them unreliable, while over-disclosing hides unconditional rules.
Co-locate each concept's definition, rules, and caveats under one heading so reading one part loads related rules together.

## Steps and completion criteria

End each step on a checkable, exhaustive completion criterion so the agent cannot stop early when later steps are visible.

- Sharpen the completion criterion first.
  Only if the criterion stays fuzzy and you observe rushing, split the sequence across an isolated context boundary such as a handoff or subagent.
  Running steps in the same context window leaves later steps visible and does not isolate attention.
- Make the criterion exhaustive: prefer "every modified model accounted for" over "produce a change list".
  Bind flat reference sections the same way, such as "every rule checked and every failure resolved".

## Anchor words and positive framing

Use compact pretrained concepts as anchor words, such as "idempotent" instead of "safe to retry without duplicating side effects".
Reach for an existing word before coining a new one.
Reuse the same anchor word across prompts, pointers, and the body so the agent triggers it reliably.

State the positive target behavior so the forbidden behavior never enters context.
Keep a prohibition only as a hard guardrail paired with the positive target.

## Pruning

- Keep each meaning in a single source of truth and delete duplicates.
- Leave cheap one-file or one-command lookups to the environment, such as `--help` or `package.json`.
  Cache only unwritten conventions, rationale, and gotchas.
- Delete lines that no longer bear on the task so stale rules do not pile up.
- Delete whole sentences the model already obeys by default.
  Settle no-op debates by running the document on a realistic task with and without the line.
  Replace weak anchor words with stronger ones when they fail to beat the default.

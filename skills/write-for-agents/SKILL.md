---
name: write-for-agents
description: Write or edit agent prompts, pointer-linked reference docs, and task specs an agent executes.
metadata:
  upstream: https://github.com/mattpocock/skills/tree/321658273cb1d20b76026717d027d505790106d4/skills/productivity/writing-for-agents
---

# Write for agents

## Context pointers and load

A context pointer names out-of-context material and when to load it, such as a skill description or `AGENTS.md` line.
Always-loaded text pays context load in tokens and attention every turn; pointers trade that for one line.
Rely on human cognitive load, remembering to invoke something, only when human judgment decides the branch.

- Sharpen weak pointers before inlining targets.
- Front-load the primary trigger verb or keyword where matching happens, keep one trigger per distinct branch, collapse synonyms, and state only enough to route without summarizing the target body.

## Information hierarchy

Order material by how immediately every run needs it:

1. Ordered steps sit at the top for sequential workflows.
2. Unconditional reference sits below steps, or alone in reference-only documents, as a flat peer-set.
3. Branch-specific reference lives in separate files behind pointers and loads only when its branch fires.

Excess in-file reference buries steps and makes following them unreliable; over-disclosing hides unconditional rules.
Co-locate each concept's definition, rules, and caveats under one heading.

## Completion criteria and isolation

End each step and flat reference section with a checkable, exhaustive criterion such as "every modified model accounted for" or "every rule checked and every failure resolved", not "produce a change list".
Sharpen the criterion first; split across an isolated handoff or subagent only if it stays fuzzy and you observe rushing, since same-window steps still expose later steps.

## Anchor words and framing

- Use compact pretrained anchor words such as "idempotent" before coining terms, reusing the same word across prompts, pointers, and the body.
- State the positive target behavior so forbidden behavior stays out of context; keep a prohibition only as a hard guardrail paired with its positive target.

## Pruning

- Keep one source of truth per meaning.
- Leave cheap one-file or one-command lookups such as `--help` or `package.json` to the environment; cache only unwritten conventions, rationale, and gotchas.
- Delete stale lines and whole sentences the model obeys by default; settle no-op debates by running the document on a realistic task with and without the line, and replace weak anchor words that fail to beat defaults.
- Judge a prune by those tasks, not only by size or facts kept.

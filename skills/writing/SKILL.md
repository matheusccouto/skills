---
name: writing
description: Use when drafting or editing prose a reader must act on, decide from, or rely on for facts.
---

# Writing

Before drafting, state the brief in one line: reader, expected decision or action, genre, facts that must survive (who, what, when, where, why, how, how much), and size ceiling. Fill any missing field with an explicit assumption and proceed. The brief arbitrates conflicts between principles; there is no fixed ranking. Order follows the text's job, not a template: open with the decision when you ask for one, and narrate a sequence of events in the order they happened.

Before drafting, write a fact ledger in a working file or scratchpad outside the final text, one claim per line, containing only the facts, terms, and unknowns that bear on the brief's decision or action. Keep each unit, date, actor, scope, condition, negation, and unknown bound to the exact claim it modifies. The draft may add only the judgment, reasoning, and explicit assumptions the brief asks for, never a new factual claim.

## Principles

**Lead with the answer.**
Do: put the decision, result, or answer in the first sentence, and in the title when the text has one; write the title last so the text keeps its promise.
Why: readers scan and decide whether to continue from the opening.
Check: the first sentence, read alone, tells the reader what happened or what to do; where the text has a title, the title states the same claim.

**Name who acts.**
Do: make the person, team, or system that acts the subject of every consequential verb.
Why: a hidden actor hides responsibility, cost, and the next step.
Check: no sentence leaves the reader asking who did it, who pays, or who acts next.

**Use one exact word per concept.**
Do: pick one common, exact word per concept and repeat it; prefer the short word the reader already uses over a formal synonym.
Why: renaming a concept makes it look like a new one, and a vague or formal word forces the reader to guess.
Check: every concept keeps the same name throughout, and no formal synonym replaces a plain word the reader already uses.

**Spend words on new facts only.**
Do: keep a sentence or paragraph only if deleting it loses a fact, a condition, or a decision; when cutting, keep every number, qualifier, and condition that limits a claim.
Why: extra words spend the reader's time, and dropping a qualifier changes the claim.
Check: deleting any sentence or paragraph loses a fact, condition, or decision, and every original commitment survives intact.

**Stop at the last new fact.**
Do: end when the facts end; write nothing about the text itself.
Why: recaps tax the reader twice for the same fact, and meta-text spends words before delivering one.
Check: the final sentence adds a new fact; no sentence announces, summarizes, or apologizes for the text.

## Revision

Revise in one pass to catch what drafting dropped or distorted; leave everything else untouched so you do not alter facts while polishing.

1. Check the draft against one or two principles at a time.
2. Edit only what a check flags.
3. Diff the edited text against the ledger in both directions: every ledger claim survives with the same unit, scope, actor, and force, and every factual claim in the text traces to the ledger. An unknown stays unknown, and a condition stays on the claim it limits.

## Verification

Each check above is a fallible signal that points where to look; treat a passed check as "nothing found", not "nothing wrong".

When comparing two drafts, never score either in isolation: judge them side by side in both orders, scoring completeness and fact preservation separately from style.

After revising, run `riff` (see the `riff` skill) for a check outside your own reading; fix what a finding points at, or waive it when the brief requires what the rule forbids. When both are files, also run `riff --compare <ledger-or-source> <draft>` as a lexical alarm: verify each flagged token and what it modifies in the ledger before editing, and waive rephrasing.

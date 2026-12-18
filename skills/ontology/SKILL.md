---
name: ontology
description: Decide what things exist in a system, what they are called, and how they relate, or audit a codebase for ontological issues. Use when designing a lasting schema, domain model, or table grain, when naming domain concepts or recording them in a project glossary, when identity breaks down into duplicates that may need to merge or split, and when flags, special cases, confused terms, lost history, or other workarounds around the model suggest the model itself is wrong.
---

# Ontology

A model is a claim about the world, so test it with the awkward case, not the normal one.

Before creating or auditing, read `GLOSSARY.md` or `CONTEXT.md` at the repo root and the decision records under `docs/adr/`, when they exist.
When none exist, proceed without ceremony: the artifacts appear lazily, at the moment the work first needs them.
Whichever file exists is the glossary, so never create a second one beside it; if both already exist, `GLOSSARY.md` wins and the duplication is itself a finding.

## Create

Take the candidate concepts and their names from the owner, the data, and the existing code, in the domain's own words.
One word covering two things, or two words covering one thing, is a finding to resolve before it hardens into schema.

Before the schema, the class, or the table, try to break each candidate concept:

- **Identity:** what makes two rows the same thing, and what can change without it becoming a different thing? Can it merge with another, or split?
- **Kind:** is this a thing, a role a thing plays, a state it is in, or an event that happened? Roles end and return; events do not get edited, they get corrected by new events.
- **Existence:** can it outlive the thing it belongs to? Can there be two where the model assumes one?
- **Time:** is this change a correction of a wrong record or a real change in the world? Which questions about the past must stay answerable?
- **Grain:** what does one row mean, exactly? When real data exists, profile it before declaring a key or a grain, and treat duplicates as a question, since they may be dirt or they may be the concept the old model missed.

An awkward case counts only when the owner, the data, or the domain says it happens.
When the answer would change the shape of the model and nobody knows it, ask whoever owns the domain; with nobody to ask, record the assumption where the model lives instead of choosing silently.

When a real case breaks the model, revise the model first.
A flag or a nullable column is right for a real boolean state or a truly optional relation, and a smell when it exists to save a wrong concept.
When no case is actually open, say so and keep the simple shape.
Create ends in whatever the task asked for, a schema, a model in code, or a set of named concepts, once every candidate has survived its awkward cases, been revised, or become a recorded assumption.
Stop questioning when the remaining cases have no authority behind them.

## Audit

Enumerate the places the code works around an underlying ontological issue.
On a large codebase, scope by hot spots from the commit history unless a full sweep was asked for, and say what the scope excluded.

Run discovery and filtering as separate passes.
Discovery reports every candidate with its evidence cited by file and line, grouped by root cause, citing the occurrences that prove the cause rather than every occurrence.
Evidence is a pointable workaround or a pointable consequence: a question the data cannot answer, history that was overwritten, an impossible state the schema allows.
A candidate with neither is taste, and the filter drops it.

In the filtering pass, reconcile each root cause with external constraints and with decisions recorded wherever they live, decision records, commits, comments, or the README, and report those findings separately as deliberate or externally imposed.
Reclassifying is not deleting, because a silent veto ossifies the codebase.
Read the other side of a boundary before judging the adapter, or mark the finding unverified.

An empty result is a valid result.
A small, clean codebase may have no serious issue, and an auditor pressed to find something will invent a concept.

Rank what survives by consequence first, then by how much workaround code would disappear against what fixing it costs, data migration included.
Each finding names the consequence that stops or the code that goes away.
Deliver the survivors in full, the reclassified separately, and the dropped candidates in a line each, so the filter stays checkable.

An audit reports.
Edit code, the glossary, or decision records only when the user asked for the fix.

## Glossary

The glossary is where a resolved concept survives the session.
Use its term, not a synonym, in code identifiers, tests, issues, and conversation, in the form each place requires.
A term the glossary lacks, a fresh synonym, or one word doing two jobs is a signal to pause and resolve it from the owner or the evidence, rather than coining language silently.

When the work resolves a concept an agent could plausibly confuse, write the entry at that moment, in the format the repo already uses.
A repo with no glossary gets `GLOSSARY.md` at the root only when that first term resolves, in this shape:

```markdown
# Glossary

**<Term>**:
<One or two sentences saying what the thing is, carrying what it is not and, for a table, what one row means.>
_Avoid_: <rejected synonyms>
```

One concept per entry, defined with the glossary's own terms where they exist, and leave `_Avoid_` out when no synonym was actually in play.
Keep implementation and countable facts out: constants, service lists, and copied enums rot in prose, and an agent reads a stale glossary as truth.

During an audit of a repo with a glossary, report its drift separately from findings: terms the code no longer uses, avoided synonyms that came back, and concepts the code leans on with no entry.
With no glossary, name only the concepts the findings would need entries for if they get resolved.

## Decisions

Record a decision when it would be expensive to reverse and a future agent might reasonably reopen it: how a thing keeps its identity, what grain a table has, whether history survives or gets overwritten.
Routine naming lives in the glossary, and reversible choices live in the code.

Use the repo's existing decision records and format when they exist.
Otherwise the first such decision creates `docs/adr/0001-<slug>.md`, numbered from there: the title states the decision, the body gives the real case that forced it, what was decided, and the alternative rejected with the cost accepted.
When the decision also settles a term, update the glossary in the same change; the record explains why, the glossary says what.
A decision that no longer holds gets a new record that supersedes it, since the old reasoning is evidence.

---
name: ontology
description: Decide what things exist in a system and how they relate, or audit a codebase for ontological issues. Use when designing a lasting schema, domain model, or table grain, and when code carries flags, special cases, confused terms, lost history, or workarounds that suggest the model itself is wrong.
---

# Ontology

A model is a claim about the world, so test it with the awkward case, not the normal one.

## Create

Before the schema, the class, or the table, try to break each candidate concept:

- **Identity:** what makes two rows the same thing, and what can change without it becoming a different thing? Can it merge with another, or split?
- **Kind:** is this a thing, a role a thing plays, a state it is in, or an event that happened? Roles end and return; events do not get edited, they get corrected by new events.
- **Existence:** can it outlive the thing it belongs to? Can there be two where the model assumes one?
- **Time:** is this change a correction of a wrong record or a real change in the world? Which questions about the past must stay answerable?
- **Grain:** what does one row mean, exactly? When real data exists, profile it before declaring a key or a grain, and treat duplicates as a question, since they may be dirt or they may be the concept the old model missed.

An awkward case counts only when the owner, the data, or the domain says it happens.
When the answer would change the shape of the model and nobody knows it, ask, or record the assumption where the model lives instead of choosing silently.

When a real case breaks the model, revise the model first.
A flag or a nullable column is right for a real boolean state or a truly optional relation, and a smell when it exists to save a wrong concept.
When no case is actually open, say so and keep the simple shape.

## Audit

Enumerate the places the code works around an underlying ontological issue.
On a large codebase, scope by hot spots from the commit history unless a full sweep was asked for, and say what the scope excluded.

Run discovery and filtering as separate passes.
Discovery reports every candidate with its evidence cited by file and line, grouped by root cause, citing the occurrences that prove the cause rather than every occurrence.
Evidence is a pointable workaround or a pointable consequence: a question the data cannot answer, history that was overwritten, an impossible state the schema allows.
A candidate with neither is taste, and the filter drops it.

In the filtering pass, reconcile each root cause with recorded decisions and external constraints, and report those findings separately as deliberate or externally imposed.
Reclassifying is not deleting, because a silent veto ossifies the codebase.
Read the other side of a boundary before judging the adapter, or mark the finding unverified.

An empty result is a valid result.
A small, clean codebase may have no serious issue, and an auditor pressed to find something will invent a concept.

Rank what survives by consequence first, then by how much workaround code would disappear against what fixing it costs, data migration included.
Each finding names the consequence that stops or the code that goes away.

An audit reports.
Edit code or the glossary only when the user asked for the fix.

## Glossary

Read `GLOSSARY.md` or `CONTEXT.md` at the repo root when one exists; if both exist, the glossary wins and the duplication is itself a finding.
When the work resolves a concept an agent could plausibly confuse, add it in the format the repo already uses, creating `GLOSSARY.md` only when that first term resolves.
Write the definition so it carries what the thing is not, and its grain when it is a table, with the rejected synonyms beside it.
Keep implementation and countable facts out: constants, service lists, and copied enums rot in prose, and an agent reads a stale glossary as truth.

During an audit, report glossary drift separately from findings: terms the code no longer uses, avoided synonyms that came back, and concepts the code leans on with no entry.

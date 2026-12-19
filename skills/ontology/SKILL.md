---
name: ontology
description: Design a domain model, schema, or glossary, or audit whether code and its data model agree.
---

# Ontology

A data model records claims about what can exist; a code workaround marks a domain case the model forbids.

## Design

- Add structure only for plausible domain cases, test every claim against them, and ask the user for deciding facts only they know.
- Treat mutable, shared, or reusable fields such as dates, names, emails, or statuses as attributes, not keys.
  Profile duplicates in existing data before choosing keys; dedupe code and patched composite keys signal a key mismatch.
- Distinguish persisting things, time-bounded roles, replaceable states, and immutable events.
  Separate concepts changing at different rates to preserve actor, timestamp, and what was known at the time; keep history or event records when a named reader or query needs past values, actor, or timestamp.
  Confirm with the user before overwriting data that cannot be reconstructed, and split overloaded terms before splitting tables.
- Test each concept against five existence cases: standalone, duplicated, merged, split, and orphaned.
  Model unknown and unresolved states explicitly when the domain produces them; fake parents, sentinel zeros, and epoch dates signal that the schema rejects a valid state.
- State each table's grain in one unqualified sentence without "usually" before choosing columns or indexes, storing each fact once at one grain; sync or reconciliation jobs signal duplicated facts or mixed grains.
- Isolate external API, legacy system, file-format, or legal shapes behind a boundary adapter, recording its removal condition in an adapter comment or glossary entry.

Finish a design only when every entity has an explicit identity, grain, and the five existence cases checked.

## Audit

- Search broadly first, then filter separately, collecting special cases, sentinels, dedupe logic, nullable columns, type discriminators with mostly null fields, runtime-parsed structured strings, and data-quirk comments.
- Report a finding only when you cite a workaround by file and line and name the contradicted model claim; group patches from one wrong identity under one root-cause finding citing each patch.
- Classify boundary code as an external constraint and documented tradeoffs as accepted; mark boundary findings unverified until you read both sides.
- Rank findings by workaround removed and data loss or corruption prevented versus change cost and risk, placing existing data loss or wrong merges ahead of translation code or awkward schema.
- Return a clean verdict when no ontological workarounds exist.

Finish an audit only when returning a clean verdict, or when every finding cites file and line, names the contradicted claim, marks unread boundaries unverified, and is ranked by what the fix removes.

## Glossary

- Put the glossary in a short section of the existing `AGENTS.md`, or read and update a dedicated glossary file in place; if no `AGENTS.md` exists, propose the section without editing the repository.
- Add an entry only when an agent would plausibly confuse the concept or a real confusion was resolved.
- Write one or two lines stating what the concept is, how it differs from its closest neighbor, and its grain when relevant; record each hard design decision as one line in the entry it governs.
- Include a rejected synonym only when someone used it; keep counts, enum lists, and constants in code.

Finish a glossary update only when every added entry meets the entry rules above.

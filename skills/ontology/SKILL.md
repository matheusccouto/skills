---
name: ontology
description: Model what a system represents, or audit code that works around a wrong data model. Use when designing entities, schemas, tables, keys, grain, or an AGENTS.md glossary, and when special cases, sentinels, dedupe, sync jobs, or null handling suggest the model and reality disagree.
---

# Ontology

A data model records claims about what can exist in a domain.
A workaround in code marks a case the domain produced that the model forbids.

## Add structure only for plausible cases

Test each claim against cases the domain can actually produce.
Add structure only for plausible cases, because speculative structure slows every future reader.
Ask the user whenever domain facts decide the structure and only the user knows the answer.

## Identity persists when attributes change

Treat a date, name, email, or status that can be shared, reused, corrected, or rescheduled as an attribute.
When existing data is available, profile duplicates before choosing a key.
Treat dedupe code and patched composite keys as signals that a chosen key does not match real identity.

## Separate things, roles, states, and events

A thing persists while a role begins and ends, a state gets replaced, and an event stays fixed in time.
Separate concepts that change at different rates so you can answer who acted, when a change happened, and what was known at the time.
Keep history or event records for questions a reader or system will ask.
Decide before overwriting data that cannot be reconstructed.
When one term covers two concepts, split the term before splitting the table.

## Represent existence and absence directly

Test each concept against five cases: standing alone, appearing twice, merging with a duplicate, splitting into two records, and losing its parent.
Represent unknown and unresolved states explicitly when the domain produces them.
Treat fake parents, sentinel zeros, and epoch dates as signals that the schema rejects a valid domain state.

## One row equals one concept

State the grain of each table in one sentence with no qualifiers such as "usually".
A table with mixed grain causes double counts, wrong sums, and fanned-out joins.
Store each fact once at one grain.
Treat a sync or reconciliation job as a signal that the same fact lives in two places or at two grains.
Settle grain before choosing columns or indexes.

## Isolate external constraints at the boundary

External APIs, legacy systems, file formats, and laws can force an awkward shape.
Wrap that shape in an adapter at the edge so it stays out of the core model.
Record what condition would remove the adapter.
During an audit, classify boundary code as an external constraint and classify deliberate tradeoffs as accepted tradeoffs.
Mark a boundary finding as unverified when you have not read both sides of the boundary.

## Require a workaround for every finding

Search broadly first, then filter separately.
Collect special cases, sentinels, dedupe logic, nullable columns, type discriminators with mostly null fields, structured strings parsed at runtime, and comments explaining data quirks.
Report a finding only when you can cite the workaround by file and line and name the model claim it contradicts.
Group multiple patches caused by one wrong identity into one finding by root cause, and cite each patch under it.
Return a clean verdict when the code contains no ontological workarounds.

## Rank findings by what the fix removes

Rank each finding by the workaround code it removes and the data loss or corruption it prevents, weighed against the cost and risk of changing the model.
Put data already lost or wrongly merged ahead of structural awkwardness.
Demote any finding until you can state which workaround or data failure disappears after the fix.

## Put the glossary in AGENTS.md

Add the glossary as a short section inside the repository's existing `AGENTS.md` so every session loads it.
If the repository already keeps a glossary in another file, read and update that file in place.
If the repository has no `AGENTS.md`, propose the glossary section in your response and stop without adding new files.
Record a hard design decision as one line inside the glossary entry it governs.

## Keep every glossary line high-signal

Add an entry only when an agent would plausibly confuse the concept or when a real confusion was just resolved.
Write one or two lines stating what the concept is, how it differs from the closest neighbor, and its grain when grain matters.
Include a rejected synonym only when someone actually used it.
Leave counts, enum lists, and constants in the code so the glossary stays accurate.

## Done criteria

Finish a design only when every entity has an explicit identity, grain, and existence check.
Finish an audit only when every finding cites a workaround by file and line, names the contradicted model claim, and is ranked by what the fix removes.
Finish a glossary update only when every added entry resolves a real or plausible confusion in one or two lines, states its closest neighbor and grain where relevant, and keeps counts, enums, and constants in the code.

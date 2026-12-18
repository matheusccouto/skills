---
name: ontology
description: Design a domain model, schema, or glossary, or audit whether code and its data model agree.
---

# Ontology

A data model records claims about what can exist in a domain.
A workaround in code marks a case the domain produced that the model forbids.

## Add structure only for plausible cases

Test each claim against cases the domain can produce.
Ask the user when domain facts decide the structure and only the user knows them.

## Identity persists when attributes change

Treat a date, name, email, or status that can be shared, reused, corrected, or rescheduled as an attribute.
Profile duplicates in existing data before choosing a key.
Treat dedupe code and patched composite keys as signals that a key does not match real identity.

## Separate things, roles, states, and events

A thing persists, a role begins and ends, a state gets replaced, and an event stays fixed in time.
Separate concepts that change at different rates to preserve who acted, when a change happened, and what was known at the time.
Keep history or event records when a named reader or query needs past values, who acted, or when a change happened.
Confirm with the user before overwriting data that cannot be reconstructed.
When one term covers two concepts, split the term before splitting the table.

## Represent existence and absence directly

Test each concept against five cases: standing alone, appearing twice, merging with a duplicate, splitting into two records, and losing its parent.
Represent unknown and unresolved states explicitly when the domain produces them.
Treat fake parents, sentinel zeros, and epoch dates as signals that the schema rejects a valid domain state.

## One row equals one concept

State each table's grain in one sentence with no qualifiers such as "usually".
Store each fact once at one grain.
Treat a sync or reconciliation job as a signal that one fact lives in two places or at two grains.
Settle grain before choosing columns or indexes.

## Isolate external constraints at the boundary

Wrap awkward shapes from external APIs, legacy systems, file formats, and laws in a boundary adapter to keep them out of the core model.
Record the condition that removes the adapter in a comment on the adapter or its glossary entry.
In an audit, classify boundary code as an external constraint and a documented tradeoff as an accepted tradeoff.
Mark a boundary finding as unverified until you read both sides of the boundary.

## Require a workaround for every finding

Search broadly first, then filter separately.
Collect special cases, sentinels, dedupe logic, nullable columns, type discriminators with mostly null fields, runtime-parsed structured strings, and comments explaining data quirks.
Report a finding only when you cite the workaround by file and line and name the contradicted model claim.
Group multiple patches from one wrong identity into one finding by root cause, and cite each patch under it.
Return a clean verdict when no ontological workarounds exist.

## Rank findings by what the fix removes

Rank each finding by the workaround code it removes and the data loss or corruption it prevents, weighed against model change cost and risk.
Rank existing data loss or wrong merges ahead of extra translation code or inconvenient schema shape.

## Put the glossary in AGENTS.md

Add the glossary as a short section inside the existing `AGENTS.md`.
If the repository keeps a glossary in another file, read and update that file in place.
If no `AGENTS.md` exists, propose the glossary section in your response and leave the repository unchanged.
Record each hard design decision as one line inside the glossary entry it governs.

## Keep every glossary line high-signal

Add an entry only when an agent would plausibly confuse the concept or a real confusion was just resolved.
Write one or two lines stating what the concept is, how it differs from its closest neighbor, and its grain when grain matters.
Include a rejected synonym only when someone used it.
Keep counts, enum lists, and constants in the code.

## Done criteria

Finish a design only when every entity has an explicit identity, grain, and all five existence cases checked.
Finish an audit only when you return a clean verdict, or every finding cites a workaround by file and line, names the contradicted claim, marks unread boundaries unverified, and is ranked by what the fix removes.
Finish a glossary update only when every added entry satisfies every rule in "Keep every glossary line high-signal".

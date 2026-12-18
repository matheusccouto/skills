---
name: ontology
description: Model what a system thinks exists, or audit code that works around a wrong concept. Use when designing entities, schemas, tables, keys, grain, or a small AGENTS.md glossary, and when special cases, sentinels, dedupe, sync jobs, or null handling suggest the model and reality disagree.
---

# Ontology

A model is a set of claims about what can exist, and a workaround is a counterexample reality already found. Creating a model means hunting those counterexamples while they are still cheap; auditing one means reading the counterexamples the code already contains. The principles are the same in both directions.

## Only a plausible counterexample earns structure

Try to break each claim with cases the domain can actually produce, because structure for a merely conceivable case taxes every future reader, while a missing structure for a plausible one charges a workaround forever. When only the user knows whether a case can happen and the answer decides the structure, that is a question, not an assumption to fill in.

## Identity is what remains when the interesting attributes change

A date, name, email, or status that can be shared, reused, corrected, or rescheduled is an attribute, however unique it looks today, and keying on it guarantees the day two real things collide or one real thing moves. When data already exists, profile it before declaring a key: uniqueness is something you observe in the duplicates, not something you intend. Dedupe code and patched composite keys usually mark an identity that was assumed instead of found.

## Things, roles, states, and events age at different rates

A role begins and ends while the thing continues, a state gets replaced, and an event happened at a time and does not unhappen, so fusing any two of them makes some honest question unanswerable: who was it then, when did it become this, what did we know at the time. Keep history or events only for questions someone will really ask, but decide before you overwrite data nobody can reconstruct. When one word covers two of these, split the word before you split the table.

## Existence is the strongest claim in a schema

A required parent claims a thing never stands alone, a unique constraint claims there are never two, and a single row claims nothing ever merges or splits, so test each concept against standing alone, coming in twos, merging with a duplicate, splitting in half, and losing its parent. A fake parent, a sentinel zero, or an epoch date is the schema forcing the code to lie; unknown and unresolved are real states when the domain produces them, and they deserve honest representation rather than a fake value.

## One row is one sayable thing

State the grain in one sentence without "usually," because a table whose grain needs a qualifier mixes concepts, and mixed grain is how counts double, sums lie, and joins fan out. A fact stored in two places, or at two grains, will eventually disagree with itself, and the sync or reconciliation job is the receipt. Grain comes before columns, indexes, and convenience.

## A boundary you don't control isn't a mistake you made

An external API, a legacy system, a file format, or a law can impose an ugly shape, and the right response is an adapter at the edge that keeps the quirk from spreading inward, with a note on what would let the adapter go. In an audit, reclassify such code as an external constraint instead of dropping it silently, and treat a deliberate tradeoff the same way, since it isn't an oversight even when its cost is still being paid. If you haven't read the other side of the boundary, the finding is unverified, neither guilty nor innocent.

## No workaround, no finding

Search wide and judge separately, because searching conservatively only reports less of what you saw: collect the special cases, sentinels, dedupe, nullable everything, type discriminators with half-null columns, parsed strings that hold structure, and comments apologizing for the data, then filter. A finding cites the workaround code by file and line and names the claim it contradicts, while taste, a missing textbook pattern, or a model you would have drawn differently isn't an ontological problem. Ten patches around one wrong identity are one finding, grouped by root cause, with every patch cited under it. A clean codebase earns a clean verdict, and a short or empty audit is a success, not a quota missed.

## A finding is worth the code its fix deletes

Rank by the workaround that disappears and the data that stops being lost or wrong, weighed against the cost and risk of changing the model, because a fix that deletes nothing and prevents nothing is a preference wearing a finding's clothes. Data already destroyed or wrongly merged outranks ugliness. If you can't say what goes away when the model is fixed, demote the finding until you can.

## The model lives where agents already look

Create no files for it: no CONTEXT.md, no separate glossary, no ADRs, no docs directory, since a small glossary section inside the AGENTS.md that already exists is the one place every session actually reads. When a repo has no AGENTS.md, propose the section and stop there rather than inventing scaffolding around it; when a repo already keeps a glossary in its own file, read it and use it in place, without migrating or duplicating it unasked. A hard decision doesn't get a file either. If it needs to survive, it fits in one line inside the glossary entry it shaped, and if it doesn't fit, it probably doesn't need to survive.

## Every glossary line pays rent in every session

An entry earns its place only when an agent would plausibly confuse the concept, or when a real confusion just got resolved, so add entries as that happens instead of glossing the whole domain up front. One or two lines say what the thing is, plus its boundary against the neighbor it's confused with and its grain when those are where the confusion lives, and a rejected synonym appears only when someone really used it. Implementation and countable facts stay out, because counts, enum lists, and constants copied into prose are exactly what rots, and the code already says them better.

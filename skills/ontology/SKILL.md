---
name: ontology
description: Use when designing a schema, domain model, or dataset whose identity, lifecycle, grain, or history is in question, or when code accumulates special cases, sentinel values, dedup or sync logic, overloaded flags, or terms that mean two things.
---

# Ontology

A workaround is a counterexample reality already found.
Designing hunts those counterexamples before they become code; auditing reads the workarounds back to the claim they broke.

## Gate 0: how much protocol to run

Depth follows how long the data lives, how many readers and writers share it, and how painful a key change would be later, not project size.

- **Skip, silently:** throwaway scripts, discarded one-off analysis, renames, copy, a bug whose cause fits the model, a new attribute that fits the existing identity and grain, state nobody stores, an external API you keep no copy of. Do the work without mentioning ontology.
- **One concept:** a single identity, grain, or lifecycle question in a settled model gets Design steps 2 and 3 alone. Don't inventory the system around it.
- **Full protocol:** a stored model others will build on, hard-to-reverse keys or migrations, merged sources, history someone will ask about, or a requested audit.

Collapse the protocol once it stops finding contested ground.
Probes that break nothing earn the simple model or the short empty audit, never the ceremony of having checked.

## Design

### 1. Write the model as claims

Read `AGENTS.md`, a glossary file if the repo has one, the schema, and real data when there is any.
Keep the user's terms unless one carries two meanings.
For each concept that gets stored, referenced across a boundary, or kept as history, claim its kind, identity (what makes it the same one), grain (one record per what), and lifespan.
A part you can't fill is a probe target, not a blank to gloss over.
Done when each such concept has a claim or a named unknown.

### 2. Try to break each claim

Check every probe against every claim; discard inapplicable ones without reporting them.

- **Identity.** Same one after every attribute changes, by what? Who issues the identifier? Can it change, be reused, arrive late, be missing, collide across sources? An identifier borrowed from the world (a date, a name, an external id) breaks when the world produces two.
- **Kind.** Thing, role a thing plays for a while, state, event, relationship, or value with no identity? Can it exist alone? Can one thing hold two at once, or the same one again after a gap? Does ending it end the thing?
- **Existence.** Zero where the model assumes one, two where it allows one? Before its parent, after its parent ends, unresolved for a while? Is an orphan real or an error?
- **Merge and split.** Two turn out to be one, or one two: which identifier survives, and what happens to history and references to the loser?
- **Time.** Current state only, or "what was true as of"? New fact or correction? When it happened versus when you learned it? Deletion meaning ended, removed, or never valid?
- **Grain.** One row per exactly what? A second row with the same key would be a duplicate, a later version, or a different thing the model conflates? Totals and details in one table?

Done when each probe produced a counterexample, got ruled out, or clearly doesn't apply.

### 3. Settle with evidence, then ask

Settle counterexamples from data first, then code and docs, then the user.

- Profile real data before declaring a key or grain: uniqueness, missing identifiers, duplicates, cardinality both ways, overlaps in time, orphans. A clean sample shows the case hasn't happened yet, not that it can't; say which you have.
- Ask the user only about plausible cases whose answer changes kind, key, grain, or lifecycle and that evidence couldn't settle. Ask in domain language, show what each answer does to the model, recommend a reading. Merely conceivable cases earn no question.
- Dispose of each survivor: impossible (name the rule, enforce it), out of scope (say what breaks if it arrives), or real (represent it). Build nothing for the first two, though take a key that doesn't foreclose the out-of-scope case when it's free.

### 4. Stop, then deliver

Stop when kind, identity, grain, and lifespan are settled or named as open, every model-changing probe has a disposition, and the last pass produced no new concept.
Ask before building on a decisive unknown that's hard to reverse (a key, a merge, history you'd discard).
For a reversible one, take your recommended reading, state the assumption in one line, and proceed.
Several concepts get a table, one concept gets a sentence, empty sections get omitted:

```text
| Concept | Kind | Identity | Grain | Lives |

Counterexamples that changed the model: <case, and what it changed>
Ruled out or out of scope: <only what a reader would expect>
Open: <question, and what its answer would change>
```

## Audit

Enumerate where the code works around an ontological issue, in two passes that must not merge: collect candidates generously, then filter ruthlessly.
Conservative discovery investigates the same amount and reports less.
Finding nothing serious is a legitimate, complete result.

### 1. Scope

Read the claimed model first (`AGENTS.md`, an existing glossary, schema, migrations, core types), then the code that uses it.
Small repo: the model and everything touching it.
Large repo: the requested area plus hot spots like churn, workaround comments, and shared tables. Parallelize discovery by subsystem only when the scope won't fit one read, and keep clustering and filtering in one context, or one root cause returns as five findings.
Done when you can state each in-scope concept's claimed identity, grain, and lifecycle, or note the code never says.

### 2. Discovery: collect without judging

- **Exceptions:** special ids, dates, names; a branch for one case; exclusion lists.
- **Escape hatches:** sentinel or dummy rows, everything nullable, structure in JSON or text, flag combinations nobody can enumerate.
- **Identity repair:** dedup, merge, sync, reconciliation, re-keying, ids parsed from strings, uniqueness hacks around soft deletes.
- **Conflated or split concepts:** a discriminator beside mostly-empty fields, one name with two meanings, the same thing in two tables, copies that drift, a cache that became the source.
- **Time repair:** history rebuilt from logs, `_v2` tables, effective-date patches, code defending against its own overwrites.
- **Confessions:** TODO, hack, workaround comments; tests and migrations encoding the odd case.

Leads aren't findings: read the code around each, since a grep hit isn't evidence, and trace how far the workaround leaks.
Done when every category was searched in scope and each candidate has a file and line or was dropped as a lead.

### 3. Cluster by root cause

Group candidates one model change would remove together.
Write each hypothesis in one sentence: the model says X, reality produced Y.
A cluster that won't fit that sentence isn't a finding yet, and the same workaround in ten places is one strong finding, not ten.

### 4. Filter

A cluster is a finding only if it passes every gate:

1. **Real counterexample.** The code handles, or the data shows, an actual case the model can't express. Hypotheticals get dropped.
2. **Yours to fix.** Read the other side of the boundary when an external API, law, or legacy system may impose the shape. A constraint contained by an adapter is a boundary constraint, not a modeling error; only its leakage inward can be a finding. A boundary you couldn't read means unverified, and you say what would verify it.
3. **Not a deliberate trade-off.** Reclassify intentional decisions with their cost then versus now. The document explains, it doesn't veto: cost that outgrew the reason can stay a finding, with the decision presented fairly.
4. **Not a simpler cause.** A bug, missing validation, a performance cache, UI convenience, or a bad name explains many leads without ontology.
5. **Deletion test.** Name the code that disappears if the model were fixed. Nothing disappears means taste; drop it.

Re-open every citation before reporting it.

### 5. Rank and report

Silent wrong answers and lost data weigh heaviest, then how far the workaround leaks, then growth (each new case adding an exception), with fix cost and migration risk pulling the other way.
No scores; say in one phrase why the order is what it is.
Recommend the smallest model change that removes the workaround, and say "leave it" when fixing costs more.
Nothing surviving gets a few lines with the coverage and the nearest candidates cleared. Never promote style, naming, or refactoring to fill the list.
An audit reports; it refactors, migrates, or edits the glossary only when asked.

```text
Verdict: <n root causes in <scope>, or nothing serious found>

### 1. <root cause as a claim>
- Model says / reality: <broken claim, real case>
- Evidence: <file:line per workaround, what it does>
- Cost: <where it leaks, what goes wrong silently>
- Fix: <smallest model change, code that disappears, migration risk; or leave it>

Not findings: <boundary constraints, trade-offs, unverified, plausible candidates cleared>
Coverage: <what you read, what you didn't, boundaries you couldn't read>
```

Claim cleanliness only for what you read.

## Glossary: record only what was contested

This skill creates no files: no `CONTEXT.md`, separate glossary, ADRs, or `docs/` scaffolding.
The glossary is a small section in the `AGENTS.md` the repo already has.
Without one, propose the section in your reply and stop; a glossary alone doesn't justify creating the file.
An existing glossary file gets read and extended where it is, never migrated or duplicated unasked.

`AGENTS.md` loads every session, so each line pays rent forever.
An entry needs a real confusion resolved in this work that a future agent would plausibly repeat: a term that meant two things, a surprising boundary, a non-obvious identity or grain.
No obvious nouns, no upfront glossary, no completeness pass, and nothing passing the bar means adding nothing, without ceremony.

```text
## Glossary
- **<Term>**: <what it is, and the neighbor it isn't>. <Identity or grain, only if contested.>
```

One or two lines each.
Rejected synonyms appear only when someone actually used them; a hard decision survives as one line in its entry or not at all.
Keep out implementation and countable facts (libraries, paths, status lists, constants, counts), which rot while concepts don't.
Write entries in when the user asked you to record them or you're already implementing there; otherwise show them in your reply.

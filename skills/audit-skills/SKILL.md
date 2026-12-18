---
name: audit-skills
description: Audit a whole collection of skills and propose which to keep, narrow, merge, or cut. Use when the question spans the set and asks whether its skills still earn their place, where they overlap or compete for the same requests, and whether their facts have gone stale.
---

# Audit skills

Overlap between skills, triggers that compete for the same request, and facts that have gone stale only show up when you read a collection together.

The caller supplies the collections, any record of earlier audits, and whatever evidence is available.
Where those things live, and when audits run, is up to the caller.
Treat each collection separately unless the caller says one agent uses both.
The same skill appearing in two collections is not overlap by itself.
One collection with no record still gets a complete audit.
It only loses the memory of what the owner already decided.

## Read everything, test little

Read every skill with its neighbors in view.
Check the trigger before the body.
A skill that never loads looks like a skill that does not help, and the two problems need opposite fixes.
Test triggering with a fresh agent that sees only the descriptions and ordinary requests that name no skill.
Include near-misses, meaning requests a neighboring skill could also claim.
An agent that already read the bodies knows the answer, so its routing proves nothing.
If no fresh agent is available, say you judged triggering by reading.
Then check the facts each skill states: its commands, its limits, the traps it warns about, and whether the description still matches the body.
Use the cheapest safe way to check each fact.
Do not run a command with side effects just to verify a claim.
Mark anything you could not verify as unverified.

Run a deep test only when reading leaves a doubt that behavior can settle.
Write the judging criterion before you run anything.
Run fresh agents with the skill and without it, more than once per arm, on ordinary requests that do not name the skill.
Judge the results without knowing which arm produced them.
The arm without the skill should also lack its description.
When that is not possible, say plainly that you tested only the body.
Take tasks from real errors first, preferably the failure that led to the skill, replayed with the skill off.
Write synthetic tasks only where no history exists.
Send private content to an external judge only when the owner allows it.
A skill that carries facts the model cannot know proves little in this test, because the arm without it simply lacks the facts.
For that kind of skill, check whether the facts are still true.

Numbers support a finding.
They do not decide the verdict.
A difference that fits inside run-to-run noise is not a difference, and a composite score hides the trade-off the owner has to decide.
Do not produce scores, rankings, or a threshold that cuts a skill by itself.

## Verdicts

Keeping a skill without comment is the default.
An audit that has to find something will invent findings.
Propose the smallest change that fixes the problem you found.
That change might correct a stale fact, narrow a trigger that fires where a neighbor should, or merge two skills nobody can tell apart.
Narrow before you cut.
A skill often helps on one kind of task and hurts on another.

Cutting needs the strongest evidence.
A skill earns a cut when the error it prevents does not return without it.
It also earns one when its central premise no longer holds, or when it makes work worse wherever it fires and narrowing would leave no case where it helps.
One stale fact calls for a correction.
A merge needs the same evidence as a cut, because a merge deletes a skill.
Rare use alone never justifies a cut.
A skill that fires rarely and prevents an expensive failure is doing its job, and having no evidence about use is not evidence that nobody uses it.

A verdict the owner already rejected comes back only with new evidence.
Rewording the old case does not count.
The audit stops at proposals and edits no skill.
Editing is a separate step.
It needs the owner's authorization, and it goes through whatever skill governs writing skills.

## Output

Report only the exceptions the owner can decide now.
Give each one the verdict, the exact proposal, and the evidence in a few lines.
Say what happens if the owner leaves it unchanged.
An exact proposal names the corrected value with its source, the new trigger boundary, or which skill survives a merge.
Skills that passed do not appear in the report.
"Nothing worth changing" is a normal outcome, and it takes one line.
Return a record of the round as well.
The record covers what you read, tested, and flagged.
It also lists what you did not test or verify.
When an earlier record exists, it notes what the owner decided before and you left alone.
Whoever collects the owner's decisions adds them to the record.

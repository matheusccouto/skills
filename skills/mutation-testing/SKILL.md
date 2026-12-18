---
name: mutation-testing
description: Verify whether tests detect faults in changed or existing code, regression fixes, or explicit mutation-testing requests.
---

# Mutation testing

Coordinate the check while a fresh subagent selects and runs the mutants.
Skip docs, config, trivial edits, and untested code.
Keep scope on the checked behavior unless the user expands it.

## Coordinate

1. List behavior claims from the issue, spec, or request.
   Split multi-boundary claims and label assumptions.
   Run the covering test command; repeat if tests flake.
   Stop and report if the baseline fails or varies.
   Finish when every claim is listed and the baseline passes consistently.

2. Copy the working tree (including uncommitted and untracked files), or apply the diff and copy untracked files onto a `HEAD` worktree.
   Exclude secrets, VCS history, and caches.
   Ask before running tests with external or stateful side effects.
   Record the diff or file hashes and run the baseline in the copy.
   Finish when the copy matches those hashes and passes the baseline.

3. Select the execution mode:
   - Existing mutation tool: run it scoped to the same behavior and jump to step 4.
   - No fresh subagent: disclose first; run mutants yourself only with consent (labeled `self-run`), or report skipped and stop.
   - Fresh subagent: pass only intended behavior, claims, files or diff (covered code for existing code), tests, test command, copy path, and the subagent instructions below.
   Finish when every mutant has an outcome and exact diff.

4. For each survivor, add the smallest asserting test in the original (or report survivors and stop if check-only).
   Surface any new test failing on unmutated code as a bug or ambiguous spec.
   Discard an equivalent mutant only with the subagent's equivalence reasoning.
   Finish when every survivor has a new test, a surfaced bug or ambiguity, or equivalence reasoning.

5. Re-run the same mutants in a fresh copy with the strengthened tests, repeating steps 4 and 5 until every non-equivalent mutant fails.
   Report unkilled mutants with reasons, survivor behaviors, added tests, and discarded equivalents.
   Finish when the original passes, hashes match step 2 (allowing only intended test edits or user-requested fixes), and every mutant is reported.

## Subagent instructions

Include these in the assignment.

- Read the intended behavior, implementation, and tests.
- Write one plausible general-logic mutant per claim (include reverting or minimally reintroducing the fix for bug fixes).
- Apply one mutant at a time in the copy and run the test command with a timeout.
- Count a mutant as killed only on a failing test assertion.
- Replace compile or collection failures.
- Restore and verify the copy before the next mutant.
- Edit only the isolated copy; do not commit, push, or edit the original.
- Return each mutant's exact change and status (`killed`, `surviving`, `equivalent`, or `timeout`), plus passing wrong behavior for survivors, equivalence reasoning, and command plus duration for timeouts.

---
name: mutation-testing
description: Verify whether tests detect faults in changed or existing code, regression fixes, or explicit mutation-testing requests.
---

# Mutation testing

You coordinate the check while a fresh subagent chooses and runs the mutants.
Skip documentation, configuration, trivial changes, and untested code.
Keep the scope on the checked behavior unless the user asks for more.

## Coordinate

1. List every behavior claim from the issue, specification, or request.
   Split claims with multiple boundaries or outcomes, and label assumed claims.
   Select the covering test command and run the baseline.
   Re-run the baseline when tests have any history of flaking.
   Stop and report if the baseline fails or varies between runs.
   Finish when every claim is listed and the baseline passes consistently.

2. Build an isolated copy of the working tree, including uncommitted and untracked changes.
   Copy the tree directly, or apply the working diff and copy untracked files onto a worktree of `HEAD`.
   Exclude secrets, version-control history, and caches.
   Ask the user before running tests that cause external or stateful side effects.
   Record the implementation diff or file hashes, and confirm the baseline passes in the copy.
   Finish when the copy matches the recorded state and passes the baseline.

3. Choose the execution mode:
   - If the project has a mutation tool, run it scoped to the same behavior and go to step 4.
   - If a fresh subagent is unavailable, state that first.
     Run the mutants yourself only with user consent, and label the results `self-run`.
     Otherwise report the check as skipped and stop.
   - Otherwise dispatch a fresh subagent with no conversation history.
     Pass only the intended behavior, the behavior claims, the files or diff (or covered code when auditing existing code), the tests, the test command, the isolated copy path, and the subagent instructions below.
   Finish when every mutant has an outcome and exact diff.

4. For each surviving mutant, add the smallest test in the original that asserts the intended behavior.
   If the user asked for a check only, report all survivors and stop.
   If a new test fails on unmutated code, surface the bug or ambiguous specification.
   Discard an equivalent mutant only when the subagent explains why no observable behavior changes.
   Finish when every survivor has a new asserting test in the original, is surfaced as a bug or ambiguity, or is discarded with equivalence reasoning.

5. Re-run the same mutants in a fresh copy containing the strengthened tests.
   Repeat steps 4 and 5 until every non-equivalent mutant fails a test.
   Report any mutant you could not kill and its reason.
   Confirm the test command passes in the original and implementation hashes match step 2.
   Only intended test edits and user-requested bug fixes may differ.
   Report every mutant, its outcome, the wrong behavior each survivor allowed, the added tests, and every discarded equivalent mutant.
   Finish when the original passes the test command, implementation hashes match step 2, and every mutant and outcome is reported.

## Subagent instructions

Include these instructions in the subagent assignment.

- Read the intended behavior, the implementation, and the tests.
- Write one mutant per behavior claim as a plausible mistake in general implementation logic.
- For a bug fix, include reverting the fix (or the smallest reintroduction that compiles) as one mutant.
- Apply one mutant at a time in the isolated copy and run the test command with a timeout.
- Count a mutant as killed only when a test assertion fails.
- Replace mutants that break compilation or test collection, and report timeouts as timeouts.
- Restore the copy and verify the restoration before applying the next mutant.
- Make all edits inside the isolated copy.
  Do not commit, push, or edit the original.
- Return every mutant's exact change and status (`killed`, `surviving`, `equivalent`, or `timeout`).
  For each survivor, state the wrong behavior that passes.
  For each equivalent mutant, state why no observable behavior changes.
  For each timeout, report the command and timeout duration.

---
name: mutation-testing
description: Verify as a final check that tests catch wrong behavior, when code and its tests were written together, a bug fix comes with a new regression test, new tests cover old code, passing tests look too easy, or the user asks to mutation-test a change.
---

# Mutation testing

The agent running the check coordinates it and does not choose the mutants.
A fresh subagent with no conversation history chooses and runs them, because whoever wrote the tests tends to pick mistakes the tests already catch.
Skip this check for documentation, configuration, trivial changes, and code with no tests to verify.
Keep the scope on the behavior under check unless the user asks for more.

## Coordinate

1. List the behavior claims the tests are supposed to cover, taking them from the issue, the specification, or the user's request.
   Split a claim that holds more than one boundary or outcome, and label any claim you had to assume.
   Choose the test command that covers this behavior, and remember that a survivor is a survivor relative to that command.
   Run the command before mutating anything, and run it again when the tests have any history of flaking.
   Stop and report when the baseline fails or changes between runs.
2. Make an isolated copy of the current state, including uncommitted and untracked changes.
   A worktree of the committed head alone loses work in progress, so apply the working diff to it, or copy the working tree.
   Leave out secrets, version-control history, and caches.
   Run only tests that stay local, and ask the user first when the tests may reach a real database, send mail, or call a paid service, since each mutant runs them again.
   Record the implementation diff or file hashes, and confirm the test command passes in the copy.
3. Dispatch a fresh subagent with no conversation history.
   Give it only the intended behavior, the behavior claims, the relevant files or diff, the tests, the test command, the path of the isolated copy, and the subagent instructions below.
   When there is no change under check, as with new tests for old code, the code those tests cover stands in for the diff.
   Leave out the conversation, the author's reasoning, and any opinion about whether the code or the tests look good.
4. Strengthen the tests in the original for each surviving mutant, unless the user asked only for a check, in which case report the survivors and stop.
   Write the smallest test that asserts the intended behavior the mutant broke.
   A new test that fails on the unmutated code has found a real bug or an ambiguous specification, so surface it instead of weakening the test.
   Discard an equivalent mutant, one that changes no observable behavior, only with the subagent's reasoning for why it is equivalent.
5. Re-run the same mutants against a fresh copy that includes the strengthened tests.
   Repeat steps 4 and 5 until every non-equivalent mutant fails a test, and report any mutant you could not kill, with the reason.
   Confirm the test command passes in the original with no mutant applied.
   Compare the implementation against the diff or hashes from step 2.
   Only the test changes you intended may differ, unless step 4 exposed a bug the user asked you to fix.
   Report every mutant with its outcome, the wrong behavior each survivor allowed, the tests you added or changed, and any equivalent mutant you discarded.

When no subagent is available, say so before doing anything else.
Run the project's existing mutation tool when it already has one, scoped to the same behavior, and treat its survivors as step 4 does.
Otherwise mutate the code yourself only when the user accepts a check by the author, and report the check as skipped when nobody is there to accept it.
Never describe a self-check as an independent one.

## Instructions for the subagent

Include these instructions in the assignment.

- Read the intended behavior, the implementation, and the tests.
  Reading the tests is allowed, because gaps in the tests are what you are looking for.
- Write one mutant for each behavior claim.
  When the change fixes a bug, reverting the fix is one of the mutants, and when the revert does not apply cleanly, reintroduce the bug in the smallest way that keeps the code working.
- Make each mutant a plausible mistake in the implementation.
  Aiming at behavior the tests leave uncovered is the job.
  Do not special-case a test input, hardcode an expected value, or shape the mutant to slip past one assertion.
- Apply one mutant at a time in the isolated copy, run the test command with a timeout, and record the exact change and the result.
  A mutant is killed only when a test assertion fails.
  Replace a mutant that breaks compilation or test collection, and report a timeout as a timeout.
  Restore the copy before the next mutant, and verify the restoration instead of assuming it.
- Never commit or push a mutant, and never edit the original.
- Report each mutant as killed, surviving, or equivalent.
  For a survivor, state the wrong behavior that passes the tests.
  For an equivalent mutant, state why no observable behavior changes.
  Return the exact change for every mutant, so the coordinator can re-run the same mutants after strengthening the tests.

---
name: mutation-testing
description: Verify whether tests detect faults in changed or existing code or regression fixes, or when mutation testing is requested.
---

# Mutation testing

Coordinate the check while a fresh subagent selects and runs the mutants.
Skip docs, static config, and formatting-only edits.
Report untested code as uncovered.
Keep scope on the checked behavior unless the user expands it.

## Coordinate

1. List behavior claims from the issue, spec, request, or existing code.
   Split multi-boundary claims and label assumptions.
   Ask before running tests with external or stateful side effects.
   Run the covering test command; rerun to confirm variance if results are intermittent.
   Stop and report if the baseline fails or varies.
   Finish when every claim is listed and the baseline passes on every run.

2. Copy the working tree with uncommitted and untracked files outside the repo, or apply the diff and copy untracked files onto a `HEAD` worktree without running git commands that discard applied changes.
   Exclude secrets, VCS history, and caches.
   Hash the original's included files, record the diff if any, and run the baseline in the copy.
   Finish when the copy matches those hashes and passes the baseline.

3. Select the execution mode:
   - Existing mutation tool: run it in the copy, scoped to the checked behavior, and jump to step 4.
   - No fresh subagent: disclose the lack of fresh-context independence; run mutants yourself using the instructions below only with consent (labeled `self-run`), or report skipped and stop.
   - Fresh subagent: pass only intended behavior, claims, diff (or covered files for existing code), tests, test command, copy path, included-file hashes, and the instructions below.
   Finish when every mutant has a status and exact diff.

4. For each survivor, add the smallest asserting test in the original (or report survivors and stop if check-only).
   Run the new tests on the unmutated original; report any failure as a bug or ambiguous spec.
   Discard an equivalent mutant only with written equivalence reasoning.
   Finish when every survivor has a new test, a reported bug or ambiguity, or equivalence reasoning.

5. If step 4 added tests, re-run the same mutants in a fresh copy with the strengthened tests.
   Repeat steps 4 and 5 until every non-equivalent mutant is killed or blocked by a timeout, reported bug, or ambiguous spec.
   Report unkilled mutants with reasons, survivor behaviors, added tests, and discarded equivalents.
   Finish when the original passes, hashes match step 2 (allowing only intended test edits or user-requested fixes), and every mutant is reported.

## Mutant-runner instructions

- Read the intended behavior, claims, implementation, and tests.
- Write one plausible mutant per claim that breaks the logic for general inputs (for bug fixes, include reverting the fix or minimally reintroducing the bug).
- Apply one mutant at a time in the copy and run the test command with a timeout.
- Count a mutant as killed only on a failing test assertion.
- Replace mutants that cause compile errors, collection failures, or non-assertion runtime crashes.
- Restore and verify the copy before the next mutant.
- Edit only the copy; do not commit, push, or edit the original.
- Return each mutant's exact diff and status (`killed`, `surviving`, `equivalent`, or `timeout`).
  Include the passing wrong behavior for survivors, equivalence reasoning for equivalents, and the command and duration for timeouts.

---
name: mutation-testing
description: Verify whether tests detect faults in changed or existing code or regression fixes, or when mutation testing is requested.
---

# Mutation testing

Coordinate while a fresh subagent runs mutants.
Skip documentation, static config, and formatting-only edits; report untested code as uncovered; keep scope on checked behavior unless expanded.

## Coordinate

1. List every behavior claim from the issue, specification, request, or existing code; split multi-boundary claims and label assumptions.
   Ask before running tests with external or stateful side effects.
   Run the covering test command, rerunning if intermittent; stop and report unless the baseline passes every run.
2. Copy the working tree with uncommitted and untracked files outside the repository, or apply the diff and copy untracked files onto a `HEAD` worktree without git commands that discard applied changes.
   Exclude secrets, VCS history, and caches.
   Hash included original files, record any diff, and verify matching hashes and a passing baseline in the copy.
3. Choose the runner and finish with a status and exact diff for every mutant:
   - If an existing mutation tool is available, run it scoped to checked behavior in the copy and jump to step 4.
   - If no fresh subagent exists, disclose the lack of independence; run via the runner instructions only with consent, labeled `self-run`, or report skipped and stop.
   - Otherwise pass a fresh subagent only intended behavior, claims, the diff (or covered files for existing code), tests, test command, copy path, included-file hashes, and runner instructions.
4. For each survivor, add the smallest asserting test in the original, or report survivors and stop if check-only.
   Run new tests on the unmutated original; report any failure as a bug or ambiguous specification.
   Discard an equivalent mutant only with written equivalence reasoning.
5. If step 4 added tests, re-run the same mutants in a fresh copy with the strengthened tests, repeating steps 4 and 5 until every non-equivalent mutant is killed or blocked by timeout, bug, or ambiguity.
   Report every mutant (including unkilled mutants with reasons, survivor behaviors, added tests, and discarded equivalents) once the original passes and step 2 hashes match aside from intended test edits or user-requested fixes.

## Mutant-runner instructions

- Read intended behavior, claims, implementation, and tests; write one plausible mutant per claim that breaks logic for general inputs, including reverting the fix or minimally reintroducing the bug for bug fixes.
- Apply one mutant at a time in the copy and run the test command with a timeout.
- Count a mutant killed only on a failing test assertion; replace mutants causing compile errors, collection failures, or non-assertion crashes.
- Restore and verify the copy before each next mutant; edit only the copy without committing or pushing.
- Return each mutant's exact diff and status (`killed`, `surviving`, `equivalent`, or `timeout`), plus passing wrong behavior for survivors, equivalence reasoning for equivalents, and command and duration for timeouts.

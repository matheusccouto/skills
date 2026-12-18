---
name: delusional-prompt
description: Explore an aggressive, far-above-baseline target on one axis when the user requests a stretch or delusional prompt and success criteria are settled.
---

# Delusional prompt

Use the aggressive target to direct the search.
Judge measured runs by verified gain, and leave what lands to the user.

## Check uncertainty and measurability

Stop and return open questions if undecided choices would change what counts as a good result.
When independent measurement is possible, use or build the verifier.
When it is impossible, disclose that first, name what only the user can judge, and run steps 1, 2, and 4 through 8 without proxy metrics.

## Lock the measurement

Always run steps 1 and 2; run step 3 only when measurable.

1. Name the target axis and underlying goal or complaint.
   When measurable, confirm the verifier measures it on a realistic workload with correctness checks.
2. Name invariants and bounds on other axes (resource, cost, quality, and untested behavior others may depend on).
3. Lock a tamper-evident verifier, separating development and final checks when selection can overfit.
   Run the baseline on unchanged code, repeating it if noisy.

Finish when axis, invariants, and (when measurable) the locked verifier and baseline are recorded.

## Explore in a disposable copy

4. State the target, what may change, and what stays fixed (including step 2 invariants, external contracts, and persisted state).
5. Work in an isolated copy; both tuning and full redesigns are in scope.
   Keep the verifier unchanged and target general mechanisms for unseen inputs.
   If you find a verifier bug mid-run, report it, fix it openly, re-lock, re-baseline, and re-measure prior runs.
   Finish with the original tree untouched.
6. Stop when measured gains plateau across distinct designs, or unmeasured designs stop yielding meaningful qualitative alternatives.
   Record what limits further progress.

## Distill and report

7. In a separate copy from the original, rebuild the smallest change carrying most of the gain (or the core qualitative benefit when unmeasured).
   Skip if already small enough to review; use a fresh context when available.
8. Run tests covering invariants.
   When measured, confirm the verifier is unchanged and run the locked verifier (including final checks).
   - Measured: report target, baseline, verified result, and gap to target (same units).
   - Unmeasured: report surviving changes, unverified qualitative effects and reasoning, and what only the user can judge (qualitative only, no numbers).
   - Both: report discarded attempts, covered and uncovered invariants, and what limits further progress; weigh gain or expected benefit against complexity and risk, leave landing to the user, and say if nothing survives.

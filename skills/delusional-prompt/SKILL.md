---
name: delusional-prompt
description: Explore an aggressive, far-above-baseline target on one axis when the user requests a stretch or delusional prompt and success criteria are settled.
---

# Delusional prompt

Use the aggressive target to direct the search and judge measured runs by verified gain.

Stop with open questions if undecided choices change what counts as good.
Use or build a verifier when independent measurement is possible.
Otherwise disclose that first, name what only the user can judge, and skip step 3 without proxy metrics.

## Lock the measurement

1. Name the target axis and underlying goal or complaint; when measurable, confirm the verifier tests it on a realistic workload with correctness checks.
2. Name invariants and bounds on other axes, including resource, cost, quality, and untested behavior others may depend on.
3. Lock a tamper-evident verifier separating development and final checks when selection can overfit, and run the baseline on unchanged code, repeating if noisy.

Finish when axis, invariants, and, when measurable, the locked verifier and baseline are recorded.

## Explore in a disposable copy

4. State mutable scope and fixed constraints, including step 2 invariants, external contracts, and persisted state.
5. Explore in an isolated copy with tuning and full redesigns in scope, keeping the verifier unchanged, targeting general mechanisms for unseen inputs, and leaving the original untouched.
   If you find a verifier bug mid-run, report and fix it openly, then re-lock, re-baseline, and re-measure prior runs.
6. Stop when measured gains plateau across distinct designs, or unmeasured designs stop yielding meaningful qualitative alternatives; record what limits further progress.

## Distill and report

7. Unless already small enough to review, rebuild the smallest change carrying most gain or the core qualitative benefit in a separate copy from the original, using a fresh context when available.
8. Run invariant tests; when measured, confirm the verifier is unchanged and run the locked verifier including final checks.
   Report discarded attempts, covered and uncovered invariants, and what limits further progress; weigh gain or expected benefit against complexity and risk, say if nothing survives, and leave landing to the user.
   For measured runs, add target, baseline, verified result, and gap to target in the same units.
   For unmeasured runs, add surviving changes, unverified qualitative effects and reasoning, and what only the user can judge, qualitative only, with no numbers.

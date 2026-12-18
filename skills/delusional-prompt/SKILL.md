---
name: delusional-prompt
description: Explore an aggressive, far-above-baseline target on one axis when the user requests a stretch or delusional prompt and success criteria are already settled.
---

# Delusional prompt

Use the aggressive target to direct the search.
Judge measured runs by verified gain, and leave what lands to the user.

## Check uncertainty and measurability

Stop and return open questions if undecided choices would change what counts as a good result.
When independent measurement is possible, use or build the verifier.
When it is impossible, disclose that first, name what only the user can judge, and run the invariants, exploration, and distillation below without proxy metrics.

## Lock the measurement

Run steps 1 and 2 for every run; run step 3 only when measurable.

1. Name the target axis and complaint; confirm the verifier measures that complaint on a realistic workload with correctness checks.
2. Name invariants and bounds on other axes (resource, cost, quality, and untested behavior others may depend on).
3. Lock a tamper-evident verifier, separating development and final checks when selection can overfit.
   Run the baseline on unchanged code, repeating it if noisy.
   Finish when axis, invariants, locked verifier, and baseline are recorded.

## Explore in a disposable copy

4. State the target, what may change, and what stays fixed (external contracts and persisted state).
5. Work in an isolated copy; both tuning and full redesigns are in scope.
   Keep the verifier unchanged and target general mechanisms for unseen inputs.
   If a verifier bug surfaces mid-run, report it, fix it openly, re-lock, and re-baseline.
   Finish with the original tree untouched.
6. Stop when measured gains plateau across distinct designs, or unmeasured designs stop yielding meaningful qualitative alternatives.
   Record what limits further progress.

## Distill and report

7. Rebuild the smallest change carrying most of the gain from the original (skip if already small enough to review), using a fresh context when available.
8. Run the locked verifier and tests when measured.
   - Measured: report target, baseline, verified result, gap (same units), discarded attempts, and covered/uncovered invariants.
   - Unmeasured: report changes attempted, unverified qualitative effects and reasoning, discarded attempts, and what only the user can judge (qualitative only, no numbers).
   - Both: weigh gain against complexity and risk, leave landing to the user, and say plainly if nothing survives.

---
name: delusional-prompt
description: Explore an aggressive, far-above-baseline target on one axis when the user requests a stretch or delusional prompt and success criteria are already settled.
---

# Delusional prompt

Use the aggressive target to direct the search.
Judge the outcome by verified gain when measurable, and leave the decision of what lands to the user.

## Check uncertainty and measurability

Stop and return open questions whenever undecided choices the user has not delegated would change what counts as a good result.

When independent measurement is possible, use one and build the verifier if it is missing.
When no independent measurement is possible, say so before starting and name what only the user can judge.
On the unmeasurable path, run the invariants, disposable exploration, and distillation below without inventing proxy metrics.

## Lock the measurement

Complete steps 1 and 2 for every run.
Complete step 3 only when the run is measurable.

1. Name the target axis and the complaint behind the request.
   Confirm the verifier measures that complaint on a realistic workload with correctness checks beside the metric.
2. Name invariants and bounds on other axes: resource, cost, or quality limits, plus untested behavior people may depend on.
3. Build or select the verifier so any edit to it is detectable.
   When selecting among attempts can overfit, iterate on a development measurement and reserve a final measurement untouched.
   Run the baseline on unchanged code, repeating it when noisy.
   Finish when the axis, invariants, locked verifier, and baseline are recorded.

## Explore in a disposable copy

4. State the target, what may change, and what stays fixed, covering external contracts and persisted state.
5. Work inside an isolated copy.
   Both tuning and full redesigns are in scope.
   Keep the locked verifier unchanged.
   Target general mechanisms that transfer to unseen inputs.
   If a verifier bug appears mid-run, surface it, fix it openly, re-lock it, and re-measure the baseline.
   Finish with the original tree untouched.
6. Stop when measured gains plateau across distinct designs, or on an unmeasurable run when distinct designs stop producing meaningful qualitative alternatives.
   Record what limits further progress.

## Distill and report

7. Treat the exploration as evidence, then rebuild the smallest change carrying most of the gain starting from the original.
   Skip the rebuild only when the exploration is already small enough to review.
   Use a fresh context when available.
8. Run the locked verifier and relevant tests on the distilled change when measured.
   - Measured run: report the target, baseline, verified result, and gap in the same units, plus discarded attempts, covered invariants, and uncovered invariants.
   - Unmeasured run: report changes attempted, unverified qualitative effects and reasoning, discarded attempts, and what only the user can judge.
     Describe unmeasured effects qualitatively only, with no numbers.
   - Both: weigh the gain against added complexity and risk, leave what lands to the user, and say plainly when nothing survives distillation.

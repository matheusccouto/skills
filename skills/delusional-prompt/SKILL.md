---
name: delusional-prompt
description: Run an impossible-target exploration on one measurable axis, when the user asks for the stretch or a delusional prompt and will accept the verified gain instead of the target, what counts as a good result is already settled, and a verifier the exploration cannot quietly edit can judge attempts during the run.
---

# Delusional prompt

Aim at a target the current design plausibly cannot reach by tuning, on one measurable axis.
The target is an instruction for the search, never a criterion for accepting the result.
The user asked for the stretch and accepts the verified gain instead of the target, so falling short is the expected outcome.

## Check the kind of uncertainty

This skill fits uncertainty about possibility, where what counts as a good result is already settled and a measurement can judge attempts during the run.
Stop and return the open questions when undecided choices the user has not delegated would change what a good result means.
Stop and say so when no independent measurement is possible, and name what the user would have to judge directly.
Never invent a proxy metric to make the run look measurable.

## Lock the measurement first

1. Name the axis and the complaint behind the request.
   Confirm the verifier measures that complaint on a realistic workload, with correctness checks beside the metric.
2. Name the invariants and the bounds on the other axes, such as memory, cost, or an accuracy floor.
   Include behavior people may depend on that no test covers, since a green suite says nothing about that behavior.
3. Build or pick the verifier before exploring, in a form where an edit by whoever explores would show.
   When choosing among attempts can overfit the measurement, iterate on a development measurement and keep a final one untouched.
   Run the verifier on the unchanged code, repeat it when the measurement is noisy, and record the baseline.

## Explore in a disposable copy

4. State the impossible target, what may change, and what must stay fixed, such as a public interface or stored data.
   A target the agent must hit becomes an incentive to game the measurement, so the report owes the real number and what blocked further gain, not the target.
5. Explore in an isolated copy.
   Replacing the design is in scope, not only tuning the current one.
   Never edit the verifier, weaken an assertion, drop a case, or shape the code to the measured inputs, such as caching answers only the workload asks for.
   A verifier bug found mid-run invalidates the baseline, so surface it, fix it openly, lock it again, and measure the baseline again.
6. Stop when gains flatten across different structures, and record what the wall is.

## Distill before anything lands

7. Treat the exploration as proof that a gain is possible, not as the deliverable.
   Mine it for the gains that hold up, then rebuild the smallest change that carries most of them, starting from the original code.
   Skip the rebuild only when the exploration is already small enough to review as it stands.
   Use a fresh context for this pass when one is available.
8. Run the locked verifier and the relevant tests on the distilled change.
   Report the impossible target, the baseline, the verified result, and the gap between them in the same units.
   Also report what you discarded, which invariants the checks actually covered, and what remains uncovered.
   Weigh the gain against the complexity and risk it adds, and leave what lands to the user.
   Say plainly when nothing survived distillation, since an exploration with no mergeable gain is a result too.

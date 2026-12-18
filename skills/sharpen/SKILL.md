---
name: sharpen
description: Sharpen a rough task request when the user asks to improve the prompt or surface what the request misses before running it.
metadata:
  upstream: https://github.com/cursor/plugins/tree/bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7/pstack/skills/sharpen
---

# Sharpen

Sharpen the user's request while keeping its goal and deliverable fixed.
If the request already covers steps 1 to 4, report that no sharpening is needed and stop unless the user asked to run it right away.

1. Name the relevant specialist role and any omitted preconditions or failure modes that affect the outcome.
2. Name the primary source material that specialist starts from instead of any summary or secondhand source in the request.
   If the request already names the primary material or needs none, state that instead.
3. Name the specific methods and tools that specialist uses.
4. Name an independent check, separate from both the user and the agent, that tests or verifies the result.
   If no check outside the user exists for the task, state what the user must judge directly.
5. Rewrite the request as a sharpened prompt that keeps the original goal and deliverable fixed and incorporates steps 1 to 4.
   When a prototype or small test can settle a choice, instruct the executing agent to run that test and recommend one option from observed results.
   List any product or preference choices that no test can settle separately for the user to decide.

Present steps 1 to 4, any open user choices, and the sharpened prompt, then stop unless the user asked to run it right away and no blocking user choices remain.

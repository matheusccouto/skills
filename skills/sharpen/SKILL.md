---
name: sharpen
description: Sharpen a rough task request when the user asks to improve the prompt or surface what the request misses before running it.
metadata:
  upstream: https://github.com/cursor/plugins/tree/bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7/pstack/skills/sharpen
---

# Sharpen

Sharpen the user's request while keeping its goal and deliverable fixed.
If it already covers steps 1 through 4, say no sharpening is needed and stop unless the user asked to run it right away.

1. Name the specialist role and omitted preconditions or failure modes affecting the outcome.
2. Name the primary source material that specialist starts from instead of any summary or secondhand source in the request, or state that the request already names primary material or needs none.
3. Name the specialist's specific methods and tools.
4. Name an independent check outside both user and agent that tests or verifies the result; if no check outside the user exists, state what the user must judge directly.
5. Rewrite the request into a sharpened prompt incorporating steps 1 through 4.
   Where a prototype or small test can settle a choice, instruct the executing agent to run it and recommend one option from observed results; list product or preference choices that no test can settle separately for the user to decide.

Present steps 1 through 4, open user choices, and the sharpened prompt, then stop unless the user asked to run it right away and no blocking user choices remain.

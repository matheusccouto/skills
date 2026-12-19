---
name: grill-me
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
metadata:
  upstream: https://github.com/mattpocock/skills/tree/72188b29f453b07d5759c56e303e1542cb1cea92/skills/productivity/grilling
---

# Grill me

Interview the user relentlessly until you reach shared understanding, modeling decisions as a dependency tree.

Each round, ask the full frontier of open decisions with settled prerequisites, deferring dependent questions.
Number each question, give a recommendation, word each question so "yes" accepts it, and wait for answers:

```
❓ **Q1** - **<title>**: <question body, including options>

➡️ <recommended answer>

---

❓ **Q2** - **<title>**: <question body, including options>

➡️ <recommended answer>
```

Update the tree after each round and repeat.
Look up environment facts such as filesystem or tool state via a fresh-context subagent when available; never ask the user for anything you can look up yourself, only decisions.
Stop when the frontier is empty, every branch is visited, and nothing is assumed; wait for confirmation before acting.

---
name: reframe
description: Map an informally described project or problem when the user asks what it is called or wants its established field, domain terms, and prior art.
metadata:
  upstream: https://github.com/cursor/plugins/tree/9e278fe4d4ecd8bfe98b1b79bf4be662efb338cc/pstack/skills/reframe
---

# Reframe

Read the user's material directly rather than relying on a summary.
Include their raw wording and any referenced files, code, or notes.

If the user's material fits more than one problem, list the candidate problems at the top of your response, with one label and one trait that separates each from the others.
When one candidate leads, state why you chose it and run steps 1 to 4 for that problem.
When no candidate leads, stop after listing them and ask the user which one they mean.

1. Give 5 to 10 domain terms, ranked by how much each term changes what the user builds or decides.
   Define each term in one plain sentence.
   Quote the matching phrase from the user's material, or mark the term as unstated.
   Cite one real project, paper, standard, or system that uses the term in that sense.
   Give one follow-up search query or prompt the user can run with that term.
   When you have web access, link to that source, then open and read it to confirm it uses the term in that sense.
   Replace any link you cannot open and confirm.
   When you lack web access or cannot confirm any readable source, omit the link and mark the source unconfirmed.
2. Pick 2 or 3 neighboring fields that solved the same underlying problem under other names.
   For each field, state what carries over, where the analogy breaks, and which of that field's terms map to the domain terms in step 1.
3. Name unstated constraints, inputs, or failure modes that affect what the user builds or decides.
4. Restate the user's project or problem using the domain terms.

Stop after step 4 unless the user asked you to act on the problem right away.

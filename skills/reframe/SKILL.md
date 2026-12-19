---
name: reframe
description: Map an informally described project or problem when the user asks what it is called or wants its established field, domain terms, and prior art.
metadata:
  upstream: https://github.com/cursor/plugins/tree/9e278fe4d4ecd8bfe98b1b79bf4be662efb338cc/pstack/skills/reframe
---

# Reframe

Read the user's raw wording and referenced files, code, or notes directly instead of a summary.
If the material fits multiple problems, list each candidate first with a label and one separating trait.
If one leads, state why and run steps 1 through 4; otherwise stop and ask which one they mean.

1. Give 5 to 10 domain terms ranked by impact on what the user builds or decides.
   For each term, write a one-sentence plain definition, quote the matching phrase from the user's material or mark it "unstated", cite one real project, paper, standard, or system using it in that sense, and give one follow-up search query or prompt using that term.
   With web access, link, open, and read the source to confirm that sense, replacing unconfirmable links.
   If you lack web access or cannot confirm a readable source, omit the link and mark it unconfirmed.
2. Name 2 or 3 neighboring fields that solved the same problem under other names, stating what carries over, where the analogy breaks, and which of their terms map to step 1.
3. Name unstated constraints, inputs, or failure modes affecting what the user builds or decides.
4. Restate the project or problem using the domain terms, then stop unless asked to act immediately.

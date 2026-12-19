---
name: research
description: Research a topic or question when you need verified facts from primary sources.
metadata:
  upstream: https://github.com/mattpocock/skills/tree/7739eaed7f8f3915437a8def198a6d0d7206dbc7/skills/engineering/research
---

# Research

If a topic has multiple interpretations, ask one clarifying question or state scope assumptions first.
Run steps 1 through 4 in a fresh-context subagent when available so raw reads stay out of the main thread; background it only when other work continues, or wait and deliver its result.
If no subagent tool is available, run steps 1 through 4 yourself.

1. Research primary sources such as official documentation, source code, specifications, first-party APIs, original filings, or raw datasets, tracing secondary-summary claims back to primary sources.
   Note versions or dates when relevant, record source conflicts, and continue until every part cites a primary source or is an explicit unknown.
2. Lead with the direct answer and explicit unknowns, citing an exact URL, local file path, or source command for every factual claim.
   Confirm every factual claim has a primary citation or explicit unknown before saving or returning.
3. Save to one Markdown file when asked to save, given a path, or asked for a research document.
   Use the requested path; otherwise match an existing repository research or notes folder and naming convention or `docs/research/<topic>.md`, and outside a repository use an existing notes folder or `<topic>-research.md` in the current directory.
   Set `<topic>` to a short hyphen-case slug, choosing a distinct slug if that path holds unrelated notes.
4. Return the direct answer, explicit unknowns, key citations, and any saved file path to the parent agent if running as a subagent, otherwise to the user.

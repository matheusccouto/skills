---
name: research
description: Research a topic or question when you need verified facts from primary sources.
metadata:
  upstream: https://github.com/mattpocock/skills/tree/7739eaed7f8f3915437a8def198a6d0d7206dbc7/skills/engineering/research
---

# Research

When the topic has multiple interpretations, ask one clarifying question before starting, or state your scope assumptions first.
If a subagent tool is available, dispatch a subagent with a fresh context window to run steps 1 to 4 so raw source reads stay out of the main conversation.
Run it in the background only when you have other work to continue; otherwise wait for its result and deliver it to the user.
If no subagent tool is available, run steps 1 to 4 yourself.

1. Research the topic against primary sources such as official documentation, source code, specifications, first-party APIs, original filings, or raw datasets.
   Trace any factual claim from a secondary summary back to its primary source.
   Note the source version or date when relevant, and record any conflict between primary sources.
   Continue until every part of the topic cites a primary source or is an explicit unknown.
2. Lead with the direct answer, and list any explicit unknowns.
   Cite an exact URL, local file path, or source command for every factual claim.
   Confirm every factual claim has a primary-source citation or an explicit unknown before saving or returning.
3. Save the findings to one Markdown file when the user asks to save them, gives a path, or requests a research document.
   Use the user's requested path when the user names one.
   Without a requested path inside a repository, match the existing research or notes folder and naming convention, or use `docs/research/<topic>.md`.
   Without a requested path outside a repository, use an existing notes folder or `<topic>-research.md` in the current directory.
   Set `<topic>` to a short hyphen-case slug of the topic, and choose a distinct slug if that path already holds unrelated notes.
4. When running as a subagent, return the direct answer, explicit unknowns, key citations, and any saved file path to the parent agent.
   Otherwise, return the direct answer, explicit unknowns, key citations, and any saved file path to the user.

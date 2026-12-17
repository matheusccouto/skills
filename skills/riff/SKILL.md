---
name: riff
description: Use when running the riff prose linter, checking a draft against the writing skill's WRT rules, or triaging riff findings.
---

# Riff

Run `riff <file>` to lint with the default rules plus any `riff.toml` selections (`extend-select`, `[[custom_rules]]`). Add `--select WRT` to run only the five writing-principle rules (`WRT001`-`WRT005`), or `--no-jev` to run static rules offline. Run `riff --compare <before> <after>` for a lexical token diff of numbers, names, qualifiers, and negations. Treat findings as alarms to verify against the source; a clean run still misses wrong units, swapped claims, and invented facts. Exit codes: `0` clean, `1` findings, `2` error or failed model request (treat as an incomplete run, never clean). Decision-model findings (`JEV`, `WRT`) carry a probability `p`: near `0.5` is a weak signal, near `1.0` a strong one; static findings (`CLR`, `RIF`) have no probability.

With the default rules enabled, one bad block often draws several overlapping findings. Keep every rule on; each catches cases its neighbours miss. Fix the underlying passage once, and re-run.

Fix what a finding points at, or waive it when the brief requires what the rule forbids. If you waive the same rule across many texts, its question, scope, or threshold is wrong: fix or ignore the rule in `riff.toml`, not the texts.

## Available rules

Run `riff --list-rules` for the full catalog and `riff --explain CODE` for one rule.

- **CLR** (static, readability and structure): sentence and paragraph length, reading grade, duplicate paragraphs, uniform rhythm, wall of text.
- **JEV** (decision model): semantic rules by band. `0xx` structure (preamble, premise-stacking, tie-back), `1xx` rhetoric (stakes inflation, quotable bait, formulaic close), `2xx` content (boilerplate, vague attribution, hollow significance), `3xx` diction (AI vocabulary, magic adverbs, ornate nouns). `4xx` clarity (passive voice, nominalization, wordy phrases, hedging), `5xx` plain language (negative statements, vague abstraction, weak intensifiers), `6xx` genre (buried conclusion, editorializing, changelog, resume, speech), `7xx` titles and headings.
- **RIF** (static, typography and markup): decorative unicode, heading case, hierarchy and form, bold-first bullets, single-item lists, revision badges.
- **WRT** (custom, defined via `[[custom_rules]]` in `riff.toml`): the `writing` skill's five principles as decision-model questions (`WRT001` buried lead, `WRT002` hidden actor, `WRT003` term drift, `WRT004` words without a new fact, `WRT005` text continuing past its last new fact).

A default subset of built-in rules runs automatically; genre-gated rules (such as `JEV6xx`, slide, and speech rules) fire only when `riff` classifies the document into their type, so keep classification on (or force a type with `--type <type>` on short excerpts). Enable off-by-default rules via `extend-select` in `riff.toml`.

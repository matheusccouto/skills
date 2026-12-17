---
name: riff
description: Use when linting a text with riff, the prose linter whose WRT rules check the writing skill's principles with a decision model.
---

# Riff

Lint with the `riff` command. A deployment may shadow that name with a wrapper that pins a reviewed version and injects credentials at run time; where one exists, it is the entry point and takes the same arguments, so the caller just runs `riff`. Add `--select WRT` to run only the writing-principle rules (WRT001-005, which encode the writing skill's principles); without it, the full rule catalog runs too. Exit code 1 means findings. Each finding carries a probability: near 0.5 is a weak signal, near 1 a strong one.

With the full catalog, one bad block draws several overlapping findings. That overlap is presentation noise, not detection error: each rule occasionally fires when its neighbours do not, so keep every rule on and read past the echo.

Disposition of a finding: fix what it points at, or waive it when the brief requires what the rule forbids. The same rule firing across many texts means its question or its scope is wrong, not the texts.

## Available rules

116 built-in rules in three families, plus the 5 custom WRT rules. Full catalog: the linter's `--list-rules`; one rule explained: `--explain CODE`.

- **CLR** (17, static, no model): structure and readability: sentence and paragraph length, reading grade, duplicate paragraphs, uniform lengths, wall of text.
- **JEV** (88, decision model): semantic rules in bands: 0xx structure (preamble, tie-back, buried conclusion), 1xx rhetoric (stakes inflation, quotable bait, formulaic close), 2xx content (boilerplate, vague attribution, hollow significance), 3xx diction (AI vocabulary, magic adverbs, ornate nouns). The remaining bands: 4xx clarity (passive voice, nominalization, wordy phrases, hedging), 5xx plain language (negative statements, vague abstraction, weak intensifiers), 6xx genre (editorializing, changelog, resume, speech), 7xx titles and headings.
- **RIF** (11, static): mechanical issues a model cannot see: decorative unicode, heading hierarchy and form, revision badges left in the text.
- **WRT** (5, custom, defined in the project riff.toml): the writing skill's five principles as decision-model questions.

60 rules are on by default. Genre rules (most of JEV6xx, slide and speech rules) only fire on their document type, which riff classifies in one extra call; that is why classification stays on. The project riff.toml adds 35 off-by-default rules that serve the writing principles, via extend-select. They group by principle. Lead: JEV003, JEV012, JEV014, JEV704, JEV705. Actors: JEV106, JEV401, JEV402. Exact word and claim force: CLR002, CLR013, JEV306, JEV307, JEV309, JEV404, JEV405, JEV406, JEV407, JEV408, JEV602. Length on new facts only: JEV005, JEV007, JEV009, JEV104, JEV107, JEV203, JEV208, JEV209, JEV210, JEV211, JEV212, JEV305, JEV504, JEV505. Documentation: JEV601, JEV603.

Setup, pinning, and backend notes live in the writing-linter README, beside the wrapper. Read it only when the command fails or the setup changes.

---
name: riff
description: Lint prose with riff for clarity and AI writing tells.
---

# Riff

```sh
uvx --from riff-lint riff "<file-or-url>"
```

Save pasted text to a temporary `.txt` file because `riff` cannot read stdin.
Pass `--type <type>` on short excerpts so genre-gated rules still fire.

## Interpreting findings

- Exit code `0` means clean, `1` means findings, and `2` means an error or incomplete run.
- Report results as partial when the model refuses a question, because `riff` discards that response and keeps the rest.
- `JEV` findings report a probability `p` from `0` to `1` above the rule threshold, where higher values are stronger signals.
- Verify `--compare` output against the source; a clean run still misses wrong units, swapped claims, and invented facts.

## Triaging

One bad passage often draws overlapping findings.
Keep all rules on, fix the passage once, and re-run.
Waive a finding only when the brief requires what the rule forbids.
When you waive the same rule across texts, adjust or ignore it in `riff.toml`, which `riff` discovers upward from the file.

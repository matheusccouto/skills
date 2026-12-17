---
name: riff
description: Lint prose with riff for clarity and AI writing tells.
---

# Riff

```sh
uvx --from riff-lint riff "<file-or-url>"
```

Save pasted text to a temporary `.txt` file because `riff` cannot read stdin.
Pass `--no-jev` for offline static checks, or `--type <type>` on short excerpts so genre-gated rules still fire.
Pass `--model <provider:model>` to override `riff.toml` or the `jev-latest` default.
Pass `--compare <source> <rewrite>` for a lexical claim diff, with `--waive TOKEN` for rephrasing.
Run `--list-rules`, `--explain CODE`, or `--help` for the full catalog and flags.

## Interpreting findings

- Exit code `0` means clean, `1` means findings, and `2` means an error or failed model request. Never treat exit code `2` as clean.
- If the model refuses one question, `riff` discards that response and keeps the rest. Report those results as partial.
- `JEV` decision-model findings carry a probability `p`, where near `0.5` is weak and near `1.0` is strong. `CLR` and `RIF` rules are static.
- Treat `--compare` output as a lexical alarm to verify against the source. A clean run still misses wrong units, swapped claims, and invented facts.

## Triaging

One bad passage often draws overlapping findings. Keep all rules on, fix the passage once, and re-run.
Fix what a finding points at, or waive it when the brief requires what the rule forbids.
If you waive the same rule across many texts, adjust or ignore it in `riff.toml` instead of working around it.

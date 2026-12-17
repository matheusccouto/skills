---
name: riff
description: Lint prose with riff for clarity and AI writing tells.
---

# Riff

```sh
uvx --from riff-lint riff "<file-or-url>"
```

Save pasted text or an unsaved draft to a temporary `.txt` file and remove it when done, because `riff` cannot read stdin.
Pass `--type <type>` on short excerpts so document-type rules still fire.
Pass `--compare <source> <rewrite>` for a lexical diff of claims between two files.

## Interpreting findings

- Exit code `0` means clean, `1` means findings, and `2` means an error or incomplete run.
- Report results as partial when `riff`'s decision model refuses a question, because `riff` discards that response and keeps the rest.
- `JEV` rule codes report a probability `p` from `0` to `1` whenever `p` exceeds the rule's threshold; higher `p` means higher confidence that the issue is present.
- Verify `--compare` output against the source; a clean run can still miss wrong units, swapped claims, and invented facts.

## Triaging

One bad passage often triggers overlapping findings.
Keep all rules enabled, rewrite the underlying passage as a whole rather than patching findings one by one, and re-run.
Leave a finding unfixed and note why only when the task or brief requires what the rule forbids.
When you leave the same rule unfixed across texts, adjust or ignore it in `riff.toml`, which `riff` discovers upward from the target file's path.

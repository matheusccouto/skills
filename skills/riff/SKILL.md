---
name: riff
description: Lint prose with riff for clarity and AI writing tells.
---

# Riff

## Workflow

1. Save pasted text or unsaved drafts to a temporary `.md` file for Markdown or `.txt` file for plain text, because `riff` cannot read stdin and skips Markdown rules on `.txt`, then delete temporary files when done.
2. Run `uvx --from riff-lint riff "<file-or-url>"`.
   When no decision-model key is configured, pass `--no-jev` to run static rules only.
   On short excerpts, pass `--type <type>` such as `email`, `memo`, `documentation`, or `report` so document-type rules fire; pass an invalid type name to print all built-in types.
3. Keep all rules enabled, rewrite each flagged passage whole rather than patching piecemeal, and re-run until exit code `0` or every remaining finding is justified below.
4. When revising a source file or draft, run `uvx --from riff-lint riff --compare "<source>" "<rewrite>"` separately because combining `<file>` with `--compare` skips linting.
   Verify `--compare` output manually against the source; a clean run can miss wrong units, swapped claims, and invented facts.

## Findings

- Exit code `0` means clean, `1` means findings, and `2` means an error or incomplete run.
- Report partial results with `--no-jev` or when the decision model refuses a question, because `riff` discards that response and keeps the rest.
- `JEV` rules report probability `p` from `0` to `1` above threshold; higher `p` means higher confidence.
- Leave a finding unfixed with a reason only when the task or brief requires what the rule forbids.
  Adjust or ignore recurring exceptions in `riff.toml`, discovered upward from the target file's path.

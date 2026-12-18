---
name: riff
description: Lint prose with riff for clarity and AI writing tells.
---

# Riff

## Workflow

1. Save pasted text or an unsaved draft to a temporary file, using `.md` for Markdown and `.txt` for plain text, because `riff` cannot read stdin and skips Markdown rules on `.txt` files.
   Delete temporary files when done.
2. Lint the target file:

```sh
uvx --from riff-lint riff "<file-or-url>"
```

   When no decision-model key is configured, pass `--no-jev` to run static rules only and report results as partial.
   On short excerpts, pass `--type <type>` so document-type rules still fire, using a built-in type: `academic_paper`, `article`, `blog_post`, `book_chapter`, `chat_message`, `documentation`, `email`, `essay`, `letter`, `marketing_copy`, `memo`, `notes`, `other`, `poem`, `presentation`, `press_release`, `product_description`, `release_notes`, `report`, `resume`, `review`, `script`, `sms`, or `social_post`.
3. Keep all rules enabled, rewrite each flagged passage as a whole rather than patching findings one by one, and re-run until `riff` exits `0` or every remaining finding is justified below.
4. When revising from a source file or draft, run claim comparison as a separate command because combining `<file>` with `--compare` skips linting:

```sh
uvx --from riff-lint riff --compare "<source>" "<rewrite>"
```

   Verify `--compare` output manually against the source; a clean run can still miss wrong units, swapped claims, and invented facts.

## Interpreting findings

- Exit code `0` means clean, `1` means findings, and `2` means an error or incomplete run.
- Report results as partial when running with `--no-jev` or when `riff`'s decision model refuses a question, because `riff` discards that response and keeps the rest.
- `JEV` rule codes report a probability `p` from `0` to `1` whenever `p` exceeds the rule's threshold; higher `p` means higher confidence that the issue is present.
- Leave a finding unfixed and note why only when the task or brief requires what the rule forbids.
  When the same rule stays intentionally unfixed across texts, adjust or ignore it in `riff.toml`, which `riff` discovers upward from the target file's path.

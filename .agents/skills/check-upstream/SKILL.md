---
name: check-upstream
description: Check imported skills for upstream GitHub updates. Use when checking upstream or syncing skills.
metadata:
  internal: true
---

# Check upstream

1. Run `uv run .agents/skills/check-upstream/scripts/check_upstream.py`, then re-run with `--skill <name> --diff` for each behind skill.
2. Present the upstream diff beside local edits and ask the user what to merge.
3. Apply approved changes while preserving local edits, update the SHA in `metadata.upstream`, then run `uv run .agents/skills/setup-skill/scripts/sync_manifests.py` and `uv run .agents/skills/setup-skill/scripts/validate.py`.

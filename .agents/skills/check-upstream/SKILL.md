---
name: check-upstream
description: Check imported skills for upstream GitHub updates. Use when checking upstream or syncing skills.
metadata:
  internal: true
---

1. Run `uv run .agents/skills/check-upstream/scripts/check_upstream.py`.
2. For any behind skill, re-run with `--skill <name> --diff`.
3. Present the upstream diff alongside any local edits and ask the user what to merge.
4. Apply approved changes while preserving local edits, update the SHA in `metadata.upstream`, then run:
   ```bash
   uv run .agents/skills/setup-skill/scripts/sync_manifests.py
   uv run .agents/skills/setup-skill/scripts/validate.py
   ```

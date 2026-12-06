---
name: setup-skill
description: Set up a skill in skills/. Use when creating a new skill or importing from GitHub.
metadata:
  internal: true
---

## New skill

Create `skills/<name>/SKILL.md`.

## Imported skill

1. Resolve the latest default-branch commit SHA for the upstream path.
2. Copy the upstream skill directory recursively into `skills/<name>/`.
3. In `skills/<name>/SKILL.md`, set `name: <name>` and pin `metadata.upstream`:
   ```yaml
   metadata:
     upstream: https://github.com/<owner>/<repo>/tree/<40-char-sha>/<upstream_path>
   ```

## Finalize

Ensure `skills/<name>/agents/openai.yaml` exists with `interface.display_name` and `interface.short_description`, then run:

```bash
uv run .agents/skills/setup-skill/scripts/sync_manifests.py
uv run .agents/skills/setup-skill/scripts/validate.py
```

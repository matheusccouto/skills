---
name: setup-skill
description: Set up a skill in skills/. Use when creating a new skill or importing from GitHub.
metadata:
  internal: true
---

# Setup skill

For a new skill, create `skills/<name>/SKILL.md`.

For an imported skill:

1. Resolve the latest default-branch commit SHA for the upstream path.
2. Copy the upstream skill directory recursively into `skills/<name>/`.
3. In `skills/<name>/SKILL.md`, set `name: <name>` and pin `metadata.upstream` to `https://github.com/<owner>/<repo>/tree/<40-char-sha>/<upstream_path>`.

Ensure `skills/<name>/agents/openai.yaml` has `interface.display_name` and `interface.short_description`, then run `uv run .agents/skills/setup-skill/scripts/sync_manifests.py` and `uv run .agents/skills/setup-skill/scripts/validate.py`.

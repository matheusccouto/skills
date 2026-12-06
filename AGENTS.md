# AGENTS.md

- Installable skills live in `skills/<name>/` (`SKILL.md` + `agents/openai.yaml`); repo-only skills live in `.agents/skills/` (`setup-skill`, `check-upstream`).
- Run scripts via `uv run` (PEP 723 dependencies live in script headers, not `pyproject.toml`).
- Never hand-edit `skills` in `.claude-plugin/plugin.json` or the `<!-- SKILLS:START -->` table in `README.md`; run `uv run .agents/skills/setup-skill/scripts/sync_manifests.py` instead.
- Validate before finishing: `uv run .agents/skills/setup-skill/scripts/validate.py` and `uvx ruff check . && uvx ruff format --check . && uvx ty check`.

# skills

Personal collection of [Agent Skills](https://agentskills.io/) for **Claude Code**, **Cursor**, **Codex**, **Antigravity**, **OpenCode**, and any tool compatible with `npx skills` or plugin marketplaces.

## Installing skills

### Using `npx skills` (works across all editors)

Install all skills:

```bash
npx skills add matheusccouto/skills
```

Install a specific skill:

```bash
npx skills add matheusccouto/skills --skill grill-me
```

### Editor-specific plugin & discovery support

- **Claude Code:** `.claude-plugin/marketplace.json` & `.claude-plugin/plugin.json`
  ```text
  /plugin marketplace add matheusccouto/skills
  /plugin install matheusccouto-skills@matheusccouto
  ```
- **Cursor:** `.cursor-plugin/plugin.json` pointing to `./skills/`.
- **Codex:** `.codex-plugin/plugin.json` pointing to `./skills/` (plus native `skills/` discovery).
- **Antigravity:** Native `skills/` and `.agents/skills/` discovery, or via `npx skills`.
- **OpenCode:** Native Agent Skills discovery (`.opencode/skills/`, `~/.config/opencode/skills/`, `.agents/skills/`) via `npx skills` (OpenCode plugins are JS/TS runtime hooks rather than skill manifests).

## Skills

<!-- SKILLS:START -->
| Skill | Description | Source |
| --- | --- | --- |
| [`agents-md`](./skills/agents-md/SKILL.md) | Create, update, or prune minimal AGENTS.md files. Use when authoring, editing, auditing, or compressing AGENTS.md or CLAUDE.md. | Original |
| [`github-settings`](./skills/github-settings/SKILL.md) | Configure GitHub repository settings, branch rulesets, security, and Dependabot. Use when setting up or hardening a GitHub repo. | Original |
| [`grill-me`](./skills/grill-me/SKILL.md) | Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases. | [mattpocock/skills](https://github.com/mattpocock/skills/tree/72188b29f453b07d5759c56e303e1542cb1cea92/skills/productivity/grilling) |
| [`no-ai-slop`](./skills/no-ai-slop/SKILL.md) | The No AI Slop Manifesto. Use when writing, reviewing, or refactoring code, docs, plans, or messages with AI. | Original |
| [`riff`](./skills/riff/SKILL.md) | Lint prose with riff for clarity and AI writing tells. | Original |
| [`show-me`](./skills/show-me/SKILL.md) | Help the user understand the current topic visually with concise diagrams, code-shape sketches, and focused HTML artifacts. | [humanlayer/skills](https://github.com/humanlayer/skills/tree/bba9d13ab34f0a87f1cc33df4dd196372393ddfc/plugins/show-me/skills/show-me) |
| [`twitter`](./skills/twitter/SKILL.md) | Read X (Twitter) posts, threads and profiles via Teapawt fetched through Exa, no login or browser. | Original |
| [`unslop`](./skills/unslop/SKILL.md) | Cut AI tells from any writing. | [cursor/plugins](https://github.com/cursor/plugins/tree/21fd23b108e61ccfbc99f48a07a3168dbec8e052/pstack/skills/unslop) |
| [`write-for-agents`](./skills/write-for-agents/SKILL.md) | Write or edit documents an agent consumes, including skills, AGENTS.md, CLAUDE.md, and pointer-linked docs. | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/productivity/writing-for-agents) |
| [`write-for-humans`](./skills/write-for-humans/SKILL.md) | Draft or edit prose a reader must act on or rely on for facts. | Original |
| [`write-skills`](./skills/write-skills/SKILL.md) | Use when deciding whether a skill should exist, designing or creating a new Agent Skill, or auditing, editing, merging, and retiring existing skills. Not for general prose, project instruction files like AGENTS.md or CLAUDE.md, or syncing upstream skill packages. | Original |
| [`zen-of-python`](./skills/zen-of-python/SKILL.md) | The Zen of Python (PEP 20) principles. Use when writing, reviewing, or refactoring code. | Original |
<!-- SKILLS:END -->

## Maintaining this repository

Repo-only maintenance skills live in `.agents/skills/` (`setup-skill` and `check-upstream`) with their scripts encapsulated inside each skill folder, so they work inside this repo without being exposed to external `npx skills` or plugin installs.

- **Validate skills, links, manifests, and README sync:**
  ```bash
  uv run .agents/skills/setup-skill/scripts/validate.py
  ```
- **Sync plugin manifests and README table after adding/editing skills:**
  ```bash
  uv run .agents/skills/setup-skill/scripts/sync_manifests.py
  ```
- **Check imported skills for upstream updates:**
  ```bash
  uv run .agents/skills/check-upstream/scripts/check_upstream.py
  uv run .agents/skills/check-upstream/scripts/check_upstream.py --skill grill-me --diff
  ```
- **Lint, format, and typecheck:**
  ```bash
  uvx ruff check .
  uvx ruff format --check .
  uvx ty check
  ```

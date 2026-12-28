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
| [`delusional-prompt`](./skills/delusional-prompt/SKILL.md) | Explore an aggressive, far-above-baseline target on one axis when the user requests a stretch or delusional prompt and success criteria are settled. | Original |
| [`explain-with-audio`](./skills/explain-with-audio/SKILL.md) | Generate an audio explanation of a topic when the user asks for an audio explainer or spoken explanation of a subject. | Original |
| [`first-principles`](./skills/first-principles/SKILL.md) | Rethink from first principles a stuck problem or a costly, hard-to-reverse decision whose accepted approach rests on inherited assumptions, unquestioned conventions, or limits nobody can explain. | [sorrycc/skills](https://github.com/sorrycc/skills/tree/46dcafce7ec7a8a0ba3524a4647b370661a09465/skills/first-principles) |
| [`github-settings`](./skills/github-settings/SKILL.md) | Configure GitHub repository settings, branch rulesets, security, and Dependabot. Use when setting up or hardening a GitHub repo. | Original |
| [`grill-me`](./skills/grill-me/SKILL.md) | Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases. | [mattpocock/skills](https://github.com/mattpocock/skills/tree/72188b29f453b07d5759c56e303e1542cb1cea92/skills/productivity/grilling) |
| [`mutation-testing`](./skills/mutation-testing/SKILL.md) | Verify whether tests detect faults in changed or existing code or regression fixes, or when mutation testing is requested. | Original |
| [`no-ai-slop`](./skills/no-ai-slop/SKILL.md) | The No AI Slop Manifesto. Use when writing, reviewing, or refactoring code, docs, plans, or messages with AI. | Original |
| [`ontology`](./skills/ontology/SKILL.md) | Design a domain model, schema, or glossary, or audit whether code and its data model agree. | Original |
| [`reframe`](./skills/reframe/SKILL.md) | Map an informally described project or problem when the user asks what it is called or wants its established field, domain terms, and prior art. | [cursor/plugins](https://github.com/cursor/plugins/tree/9e278fe4d4ecd8bfe98b1b79bf4be662efb338cc/pstack/skills/reframe) |
| [`repomix`](./skills/repomix/SKILL.md) | Pack a codebase or a subsystem with Repomix when missing a file is the main risk, such as exhaustive audits, what a change touches, or how an unfamiliar repository fits together, and when a pack needs its ignores or size fixed. | Original |
| [`research`](./skills/research/SKILL.md) | Research a topic or question when you need verified facts from primary sources. | [mattpocock/skills](https://github.com/mattpocock/skills/tree/7739eaed7f8f3915437a8def198a6d0d7206dbc7/skills/engineering/research) |
| [`retro`](./skills/retro/SKILL.md) | Use when the user wants a retro of an agent session, looking at corrections, workarounds, wasted turns, broken checks, missing access, or instructions that no longer earn their place. | Original |
| [`riff`](./skills/riff/SKILL.md) | Lint prose with riff for clarity and AI writing tells. | Original |
| [`sharpen`](./skills/sharpen/SKILL.md) | Sharpen a rough task request when the user asks to improve the prompt or surface what the request misses before running it. | [cursor/plugins](https://github.com/cursor/plugins/tree/bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7/pstack/skills/sharpen) |
| [`show-me`](./skills/show-me/SKILL.md) | Help the user understand the current topic visually with concise diagrams, code-shape sketches, and focused HTML artifacts. | [humanlayer/skills](https://github.com/humanlayer/skills/tree/bba9d13ab34f0a87f1cc33df4dd196372393ddfc/plugins/show-me/skills/show-me) |
| [`twitter`](./skills/twitter/SKILL.md) | Read X (Twitter) posts, threads and profiles via Teapawt fetched through Exa, no login or browser. | Original |
| [`unslop`](./skills/unslop/SKILL.md) | Cut AI tells from any writing. | [cursor/plugins](https://github.com/cursor/plugins/tree/2f87c854fe3e2fcda44ca86b46ede35aad3c46b7/pstack/skills/unslop) |
| [`unslop-ui`](./skills/unslop-ui/SKILL.md) | Cut AI-generated UI tells when building, redesigning, simplifying, or reviewing a user interface, page, dashboard, form, or component. | Original |
| [`write-agents-md`](./skills/write-agents-md/SKILL.md) | Create, update, or prune minimal AGENTS.md files. Use when authoring, editing, auditing, or compressing AGENTS.md or CLAUDE.md. | Original |
| [`write-for-agents`](./skills/write-for-agents/SKILL.md) | Write or edit agent prompts, pointer-linked reference docs, and task specs an agent executes. | [mattpocock/skills](https://github.com/mattpocock/skills/tree/321658273cb1d20b76026717d027d505790106d4/skills/productivity/writing-for-agents) |
| [`write-for-humans`](./skills/write-for-humans/SKILL.md) | Draft or edit prose a human reader must act on or rely on for facts. | Original |
| [`write-skills`](./skills/write-skills/SKILL.md) | Create, audit, edit, merge, or retire skills, or decide whether a skill should exist. Use when skills overlap, misfire, fail to trigger, or bloat context. | Original |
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

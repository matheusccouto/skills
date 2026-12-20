---
name: repomix
description: Pack a codebase with Repomix for exhaustive or cross-cutting questions about how code connects, what a change touches, or how an unfamiliar repository works.
---

# Repomix

Judge the question shape, with no token cutoff, and state full, scoped, or no pack in one line with the reason.
Pack whole, when it fits with room to work, for exhaustive answers, unknown vocabulary, spread evidence, or repeated questions on one cached pack.
Pack scoped when the subsystem is clear but borders are unreliable, similar-but-wrong code abounds, or editing room is tight.
Skip the pack for a known locus, a precise edit, or a confident grep.
A truncated pack is worse than honest exploration.

## Pack

Repomix needs Node 22 or newer.
Run `npx repomix@latest --token-count-tree 1000` first, report the size, and inspect the largest files.
Counts use `o200k_base`, so treat them as estimates for other models.
Then pack with `npx repomix@latest`, reuse one stable pack, and put the question after it.
Use `--remote owner/repo` for public repositories and a local checkout for private ones.
Keep search, reading, and tests on, and confirm load-bearing claims in the real file, because presence differs from attention.

## Ignore

Custom patterns win first, then ignore files, then built-in defaults.
Defaults exclude `node_modules`, virtual environments, caches, and lockfiles.
Ignore files are nested `.gitignore`, `.git/info/exclude`, `.ignore`, and `.repomixignore`.
Config adds `ignore.customPatterns` and `-i, --ignore` adds CLI patterns, which add to config patterns in 1.19.0.
`--no-gitignore`, `--no-dot-ignore`, and `--no-default-patterns` disable a layer and admit all it held back.
`--include` never pierces an ignore, ignored paths fail silently, and a small pack usually means an ignore won.
`--stdin` takes paths from `git ls-files` or `rg -l`, still under ignore rules.
Defaults miss committed generated code, snapshots, fixtures, golden and data files, notebooks with outputs, minified files, and legacy duplicates.
Nested build output slips through, because `dist/**` anchors at the root.
Only a root `.env` is ignored, so `.env.local` and `apps/api/.env` enter with content.
Add `-i "**/dist/**,**/.env*"` when the repository has those shapes.
Exclude the misleading before the merely large, since similar-but-wrong code costs more than neutral volume.
Migrations and fixtures are noise for architecture and the answer for behavior.
Declare each exclusion and its reason.
Secretlint drops a whole file on a known credential format.
Free-text passwords and personal data in fixtures pass it, so it is only a safety net.

## Scope and compress

Narrow with `--include "src/**,docs/**"` plus `--include-full-directory-structure` to keep the whole tree visible.
Tier packs with config `output.patterns`, which has no CLI equivalent.
First match wins in entries like `{"pattern": "src/**", "compress": true}`, a bare pattern is full, and `directoryStructureOnly: true` is tree only.
Pass external config with `-c` to leave the repository untouched, keeping full content where behavior matters.
`--compress` gives coarse orientation, not a faithful map.
On Python it keeps signatures, docstrings, some body lines, and comments, and drops branches and returns.
Languages without a parser, such as Scala in testing, fall back to full content, so measure the saving.
Keep full content for behavior, since structure shows where things live and loses what they do.
`--remove-comments` strips Python docstrings too, so keep comments with domain rules, contracts, or rationale.

## Traps

Write packs outside the repository, or keep one stable output name.
A different `-o` name later packs the earlier custom-named pack, while default and repeated names stay excluded.
Most-changed files sort to the end of the pack.
A `repomix.config.ts` or `.js` executes code and processors run commands, so a cloned repository carries Makefile-level trust.
`--remote-trust-config` opts into that trust for remote packs.
The MCP server greps a packed snapshot for shell-less clients, and an agent with shell gains nothing from it.

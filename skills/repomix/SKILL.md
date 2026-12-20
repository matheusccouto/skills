---
name: repomix
description: Pack a codebase or a subsystem with Repomix when missing a file is the main risk, such as exhaustive audits, what a change touches, or how an unfamiliar repository fits together, and when a pack needs its ignores or size fixed.
---

# Repomix

Repomix packs a repository into one file, so you read the whole system instead of guessing which files to open.
Use it when missing a file is the main risk, since search only finds the vocabulary you already know.

Pack whole when the answer must be exhaustive or the connections are the point: every place a rule is enforced, what a change touches, whether a pattern holds everywhere, duplicated or dead code, how an unfamiliar system fits together.
Skip it when you know the file, the bug is localized, an exact search settles it, or the edit is precise.
Scope it when you know the subsystem but not its borders.
Judge fit against your actual context window, leaving room to verify and edit, and say which you chose and why in one line.
An exhaustive question that doesn't fit doesn't become a scoped one for free, so partition the repository into complete packs by subsystem, with root, shared, and config files in a pack of their own so the partitions add up to the whole, or say the answer isn't exhaustive and name what you didn't read.

## Build and read

1. A `repomix.config.ts` or `.js` in the repository runs code on load, so pass your own `-c` config for one you don't trust, where an empty `{}` is enough to stop the repository's config from loading.
2. Run `npx repomix --token-count-tree 1000 -i "**/.env*" -o /tmp/<repo>-pack.xml`, lowering the threshold to see small noise.
   This run already writes a pack, so the secret exclusion belongs in it.
3. Repack without the noise the tree showed, as in `-i "**/dist/**,**/.env*,fixtures/**"`, always outside the repository.
   Use `--remote owner/repo` for a public repository you haven't cloned, and clone private ones first.
4. Read the whole pack, in sequential ranges when one call truncates it.
   Substituting blind search for that reading recreates the problem the pack exists to solve.
5. Then search the real files mechanically for the terms, aliases, and implicit forms the reading taught you, because that's what supports "every place."
   Ignores shape that search too, so point it at ignored directories explicitly when they matter.
   Confirm load-bearing claims in the real files, and run tests when code changes.

Repack after edits, since a stale pack answers about code that no longer exists.

## Leave files out

Repomix respects nested `.gitignore`, and its defaults drop `node_modules`, virtual environments, lockfiles, and caches.
Vendored dependencies still get in, so remove what the token tree actually shows with `-i` globs.
`--include "src/**,docs/**"` keeps only a subsystem instead, and `--include-full-directory-structure` keeps the map.

Remove misleading code before merely large code, since a legacy copy, vendored fork, or generated code can make you answer from the wrong version.
Check whether the legacy copy is still imported first, because live legacy code belongs in an exhaustive answer.
Then come fixtures, snapshots, data files, notebooks with outputs, and minified bundles.
Bulk is often partly relevant, so leave it out of the pack and read the subset tied to the question separately.
Nothing is banned by category, and the user should hear what you left out.

Nested build output gets in, because the default anchors at the root, so `packages/web/dist/` needs `**/dist/**`.
Only a root `.env` is ignored, so `.env.local` arrives with its content.
`**/.env*` also drops `.env.example`, which you can read directly when configuration matters.
An include can't bring back an ignored file, so a surprisingly small pack usually means an ignore won.
Pack that directory alone, as in `npx repomix src/generated -o /tmp/<repo>-generated.xml`, rather than disabling an ignore layer and admitting everything it held back.

## Compress

`--compress` keeps signatures, types, imports, and docstrings, and drops most bodies.
Use it for breadth, to orient yourself or find where things live, and check that the size actually dropped.
It can't answer behavior, because the branches and returns are exactly what it removed.
Compress to find the core, then read the core in full, scoping by package first when even the compressed pack is too large.

A tiered pack does both at once, worth it when the core is clear and the periphery is large, and risky when the core's border is the thing in doubt:

```json
{"output": {"patterns": [
  {"pattern": "src/payments/**/*"},
  {"pattern": "src/**/*", "compress": true},
  {"pattern": "**/*", "directoryStructureOnly": true}
]}}
```

First match wins, a bare pattern means full content, and `-i` exclusions still apply on top of the tiers.
Pass it with `-c /tmp/repomix.json`.

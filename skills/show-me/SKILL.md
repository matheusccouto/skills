---
name: show-me
description: Help the user understand the current topic visually with concise diagrams, code-shape sketches, and focused HTML artifacts.
disable-model-invocation: true
metadata:
  upstream: https://github.com/humanlayer/skills/tree/bba9d13ab34f0a87f1cc33df4dd196372393ddfc/plugins/show-me/skills/show-me
---

# Show me

Explain the topic visually with minimal prose, no preamble, and the smallest view that makes the key point clear.

## Formats

- Show logic or algorithms as indented pseudocode.
- Show runtime control flow as an indented call tree.
- Show UI structure as an indented `<Component> (path)` tree with relevant hooks, state, and module boundaries.
- Show file responsibilities or refactors as a shallow box-drawing file tree with inline `#` comments.
- Show interactions, control flow, or data flow in Mermaid.
- Show changes to an existing shape as a headerless `diff` in that same shape, such as a component tree, file layout, call tree or stack, or state and control flow:

```diff
 <SessionPage> (apps/example/src/routes/session.tsx)
   useSessionEvents()
   <SessionToolbar>
+    <RunSkillButton> (packages/ui)
```

```diff
 src/
 ├── commands/
+│   └── show-me.ts       # expands the slash command
 ├── sessions/
-└── transport.ts
+└── transport/
+    ├── client.ts
+    └── stream.ts
```
- Show a full code block when most of it is new, when omitting context hides ownership or order, or when the user needs a copyable target.
- For visual UI, layouts, state comparisons, or concepts too dense for Mermaid, write one focused responsive HTML diagram, infographic, or short slide deck matching product colors, typography, spacing, and components with real labels and data, then open it via `open path/to/show-me-{description}.html`.

## Scope and placement

- Place each visual beside its supporting text.
- Include only calls, files, props, states, and boundaries needed for the current question or options.
- Use one or several views as needed without overwhelming the user.

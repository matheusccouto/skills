---
name: unslop-ui
description: Cut AI-generated UI tells when building, redesigning, simplifying, or reviewing a user interface, page, dashboard, form, or component.
---

# Unslop UI

For web product interfaces, delete until only what the user acts on remains, keeping facts and actions dense work requires.

## Text

- Delete sublabels that restate the label; keep format or rules the user needs before acting inline, and move the rest to tooltips.
- Use one plain term per concept; keep codebase jargon in code.
- Show each fact once, unless repetition aids comparison; give each input one label, sublabel only for an error code.
- Write literal headings and copy; buttons name the exact action ("Create project").
- Skip eyebrow labels, zero-padded numbering, all caps, and `word · word` joins.

## Elements

- Delete counts, timestamps, KPI tiles, and share bars the user cannot act on.
- Use the fewest borders possible, unnested, with no colored left border as decoration.
- Use a badge only for an exception, and color only for meaning, never as the only signal.
- Skip glows, gradients, pulsing dots, and decorative/sparkles icons; match icon to meaning.
- Hide inapplicable sections, unless hiding blocks discovery; empty-state CTA only when the user can add the missing data.
- Use one filled primary button per task and one modal at a time, unless confirmation must interrupt editing.

## Layout

- Group related items close, larger gaps between groups; put each control beside what it changes.
- Give each view one dominant element; keep the main task above the fold at 14-inch and narrow widths.
- When the project has a shared container, use it at full width before wrapping/truncating.
- Reserve loading/hover/selected space; keep font weight fixed on selection.

## Behavior

- When rows have no nested controls, make the full row clickable, cue visible before hover.
- Show a summary first; cap long lists with "Show more" when search and pagination are not the task.
- For loads long enough to notice, use one skeleton matching the final layout; empty state only after load.
- Keep shareable tabs and filters in the URL, and sensitive or ephemeral state out of it.
- Reuse sound existing components; apply each change to sibling pages where the same pattern holds.
- Use monospace only for machine text, and draw charts with straight lines, square marks, and isolated points shown.
- When a large redesign has no settled direction, draw three structurally different options and wait for a choice.
- When the interface can run, screenshot it before showing; check text volume, hierarchy, alignment, and empty space; delete more; repeat until clean.

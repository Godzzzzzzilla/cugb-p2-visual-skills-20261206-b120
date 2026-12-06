---
name: edit-scientific-schematic
description: Create or edit 科研示意图生成与编辑 with source-linked scientific content, editable native objects, and actual rendered previews.
---

# 科研示意图生成与编辑

Extract a typed entity/relation inventory with source passage/page for every entity and edge. Distinguish containment, temporal order, association and causation; containment is a boundary, not an arrow. Make an initial graph before layout. Preserve uncertainty and signed directions. Use meaningful grouped regions, consistent object sizes, orthogonal/curved routes that avoid text, and a reading direction matching the scientific narrative. Do not connect co-occurring nouns arbitrarily. On editing tasks inspect the original SVG/draw.io source, identify requested element IDs, and patch only those elements; preserve all unrelated labels, values, geometry, layers and IDs. Do not regenerate an existing source from a screenshot. Export the edited source itself, not a separately redrawn approximation. Provide before/after change ledger linked to source IDs and explain every changed scientific relationship. Test editing a label and re-exporting before final delivery.

Read [runtime.md](references/runtime.md) before executing the case. The goal is an actual useful figure/deck with scientific fidelity, not a check report alone.

Use the working artifact-authoring support in runtime.md where appropriate; spend the majority of the run producing and refining the requested scientific artifact, not audit-only outputs.

Scoped SVG edits now support a single styled nested tspan without flattening typography; complex mixed runs still require an explicit tspan edit. Re-render the actual edited source to check label fit. Preserve the scientific structure and unaffected content.

For mixed scientific SVG labels, scoped patch operations may specify tspan_updates:[{index,expected,text}]. This modifies only the explicitly identified leaf text span, preserving other formula/charge/subscript spans and their styles. Never replace a complex label by flattening all scientific runs. Check the rendered scientific symbol after export.

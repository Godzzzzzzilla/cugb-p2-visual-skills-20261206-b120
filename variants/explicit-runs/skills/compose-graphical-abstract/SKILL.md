---
name: compose-graphical-abstract
description: Create or edit Graphical Abstract with source-linked scientific content, editable native objects, and actual rendered previews.
---

# Graphical Abstract

Read the actual study and identify its central question, method, one or two load-bearing findings and bounded conclusion. Select a single-page visual narrative before drawing: left-to-right problem/method/result or a justified spatial mechanism. Use panels only when they clarify evidence; avoid a poster packed with unrelated icons. Preserve the distinction between a conceptual mechanism and a measured result. Link each quantitative inset to actual rows/figures and preserve units/conditions; diagrams are not data. Keep scientific object identity, spatial hierarchy, scale bars and compartments accurate. Replace long prose with short labels and an informative caption; do not delete limitations that change the conclusion. Check canvas dimensions, minimum readable size, contrast and arrow semantics at the requested final physical size. Preserve supplied template/starting figure on edit tasks; use one editable source for SVG, PDF and PNG exports. Include panel-to-evidence ledger and alternatives rejected for unsupported implications. Raster decorative images cannot carry editable labels or replace scientific vector content.

Read [runtime.md](references/runtime.md) before executing the case. The goal is an actual useful figure/deck with scientific fidelity, not a check report alone.

Use the working artifact-authoring support in runtime.md where appropriate; spend the majority of the run producing and refining the requested scientific artifact, not audit-only outputs.

Scoped SVG edits now support a single styled nested tspan without flattening typography; complex mixed runs still require an explicit tspan edit. Re-render the actual edited source to check label fit. Preserve the scientific structure and unaffected content.

For mixed scientific SVG labels, scoped patch operations may specify tspan_updates:[{index,expected,text}]. This modifies only the explicitly identified leaf text span, preserving other formula/charge/subscript spans and their styles. Never replace a complex label by flattening all scientific runs. Check the rendered scientific symbol after export.

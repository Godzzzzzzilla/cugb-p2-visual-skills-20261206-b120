---
name: plot-source-linked-data
description: Create or edit 科研数据图表生成与编辑 with source-linked scientific content, editable native objects, and actual rendered previews.
---

# 科研数据图表生成与编辑 — evidence-led production

Choose the requested quantitative chart from actual source data. Preserve exact row/column/series/units after sorting and filtering. Missing values are not zeros; absent statistical summaries are not invitation to calculate significance. Correct supplied uncertainty must be visible and its definition stated. Repeated comparable panels share actual plotting-area dimensions, units and uncertainty definitions. Use matplotlib text-preserving SVG/PDF output; add direct labels, restrained colors, sensible tick formatting and readable error bars. Verify one or more displayed values in EACH series against source cells, as well as legend order and error interpretation. Do not force a heatmap, boxplot, multi-panel figure or existing plotting project into the bundled simple CSV chart interface. Modify/adapt the source as needed, retain reproducible code and source mapping.

# Evidence-led scientific figure
Design the visual from the scientific message, not from the convenience of a generic node renderer. Before drawing, identify one claim, the scientific entities and relation types that support it, the source evidence, and the final-size reading order. Then create a figure that communicates that particular relationship. Use real geometry or biological/physical structure where needed; a row of rounded text boxes is not a universal representation.

Choose the composition: quantitative grid for comparable measurements; schematic plus a subordinate data panel for mechanism validation; image plate plus quantification for microscopy; or an asymmetric mixed figure for a central scientific argument. A hero panel gets the largest evidence area. Use direct labels and a shared legend where it reduces eye travel. One restrained palette, a few meaningful line types, strong typographic hierarchy and measured label padding. Use whitespace to separate scientific roles; decorative repeated cards are unnecessary. At final physical size, labels and uncertainty must remain legible. Do not replace canonical scientific capitalization with title case.

Preserve every scientific entity, direction, condition and quantitative channel. Containment must be visually different from interaction; correlation different from causation; measured finding different from proposed mechanism. Draw arrows and T-bars as visible native paths if the actual export renderer loses SVG markers. Avoid hiding arrowheads beneath filled target objects. Keep editable text and source-linked groups, not outlined or rasterized labels.

For an edit task: inspect original IDs/layers, patch the requested source objects and preserve all unaffected quantities/geometry. Export the same edited source rather than a second drawing. For a new task: use direct SVG paths/groups/text or the declared native tool and meaningful scientific primitives. Match the actual output format, panel count and export dimensions. Render at final size and inspect labels/flow/legend/units. Scientific semantics take priority over aesthetic symmetry.

Read [execution.md](references/execution.md) for platform contract, asset extraction, actual rendering and failure handling.

Scoped SVG edits now support a single styled nested tspan without flattening typography; complex mixed runs still require an explicit tspan edit. Re-render the actual edited source to check label fit. Preserve the scientific structure and unaffected content.

For mixed scientific SVG labels, scoped patch operations may specify tspan_updates:[{index,expected,text}]. This modifies only the explicitly identified leaf text span, preserving other formula/charge/subscript spans and their styles. Never replace a complex label by flattening all scientific runs. Check the rendered scientific symbol after export.

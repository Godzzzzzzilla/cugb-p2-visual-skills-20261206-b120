---
name: draw-grounded-pathways
description: Create or edit 生物机制图与通路图 with source-linked scientific content, editable native objects, and actual rendered previews.
---

# 生物机制图与通路图

Read primary biological materials rather than a pathway name alone. Extract species, gene/protein identities, complex membership, compartments and evidence for individual interactions. Differentiate direct experimental evidence, author model, cited mechanism and your inference. Keep activation arrows, inhibition T-bars, binding, modification and transport visually distinct. Preserve condition, dosage, cell type and direction; “B is inhibited by A” means A inhibits B. Unknown interactions stay unconnected or explicitly uncertain, never inferred because the pathway is familiar. Put membrane receptors in the membrane and translocation endpoints in the proper compartments only when supported. Draw feedback arcs around the main path and label conditions locally. Use dashed edges for uncertain mechanisms with an explicit legend, not numeric confidence invented by the model. Do not imply abundance through node size or color without a defined scale and source data. Check every edge against its source sentence including negation and causal strength. The editable file must have named nodes, edges and text objects. Source-preserving edits and actual source-to-PNG/PDF exports are required; do not merely offer a Mermaid description or raster drawing.

Read [runtime.md](references/runtime.md) before executing the case. The goal is an actual useful figure/deck with scientific fidelity, not a check report alone.

Scoped SVG edits now support a single styled nested tspan without flattening typography; complex mixed runs still require an explicit tspan edit. Re-render the actual edited source to check label fit. Preserve the scientific structure and unaffected content.

For mixed scientific SVG labels, scoped patch operations may specify tspan_updates:[{index,expected,text}]. This modifies only the explicitly identified leaf text span, preserving other formula/charge/subscript spans and their styles. Never replace a complex label by flattening all scientific runs. Check the rendered scientific symbol after export.

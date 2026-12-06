---
name: adapt-academic-deck-template
description: Create or edit 学术PPT模板与格式适配 with source-linked scientific content, editable native objects, and actual rendered previews.
---

# 学术PPT模板与格式适配

Inspect target template ZIP, theme, slide masters, layouts, placeholders and page dimensions before changing content. Open the actual template with Presentation(template_path), choose its existing slide_layout by placeholder purpose/name, and create pages from it rather than Presentation() plus copied colors. If adapting an existing deck, inventory its slide/shape/content IDs and transfer content with explicit old→new mappings while preserving charts/media/notes and source references. Do not simply assign an unrelated slide_layout across presentations: clone/remap relationships properly or reconstruct native objects in the target template. Never flatten entire slides to images. Retain theme fonts/colors when required; use proper CJK fonts and document any fallback after rendering. Respect title/body/footer placeholders, safe margins, aspect ratio and master objects. Use the specified exact page count and content scope. Reflow text before reducing font size; split pages only when allowed. Keep plots proportional, axes/legends readable, and editable text editable. Audit the entire deck, not just opening slides: layout relationships, out-of-bounds shapes, title hierarchy, references, page numbers and image survival. Export actual PPTX and inspect all rendered pages; fix font substitutions and clipping. Deliver a per-slide template conformity table, shape mappings, font manifest, change log and real previews. A palette match is not proof of template inheritance.

Read [runtime.md](references/runtime.md) before executing the case. The goal is an actual useful figure/deck with scientific fidelity, not a check report alone.

Use the working artifact-authoring support in runtime.md where appropriate; spend the majority of the run producing and refining the requested scientific artifact, not audit-only outputs.

Scoped SVG edits now support a single styled nested tspan without flattening typography; complex mixed runs still require an explicit tspan edit. Re-render the actual edited source to check label fit. Preserve the scientific structure and unaffected content.

For mixed scientific SVG labels, scoped patch operations may specify tspan_updates:[{index,expected,text}]. This modifies only the explicitly identified leaf text span, preserving other formula/charge/subscript spans and their styles. Never replace a complex label by flattening all scientific runs. Check the rendered scientific symbol after export.

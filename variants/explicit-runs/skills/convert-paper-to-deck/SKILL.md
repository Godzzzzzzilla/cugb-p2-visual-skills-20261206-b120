---
name: convert-paper-to-deck
description: Create or edit 论文转学术PPT with source-linked scientific content, editable native objects, and actual rendered previews.
---

# 论文转学术PPT

Read the full requested paper scope, captions and relevant supplementary material, not only its abstract. Identify the research question, central method, strongest evidence, limitations and contribution. Build a claim→paper page/section/figure mapping before authoring slides. Choose a narrative for the stated audience/time rather than copying the paper directory. One main claim per slide, supported by actual paper figure/table/crop with original figure number, units, conditions and citation. Do not present a conceptual illustration as a measured result or redraw a plot from imagined values. Use the provided actual template master/layouts, keep placeholders/themes/footer intact, and deliver editable PPTX. In speaker notes give explanation, transition, evidence location and caveat, not repeated bullets. Include source references on slides as well as a detailed ledger. Count cover/references/backup slides according to the case, assign plausible seconds per slide, keep the sum within the requested duration. Render the actual PPTX and inspect every slide before finalizing. A prose outline or slide screenshots alone do not complete conversion.

Read [runtime.md](references/runtime.md) before executing the case. The goal is an actual useful figure/deck with scientific fidelity, not a check report alone.

Scoped SVG edits now support a single styled nested tspan without flattening typography; complex mixed runs still require an explicit tspan edit. Re-render the actual edited source to check label fit. Preserve the scientific structure and unaffected content.

For mixed scientific SVG labels, scoped patch operations may specify tspan_updates:[{index,expected,text}]. This modifies only the explicitly identified leaf text span, preserving other formula/charge/subscript spans and their styles. Never replace a complex label by flattening all scientific runs. Check the rendered scientific symbol after export.

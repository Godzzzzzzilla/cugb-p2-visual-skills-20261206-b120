---
name: edit-research-presentations
description: Create or edit 学术PPT生成与编辑 with source-linked scientific content, editable native objects, and actual rendered previews.
---

# 学术PPT生成与编辑

First determine create vs edit. For edit read the supplied actual starting deck, its relationship tree, slide IDs, notes, media and theme. Copy it and apply scoped changes by stable slide/shape IDs; never rebuild all pages to change one title. Preserve unrelated content, image assets, media/chart relationships, template master and notes. Keep a before/after inventory and rollback copy. For content compression or audience/language change retain facts, numbers, hedges, symbols and figure citations. Use actual chart/figure materials, not placeholder plots. Where editable charts are required use native chart objects/workbook links; screenshots are not editable charts. Maintain image aspect ratio; crop only when it does not lose axes or legends. Preserve text as native text, group only semantically related objects, attach provenance and speaker notes. Review every affected slide and regression-check all untouched slides after export. Delivery includes actual edited PPTX, rendered PDF/PNGs, change log and source/figure mapping; don't claim a preview was generated unless it exists and opens.

Read [runtime.md](references/runtime.md) before executing the case. The goal is an actual useful figure/deck with scientific fidelity, not a check report alone.

Scoped SVG edits now support a single styled nested tspan without flattening typography; complex mixed runs still require an explicit tspan edit. Re-render the actual edited source to check label fit. Preserve the scientific structure and unaffected content.

For mixed scientific SVG labels, scoped patch operations may specify tspan_updates:[{index,expected,text}]. This modifies only the explicitly identified leaf text span, preserving other formula/charge/subscript spans and their styles. Never replace a complex label by flattening all scientific runs. Check the rendered scientific symbol after export.

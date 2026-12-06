---
name: plot-source-linked-data
description: Create or edit 科研数据图表生成与编辑 with source-linked scientific content, editable native objects, and actual rendered previews.
---

# 科研数据图表生成与编辑

Read the actual source table, headers, units, grouping, missing-value conventions and provided statistical summaries. Map every point/bar/error bar to file, sheet, row, column and transformation. Preserve row identity after sorting/filtering. Missing is not zero. Use the specified chart type, axes, bounds and legend. For edit requests retain original data series and edit the supplied plotting source; do not replace an existing chart with a different dataset. Distinguish SD, SE and CI from supplied evidence; never fabricate significance stars, error bars, sample sizes or independent replicates. Use a zero baseline for bar lengths unless a requested alternative is clearly annotated. Never log-transform nonpositive data silently. Keep tick scaling and scientific notation consistent with displayed units. Preserve scientific entity spelling and exact group/legend mapping. Export editable SVG with text retained, PDF and requested-resolution PNG plus plotting script/config and data mapping. Reopen SVG/PDF, check values, series order and labels; a pretty chart is not evidence of correct mapping. Use scripts/plot_data.py for simple numeric charts and adapt it for actual required layouts, complex headers or supplied chart projects rather than forcing the input into its simple CSV interface.

Read [runtime.md](references/runtime.md) before executing the case. The goal is an actual useful figure/deck with scientific fidelity, not a check report alone.

Use the working artifact-authoring support in runtime.md where appropriate; spend the majority of the run producing and refining the requested scientific artifact, not audit-only outputs.

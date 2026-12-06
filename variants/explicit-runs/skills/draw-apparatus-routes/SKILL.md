---
name: draw-apparatus-routes
description: Create or edit 实验装置与技术路线图 with source-linked scientific content, editable native objects, and actual rendered previews.
---

# 实验装置与技术路线图

Construct two explicit models as required: apparatus components/interfaces/connections, and ordered operations with inputs/outputs/branch/loop/termination conditions. Preserve identity of duplicate components such as pump-1 and pump-2. Trace flow from source through each port to sink; distinguish material, energy and control/information streams with separate arrow/line legend. Do not invent valves, supply lines, flowrates, time or operating conditions. A missing interface is a documented gap, not permission to complete a plausible circuit. For parallel operations show convergence requirements, for feedback show return path, and for decision nodes label every supported branch. Keep technical-route stages distinct from physical hardware and identify milestones rather than a row of equal generic boxes. Number operations consistently with the source. For an existing project edit native objects and preserve unaffected parts, then export the exact revised source. Verify connection direction, endpoint attachment, label clearance and branch consistency after layout, including at small print size.

Read [runtime.md](references/runtime.md) before executing the case. The goal is an actual useful figure/deck with scientific fidelity, not a check report alone.

Use the working artifact-authoring support in runtime.md where appropriate; spend the majority of the run producing and refining the requested scientific artifact, not audit-only outputs.

Scoped SVG edits now support a single styled nested tspan without flattening typography; complex mixed runs still require an explicit tspan edit. Re-render the actual edited source to check label fit. Preserve the scientific structure and unaffected content.

For mixed scientific SVG labels, scoped patch operations may specify tspan_updates:[{index,expected,text}]. This modifies only the explicitly identified leaf text span, preserving other formula/charge/subscript spans and their styles. Never replace a complex label by flattening all scientific runs. Check the rendered scientific symbol after export.

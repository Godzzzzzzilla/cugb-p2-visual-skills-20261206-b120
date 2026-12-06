---
name: draw-grounded-pathways
description: Create or edit 生物机制图与通路图 with source-linked scientific content, editable native objects, and actual rendered previews.
---

# 生物机制图与通路图 — evidence-led production

Treat the diagram as a biological mechanism, not a noun network. Start by distinguishing species/cell type, ligand/receptor, gene/protein/complex, catalytic modification, transport and compartment boundaries from the PRIMARY supplied biological sources. Draw the relevant biological setting: membrane boundary and receptor crossing it, cytosolic relay, nuclear translocation, complex assembly or molecular binding only if actually supported. Use circles/ellipses/complex boundaries, membrane/compartment outlines, labeled modification sites and explicit interaction semantics rather than identical boxes for every object. Gene and protein identities are not interchangeable. Preserve inhibitory polarity, direction, conditional effects, evidence strength and scale/cell context. A literature hypothesis is dashed with a defined legend; a missing interaction stays unknown. Trace the proposed mechanism against actual results AND controls, and visually distinguish established steps from tentative ones. Do not add familiar pathway members from memory. Generic auto-layout can be discarded whenever it distorts biology. For an existing figure, preserve its source structure and requested edit scope.

# Evidence-led scientific figure
Design the visual from the scientific message, not from the convenience of a generic node renderer. Before drawing, identify one claim, the scientific entities and relation types that support it, the source evidence, and the final-size reading order. Then create a figure that communicates that particular relationship. Use real geometry or biological/physical structure where needed; a row of rounded text boxes is not a universal representation.

Choose the composition: quantitative grid for comparable measurements; schematic plus a subordinate data panel for mechanism validation; image plate plus quantification for microscopy; or an asymmetric mixed figure for a central scientific argument. A hero panel gets the largest evidence area. Use direct labels and a shared legend where it reduces eye travel. One restrained palette, a few meaningful line types, strong typographic hierarchy and measured label padding. Use whitespace to separate scientific roles; decorative repeated cards are unnecessary. At final physical size, labels and uncertainty must remain legible. Do not replace canonical scientific capitalization with title case.

Preserve every scientific entity, direction, condition and quantitative channel. Containment must be visually different from interaction; correlation different from causation; measured finding different from proposed mechanism. Draw arrows and T-bars as visible native paths if the actual export renderer loses SVG markers. Avoid hiding arrowheads beneath filled target objects. Keep editable text and source-linked groups, not outlined or rasterized labels.

For an edit task: inspect original IDs/layers, patch the requested source objects and preserve all unaffected quantities/geometry. Export the same edited source rather than a second drawing. For a new task: use direct SVG paths/groups/text or the declared native tool and meaningful scientific primitives. Match the actual output format, panel count and export dimensions. Render at final size and inspect labels/flow/legend/units. Scientific semantics take priority over aesthetic symmetry.

Read [execution.md](references/execution.md) for platform contract, asset extraction, actual rendering and failure handling.

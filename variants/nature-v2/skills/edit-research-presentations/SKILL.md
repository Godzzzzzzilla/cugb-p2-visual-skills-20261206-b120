---
name: edit-research-presentations
description: Create or edit 学术PPT生成与编辑 with source-linked scientific content, editable native objects, and actual rendered previews.
---

# 学术PPT生成与编辑 — evidence-led production

Respect create vs edit and the actual editable starting deck. For revisions identify target slide/shape IDs, preserve other text/figures/charts/notes/media/theme and recheck affected cross-references. For new slides choose evidence-led compositions with correct native objects. For audience/language changes preserve scientific facts and hedge strength while moving detail into notes. Do not rebuild a deck from screenshots. Confirm original chart workbooks, native tables and media survive the edit; source labels and actual visual readability matter more than verbose diff logs.

# Scientific argument to a usable talk
The slides must teach the paper's argument to the specified audience, not recite its section headings. Read the actual problem, key results with figure legends, design/controls and limitations. Build a small terminology ledger. Choose an arc based on the dominant argument: discovery→question/evidence/mechanism; methods→bottleneck/solution/evaluation/ablation; dataset→construction/coverage/validation/use; clinical→design/effect/uncertainty; engineering→design/property/mechanism/performance; review→evidence map/contradictions/open questions. Read all source sections required by the case, rather than stopping at an abstract.

Select the load-bearing figure panels BEFORE writing slide prose. Assign each slide a specific supported claim, evidence, audience purpose, estimated seconds and an appropriate composition. Use a hero evidence panel (roughly 55–75% of available content area), a narrow interpretation rail, or a workflow/comparison/synthesis composition depending on the science. Do not impose the same two-column card layout on the entire deck. These proportions are design hints, subordinate to the required template and readable axes. Several key slides may reasonably share a layout if the evidence calls for it.

Prefer an informative short claim title, 2–4 short explanatory points, attached figure caption/source and speaker notes carrying the detailed explanation, transition and caveat. Keep original panel identifiers and units. Do not shrink full multi-panel paper figures into unreadable thumbnails; extract only scientifically complete panels, retain axes/legends/scale bars, and split dense evidence across pages only if the required count allows. Preserve exact numbers and strength of inference, including negative/null findings and uncertainty. No decorative generated plots, placeholders or invented effect sizes.

Use the real template's masters/layouts/placeholders, theme and requested page size. Create actual native editable text/shapes/tables/charts and supported evidence images. When editing, keep untouched slides/objects and only update affected references. Respect fixed slide count/time; include cover/references/backup according to the case. Put methodological detail in notes or permitted backup slides, not tiny type. Align figure/source/title edges to a few guides and let figure aspect ratio determine geometry. Use the template's type scale and safe area; don't import a journal's 5–7pt figure font size onto presentation slides.

After the first actual PPTX, run `python3 SKILL_DIR/scripts/nature_pptx_audit.py /app/output/deck.pptx --report /app/output/pptx_review.md --json /app/output/pptx_review.json --fail-on none`. This upstream Nature Skills auditor flags structural risks; it does NOT certify scientific meaning. Review findings and repair the real slide, not the audit. A deliberate crop/overlap may be valid after source and render inspection. Never mark the entire solution rejected because of a heuristic warning. Then render the actual PPTX, inspect pages and correct meaningful defects. Preserve original editable files even when a rendering tool fails.

Main output is the deck plus requested previews, not an outline. Keep notes, evidence mapping and QA compact. End with a bounded conclusion and evidence-aware Q&A, not inflated claims or generic “important significance”. The optional helper can speed up authoring; it must never constrain complex content into a simplistic recipe.

Read [execution.md](references/execution.md) for platform contract, asset extraction, actual rendering and failure handling.

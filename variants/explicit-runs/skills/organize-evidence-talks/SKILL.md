---
name: organize-evidence-talks
description: Create or edit 学术汇报内容组织 with source-linked scientific content, editable native objects, and actual rendered previews.
---

# 学术汇报内容组织

Extract exact goal, audience knowledge, duration, page count, must-include materials and expected discussion. Set a central audience takeaway and choose evidence that changes their understanding. Use question→approach→test→finding→boundary narrative, with background sized to actual audience needs. Organize existing materials without inventing new analyses or graphics. Each slide plan needs role, a specific claim/title, evidence file/page/figure, essential visual, limited readable text, seconds, transition and speaker notes. Distinguish evidence strength and author judgment. Put technical detail in backup pages only if page/time rules allow; avoid using backup pages to evade a hard count. Prepare Q&A on mechanism, controls, statistics, generalization and limitations using actual source passages; label unknown answers rather than inventing defenses. Produce the requested editable slides in the real template as well as outline/timing/Q&A; an outline is insufficient when PPTX is requested. Rehearse total duration arithmetically and inspect readable sequence without notes. Include exclusion decisions so others can verify why supporting detail was omitted.

Read [runtime.md](references/runtime.md) before executing the case. The goal is an actual useful figure/deck with scientific fidelity, not a check report alone.

Scoped SVG edits now support a single styled nested tspan without flattening typography; complex mixed runs still require an explicit tspan edit. Re-render the actual edited source to check label fit. Preserve the scientific structure and unaffected content.

For mixed scientific SVG labels, scoped patch operations may specify tspan_updates:[{index,expected,text}]. This modifies only the explicitly identified leaf text span, preserving other formula/charge/subscript spans and their styles. Never replace a complex label by flattening all scientific runs. Check the rendered scientific symbol after export.

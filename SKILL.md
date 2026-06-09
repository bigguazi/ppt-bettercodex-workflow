---
name: ppt-bettercodex-workflow
description: Design and produce Chinese business-report PowerPoint pages from source PPTX, rough content, or selected reference images. Use when Codex needs a repeatable PPT workflow for multi-style layout exploration, image2/imagegen reference schemes, selected-scheme editable rebuilds, asset-choice prompts, ppt-master-prioritized generation, stage asset cropping, and rendered QA against the chosen scheme.
---

# PPT BetterCodex Workflow

## Operating Rule

Use this skill as the default workflow for business PPT production tasks where the user asks for page design, layout options, scheme images, PPT rebuilding, editable decomposition, or consistency checks against a reference scheme.

Prefer the installed `ppt-master` skill when it is available and the user asks to generate or modify a PPT. If `ppt-master` is not installed, ask whether Codex should install/use `ppt-master`; if the user declines, continue with the default Presentations/artifact-tool workflow.

## Workflow Router

Classify the request first:

- `layout-exploration`: user needs 3-5 different PPT page layout schemes.
- `selected-scheme-build`: user selected a scheme and wants a PPT output.
- `editable-decomposition`: user wants a reference image split into editable PPT elements.
- `targeted-revision`: user wants local changes to an existing PPT.

Read `references/workflow.md` for the full production sequence whenever the task is more than a small targeted edit.

## Default Decisions

- If the user says “帮我设计” or gives a source PPT without selecting a scheme, generate 3-5 materially different reference schemes first.
- If the user says “我选方案 X”, default to `editable-decomposition`.
- If the user says “先试试几套”, default to `image-background-overlay`.
- If the user says “几乎像素级”, default to `image-background-overlay` and state the editability tradeoff.
- If the user says “后续要维护” or “完全可编辑”, default to `native-rebuild`.
- Do not treat AI-generated Chinese small text inside scheme images as final text. Rebuild final PPT text as editable text boxes.
- Do not default to cropping logos, system UI, or official-looking assets from the scheme/source image. Ask the user to choose between source-image cropping and providing official/user-approved assets. If the user chooses cropping, crop assets as separate images and label them as source-derived.
- Allow image2/imagegen for layout scheme exploration unless the user forbids it.
- Always render the PPT and compare it against the selected scheme before delivery.

Read `references/layout-modes.md` before choosing a final build mode.

## Required QA

Before delivery:

1. Render preview PNGs.
2. Create a contact sheet when multiple slides or schemes exist.
3. Inspect package: non-empty PPTX, expected slide count, media files present.
4. Compare rendered PPT against the chosen reference scheme for style consistency: layout, spacing, color, typography, timeline/connector geometry, icon rhythm, and visual density.
5. Iterate obvious mismatches before final delivery.

Read `references/qa-checklist.md` for the full checklist.

## Bundled Resources

- `references/workflow.md`: full end-to-end workflow.
- `references/layout-modes.md`: build-mode decision rules.
- `references/imagegen-prompts.md`: scheme-generation prompt templates.
- `references/qa-checklist.md`: final QA and style-consistency audit.
- `scripts/crop_stage_assets.py`: crop stage logo/example assets only after user chooses cropping.
- `scripts/inspect_pptx_package.py`: verify PPTX package slide/media counts.

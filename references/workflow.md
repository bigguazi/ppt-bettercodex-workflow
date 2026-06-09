# Workflow

## 1. Source Read

For each source PPTX or reference image:

1. Render the page or deck to PNG.
2. Extract text from PPTX XML when possible.
3. Identify the role of each input:
   - source content
   - visual reference
   - final editable target
4. Do not design only from the filename or user description if a source file is available.

## 2. Story And Missing Content

Build a short content spine before visual work:

- page title
- claim/subtitle
- repeated structure such as years, stages, dimensions, or capabilities
- required text and assumptions
- missing facts that need confirmation

Ask the user only when the missing input changes factual meaning, official positioning, asset rights, or the selected build path. For ordinary layout gaps, make a conservative assumption and label it.

## 3. Layout Exploration

When no scheme is selected:

1. Generate 3-5 materially different layouts.
2. Each layout must use a different information architecture, not only a different palette.
3. Write the exact image2/imagegen prompt for each scheme.
4. Generate scheme images.
5. Save scheme images and a contact sheet under the project `outputs/`.
6. Give a concise recommendation and ask the user to choose.

Good default scheme families:

- horizontal timeline
- S-curve maturity path
- swimlane capability matrix
- stepped roadmap
- layered maturity pyramid

## 4. Selected Scheme Build

After the user chooses a scheme:

1. Check whether `ppt-master` exists under the available skills. If it exists, use it first for PPT generation unless the user explicitly asks for a lower-level implementation.
2. If `ppt-master` is unavailable, ask whether Codex should install/use `ppt-master`.
3. If the user declines or installation is unavailable, use the Presentations/artifact-tool workflow.
4. Choose a build mode from `layout-modes.md`.
5. Rebuild critical text as editable PPT text.
6. Use editable shapes for timelines, arrows, dividers, cards, nodes, labels, and simple diagrams.
7. Use image assets only for screenshots, complex UI examples, non-editable brand marks, or image2-generated icons after confirmation.

## 5. Asset Choice Prompt

When logos, product UI, system screenshots, or official-looking interface examples are needed, do not silently crop from the source/reference image.

Ask a concise question:

```text
这里涉及 logo/系统界面素材。你希望我使用原图裁剪作为占位，还是由你提供正式素材？如果先赶版，我可以裁剪并标记为源图占位；如果用于正式汇报，建议提供正式素材。
```

Proceed based on the answer:

- `source-crop`: crop high-resolution source-derived assets and embed them as independent images.
- `provided-assets`: wait for the user files, then use them.
- `neutral-placeholder`: create generic UI placeholders without official marks.

## 6. Editable Decomposition

For `editable-decomposition`:

1. Do not use the full reference image as a slide background.
2. Recreate layout with PPT text, shapes, lines, nodes, and image placeholders.
3. Crop or use provided assets for complex UI examples only after user chooses the asset path.
4. Name stage assets predictably, for example:
   - `stage-2024-logo.png`
   - `stage-2024-example.png`
5. Generate an asset contact sheet for crop QA.

## 7. Render And Compare

Always render the final PPT to PNG before delivery. Compare the render against the chosen scheme image:

- page structure
- title and problem bar placement
- stage alignment
- timeline or connector geometry
- typography weight and scale
- color palette
- visual density
- image asset placement
- text legibility

If the rendered PPT visibly diverges from the chosen scheme, iterate before delivery or clearly state the accepted tradeoff.

## 8. Delivery

Final response must include:

- PPTX path
- preview/contact sheet path
- asset directory path when images were created
- what is editable and what remains image-based
- unresolved assumptions or asset placeholders

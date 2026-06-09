# Layout Modes

## Mode Selection

Use the user's wording and expected maintenance burden to choose the build path.

| User intent | Default mode | Rationale |
|---|---|---|
| 快速试试几套 | `image-background-overlay` | fastest, good visual fidelity |
| 几乎像素级 | `image-background-overlay` | highest visual match, limited editing |
| 我选方案 X | `editable-decomposition` | balanced fidelity and editability |
| 拆成可编辑 PPT | `editable-decomposition` | no full-page background |
| 后续要维护 / 完全可编辑 | `native-rebuild` | best long-term editability |

## image-background-overlay

Use when speed or near-pixel visual fidelity matters more than full editability.

Rules:

- Place the full reference scheme as the background image.
- Overlay editable text for title, problem bar, stage labels, and core bullets.
- Mask inaccurate AI text when necessary.
- State that detailed UI and decorative elements are image-based.

## editable-decomposition

Use as the default after the user chooses a scheme.

Rules:

- Do not use a full-slide raster background.
- Rebuild layout using editable PPT shapes and text.
- Use separate image assets for complex screenshots, logos, UI examples, or image2 icons only after user confirmation.
- Rebuild timeline/connector geometry as editable line/shape systems whenever practical.
- Keep AI-generated microtext out of final content.

This mode is usually the best balance for Chinese business-report pages.

## native-rebuild

Use when the deck must be maintained, extended, or reused.

Rules:

- Recreate as much as possible using native text, shapes, tables, charts, and connectors.
- Use images only where a screenshot, official asset, or product mockup is genuinely needed.
- Accept that exact pixel matching will be lower than overlay mode.
- Favor legibility and structure over decorative matching.

## Asset Handling

Never silently fabricate official logos, system UI, partner marks, app icons, or brand-like assets.

When assets are needed, ask the asset-choice prompt from `workflow.md`. Use these labels in notes and final responses:

- `source-derived crop`
- `user-provided asset`
- `neutral placeholder`
- `image2-generated icon`

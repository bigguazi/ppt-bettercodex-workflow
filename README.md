# PPT BetterCodex Workflow

A Codex skill for producing polished Chinese business PowerPoint pages with a repeatable, reviewable workflow.

It turns rough PPT content, source slides, or selected visual references into structured layout options, image-based design schemes, and editable PowerPoint outputs with render-based QA.

## What It Does

- Reads source PPTX pages or reference images before designing.
- Generates 3-5 distinct layout schemes with image2/imagegen prompts.
- Converts a selected scheme into an editable PPT workflow.
- Prioritizes `ppt-master` when available.
- Handles logos and system UI safely by asking whether to use source crops, user-provided assets, or neutral placeholders.
- Renders the final PPT and checks style consistency against the selected scheme.

## Workflow

```text
Source PPT / text / reference image
        |
        v
Content extraction and missing-info assumptions
        |
        v
3-5 layout scheme images + prompts
        |
        v
User selects a scheme
        |
        v
Editable PPT rebuild or near-pixel overlay mode
        |
        v
Rendered preview and consistency QA
        |
        v
Final PPTX + asset notes
```

## Build Modes

| Mode | Use When | Tradeoff |
|---|---|---|
| `image-background-overlay` | Near-pixel fidelity or quick trials | High visual match, limited editability |
| `editable-decomposition` | A selected scheme should become a usable PPT | Balanced fidelity and editability |
| `native-rebuild` | Long-term maintenance matters | Best editability, lower pixel-level match |

## Example Requests

### Generate Layout Options

```text
Use $ppt-bettercodex-workflow to create 3-5 layout schemes for this function scenario PPT page.
The slide should show a five-stage capability evolution from a checking tool to a governance platform.
```

### Rebuild A Selected Scheme

```text
Use $ppt-bettercodex-workflow to rebuild scheme 2 as an editable PowerPoint page.
Keep the timeline, stage rhythm, blue visual style, and management-report tone.
```

### Decompose A Reference Image

```text
Use $ppt-bettercodex-workflow to split this reference image into an editable PPT.
Rebuild text, timeline, nodes, and dividers as PPT elements.
Ask me before using cropped logo or system UI assets.
```

### Pixel-Fidelity Trial

```text
Use $ppt-bettercodex-workflow to make a quick near-pixel version of these three schemes.
Use background images plus editable title, stage labels, and core text.
```

## Asset Policy

The skill does not silently fabricate or crop official-looking assets.

When logos, system UI, screenshots, or brand marks are needed, Codex should ask whether to:

- use source-image crops as placeholders,
- wait for user-provided official assets,
- or create neutral placeholders.

## Repository Structure

```text
SKILL.md
agents/openai.yaml
references/workflow.md
references/layout-modes.md
references/imagegen-prompts.md
references/qa-checklist.md
scripts/crop_stage_assets.py
scripts/inspect_pptx_package.py
```

## Validation

The skill includes two helper scripts:

```powershell
python scripts/inspect_pptx_package.py path\to\deck.pptx --expect-slides 1
```

```powershell
python scripts/crop_stage_assets.py --source scheme.png --spec crops.json --out-dir assets --scale 3 --contact-sheet assets\contact-sheet.png
```

## Recommended Use

Use this skill for PPT pages where visual quality, editability, and consistency matter more than simply producing a file. It is especially useful for roadmap pages, capability evolution pages, governance matrices, and executive report slides.

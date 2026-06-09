# Image2/Imagegen Prompt Templates

Use these templates for scheme exploration. The generated image is a layout reference, not the final PPT.

## Base Prompt Skeleton

```text
Use case: productivity-visual
Asset type: 16:9 Chinese business PowerPoint slide layout concept
Primary request: Create a polished presentation page mockup for <topic>. The slide must explain <story / progression / comparison>.

Required text:
Title: "<title>"
Problem/context bar: "<context text>"
Subtitle/claim: "<claim>"
Stage labels: "<labels>"
Core content: "<bullets or matrix content>"

Layout style: <scheme family>
Visual system: white or very light background, deep navy headline, restrained blue accent, red only for risk/problem count, clear grid, executive reporting tone.
Constraints: large Chinese labels must be readable; body text can be summarized but must look organized; avoid fake official logos, decorative blobs, dark gradients, watermarks, text overlap, and unreadable tiny text.
```

## Scheme Families

### Horizontal Timeline

Use when the page needs the clearest management-read path.

```text
Layout style: Executive horizontal timeline. Use a strong left-to-right timeline across the middle with five milestone nodes. Put product/screenshot placeholders above the line and compact aligned capability summaries below. Use subtle dividers and a slightly stronger final-stage panel.
```

### S-Curve

Use when the page needs to show capability maturity and acceleration.

```text
Layout style: Capability maturity S-curve. Use a rising curve from lower-left to upper-right with milestone nodes placed on the curve. Add compact annotation cards around each node. Optional axis labels can show capability maturity, parsing ability, and governance loop.
```

### Swimlane Matrix

Use when the audience needs to compare capability dimensions.

```text
Layout style: Swimlane capability matrix. Columns are stages/years; rows are capability dimensions. Use checkmarks and concise text to show maturity increasing left to right. Include a final outcome badge on the right.
```

### Stepped Roadmap

Use when the user wants to preserve a staged progress metaphor.

```text
Layout style: Five-level stepped roadmap. Build a staircase rising from lower-left to upper-right. Each platform has a stage label, small visual placeholder, and concise capability block.
```

### Maturity Pyramid

Use when the slide should emphasize layered maturity.

```text
Layout style: Five-level maturity pyramid or tower. Base is the earliest stage, top is the future state. Add a left rail naming the transformation sequence.
```

## Prompt Notes

- Ask image2/imagegen for layout reference quality, not final editable content.
- Repeat exact title and stage labels when they must be legible.
- Do not rely on generated microcopy for final PPT text.
- Save the prompt beside the generated scheme image when possible.

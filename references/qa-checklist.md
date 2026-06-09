# QA Checklist

## Package Checks

Run before delivery:

- PPTX exists and is non-empty.
- Slide count matches the requested output.
- Media files exist and have non-zero size.
- Preview PNGs are rendered.
- Contact sheet exists when multiple schemes/slides are involved.

Use `scripts/inspect_pptx_package.py` for basic package checks.

## Visual Checks

Inspect rendered PNGs at full size:

- Title, context bar, and subtitle align with the reference scheme.
- No Chinese text overlaps, clips, or wraps awkwardly.
- Timeline, nodes, arrows, dividers, cards, and matrices align cleanly.
- Repeated elements share consistent spacing, size, and color.
- Body text remains readable at presentation size.
- The final state or key conclusion has the intended emphasis.
- No AI-generated garbled text remains in final editable content.

## Style Consistency Against Scheme

Compare the final PPT render with the chosen scheme image:

- `structure`: same macro layout and reading order.
- `spacing`: stage blocks and panels occupy comparable positions.
- `color`: palette and emphasis match closely.
- `typography`: title/body scale and weight feel consistent.
- `asset rhythm`: screenshots/logos/icons have similar size and spacing.
- `geometry`: timeline/curve/matrix/grid is coherent and close to the scheme.
- `density`: page is not materially more crowded or empty than the scheme.

If a difference is intentional, document it briefly. If it is accidental, fix it before delivery.

## Asset QA

For cropped or provided assets:

- Check crops are not cut off.
- Generate an asset contact sheet for multiple stage assets.
- Label source-derived crops as placeholders if not official.
- Do not use unverified official-looking marks as final brand assets without user confirmation.

## Delivery Notes

In the final response, state:

- what is editable
- what is image-based
- what assets are source-derived or user-provided
- any remaining mismatch from the reference scheme

#!/usr/bin/env python
"""Crop named stage assets from a reference image.

Spec JSON format:
{
  "crops": [
    {"name": "stage-2024-logo.png", "box": [92, 205, 285, 268]},
    {"name": "stage-2024-example.png", "box": [42, 280, 334, 481]}
  ]
}
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Crop named assets from a reference image.")
    parser.add_argument("--source", required=True, help="Source image path.")
    parser.add_argument("--spec", required=True, help="JSON crop spec path.")
    parser.add_argument("--out-dir", required=True, help="Output directory.")
    parser.add_argument("--scale", type=int, default=3, help="Integer upscale factor. Default: 3.")
    parser.add_argument("--contact-sheet", default="", help="Optional output contact sheet PNG path.")
    return parser.parse_args()


def crop_assets(source: Path, spec_path: Path, out_dir: Path, scale: int) -> list[Path]:
    if scale < 1:
        raise ValueError("--scale must be >= 1")
    image = Image.open(source).convert("RGB")
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    crops = spec.get("crops")
    if not isinstance(crops, list) or not crops:
        raise ValueError("Spec must contain a non-empty 'crops' list.")

    out_dir.mkdir(parents=True, exist_ok=True)
    outputs: list[Path] = []
    for item in crops:
        name = item.get("name")
        box = item.get("box")
        if not isinstance(name, str) or not name:
            raise ValueError(f"Invalid crop name: {item!r}")
        if not (isinstance(box, list) and len(box) == 4 and all(isinstance(v, (int, float)) for v in box)):
            raise ValueError(f"Invalid crop box for {name}: {box!r}")
        crop = image.crop(tuple(int(v) for v in box))
        if scale > 1:
            crop = crop.resize((crop.width * scale, crop.height * scale), Image.Resampling.LANCZOS)
        out_path = out_dir / name
        crop.save(out_path)
        outputs.append(out_path)
    return outputs


def make_contact_sheet(paths: list[Path], out_path: Path) -> None:
    thumbs: list[tuple[str, Image.Image]] = []
    for path in paths:
        img = Image.open(path).convert("RGB")
        img.thumbnail((360, 180), Image.Resampling.LANCZOS)
        thumbs.append((path.name, img.copy()))

    cols = 2
    rows = (len(thumbs) + cols - 1) // cols
    tile_w, tile_h = 380, 230
    sheet = Image.new("RGB", (cols * tile_w, rows * tile_h), "white")
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("arial.ttf", 18)
    except OSError:
        font = ImageFont.load_default()

    for idx, (name, img) in enumerate(thumbs):
        x = (idx % cols) * tile_w + 20
        y = (idx // cols) * tile_h + 10
        draw.text((x, y), name, fill=(0, 0, 0), font=font)
        sheet.paste(img, (x, y + 30))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path)


def main() -> None:
    args = parse_args()
    outputs = crop_assets(Path(args.source), Path(args.spec), Path(args.out_dir), args.scale)
    if args.contact_sheet:
        make_contact_sheet(outputs, Path(args.contact_sheet))
    print(json.dumps({"count": len(outputs), "outputs": [str(p) for p in outputs]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

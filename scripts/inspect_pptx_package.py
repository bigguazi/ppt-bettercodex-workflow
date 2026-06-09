#!/usr/bin/env python
"""Inspect basic PPTX package health."""

from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Inspect PPTX slide and media counts.")
    parser.add_argument("pptx", help="PPTX path.")
    parser.add_argument("--expect-slides", type=int, default=0, help="Expected slide count.")
    return parser.parse_args()


def inspect(path: Path) -> dict:
    if not path.exists():
        raise FileNotFoundError(path)
    if path.stat().st_size <= 0:
        raise ValueError(f"PPTX is empty: {path}")

    with zipfile.ZipFile(path) as zf:
        entries = zf.infolist()
        slides = [e for e in entries if e.filename.startswith("ppt/slides/slide") and e.filename.endswith(".xml")]
        media = [e for e in entries if e.filename.startswith("ppt/media/") and e.file_size > 0]
        empty_media = [e.filename for e in entries if e.filename.startswith("ppt/media/") and e.file_size == 0]

    return {
        "path": str(path),
        "bytes": path.stat().st_size,
        "slide_count": len(slides),
        "media_count": len(media),
        "media_bytes": sum(e.file_size for e in media),
        "empty_media": empty_media,
    }


def main() -> None:
    args = parse_args()
    report = inspect(Path(args.pptx))
    if args.expect_slides and report["slide_count"] != args.expect_slides:
        raise SystemExit(f"Expected {args.expect_slides} slides, found {report['slide_count']}")
    if report["empty_media"]:
        raise SystemExit(f"Empty media files found: {report['empty_media']}")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

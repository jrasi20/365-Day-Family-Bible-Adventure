"""Place finished AI raster artwork inside a true US Letter print-safe canvas.

This script does not draw or lay out product content. It performs only the
mechanical prepress normalization required to keep the complete AI-generated
page inside a 0.40-inch safe area at 300 DPI.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image


CANVAS = (2550, 3300)
SAFE_MARGIN = 120  # 0.40 inch at 300 DPI
BACKGROUND = (248, 243, 226)


def normalize(source: Path, destination: Path) -> None:
    with Image.open(source) as image:
        artwork = image.convert("RGB")
        max_width = CANVAS[0] - 2 * SAFE_MARGIN
        max_height = CANVAS[1] - 2 * SAFE_MARGIN
        scale = min(max_width / artwork.width, max_height / artwork.height)
        artwork = artwork.resize(
            (round(artwork.width * scale), round(artwork.height * scale)),
            Image.Resampling.LANCZOS,
        )

        canvas = Image.new("RGB", CANVAS, BACKGROUND)
        x = (CANVAS[0] - artwork.width) // 2
        y = (CANVAS[1] - artwork.height) // 2
        canvas.paste(artwork, (x, y))

    destination.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(destination, format="PNG", optimize=True, dpi=(300, 300))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    normalize(args.source, args.destination)


if __name__ == "__main__":
    main()


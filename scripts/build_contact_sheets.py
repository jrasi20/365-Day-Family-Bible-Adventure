"""Build labeled QA contact sheets from rendered PDF page images."""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def build(source_dir: Path, destination_dir: Path, columns: int = 5, rows: int = 8) -> None:
    pages = sorted(source_dir.glob("page-*.jpg"))
    if not pages:
        raise FileNotFoundError(f"No page renders in {source_dir}")

    destination_dir.mkdir(parents=True, exist_ok=True)
    font = ImageFont.load_default(size=18)
    cell_width, cell_height = 350, 480
    label_height = 28
    per_sheet = columns * rows

    for sheet_index, start in enumerate(range(0, len(pages), per_sheet), start=1):
        chunk = pages[start : start + per_sheet]
        canvas = Image.new("RGB", (columns * cell_width, rows * cell_height), "#20242b")
        draw = ImageDraw.Draw(canvas)
        for offset, path in enumerate(chunk):
            page_number = start + offset + 1
            row, column = divmod(offset, columns)
            x, y = column * cell_width, row * cell_height
            with Image.open(path) as page:
                artwork = page.convert("RGB")
                artwork.thumbnail((cell_width - 16, cell_height - label_height - 16), Image.Resampling.LANCZOS)
                art_x = x + (cell_width - artwork.width) // 2
                art_y = y + label_height + (cell_height - label_height - artwork.height) // 2
                canvas.paste(artwork, (art_x, art_y))
            draw.text((x + 8, y + 5), f"PAGE {page_number:03d}", fill="white", font=font)

        destination = destination_dir / f"master-contact-sheet-{sheet_index:02d}.jpg"
        canvas.save(destination, format="JPEG", quality=90, optimize=True)
        print(destination)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source_dir", type=Path)
    parser.add_argument("destination_dir", type=Path)
    args = parser.parse_args()
    build(args.source_dir, args.destination_dir)


if __name__ == "__main__":
    main()

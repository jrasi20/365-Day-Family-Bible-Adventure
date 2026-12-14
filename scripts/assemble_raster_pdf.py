"""Package approved raster pages into a PDF without redrawing page content."""

from __future__ import annotations

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def assemble(
    destination: Path,
    sources: list[Path],
    *,
    quality: int = 94,
    subsampling: int = 0,
) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="bible-adventure-pdf-") as temp_dir:
        temp_root = Path(temp_dir)
        pdf = canvas.Canvas(str(destination), pagesize=letter, pageCompression=1)
        width, height = letter

        for index, source in enumerate(sources, start=1):
            if not source.is_file():
                raise FileNotFoundError(source)

            jpeg = temp_root / f"page-{index:03d}.jpg"
            with Image.open(source) as image:
                image.convert("RGB").save(
                    jpeg,
                    format="JPEG",
                    quality=quality,
                    subsampling=subsampling,
                    optimize=True,
                    dpi=(300, 300),
                )

            pdf.drawImage(
                str(jpeg),
                0,
                0,
                width=width,
                height=height,
                preserveAspectRatio=False,
            )
            pdf.showPage()

        pdf.save()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("destination", type=Path)
    parser.add_argument("sources", type=Path, nargs="+")
    parser.add_argument("--quality", type=int, default=94)
    parser.add_argument("--subsampling", type=int, default=0)
    args = parser.parse_args()
    assemble(
        args.destination,
        args.sources,
        quality=args.quality,
        subsampling=args.subsampling,
    )


if __name__ == "__main__":
    main()

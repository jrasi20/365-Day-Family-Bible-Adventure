"""Build five 300-DPI Etsy upload PDFs below 20 MB each.

The archival PNGs and maximum-quality PDFs are never modified. The unusually
low JPEG quality is applied only to these upload copies, and each result must
pass the size, page-count, pixel-dimension and rendered-page QA gates.
"""

from __future__ import annotations

from pathlib import Path

from assemble_raster_pdf import assemble
from build_final_print_edition import ROOT, build_manifest, validate


OUTPUT_DIR = ROOT / "output" / "pdf" / "etsy-300dpi"
MAX_BYTES = 20_000_000  # Etsy states 20 MB, so use decimal MB rather than MiB.
TARGET_DPI = 300
JPEG_QUALITY = 10
PARTS = [
    (1, 42),
    (43, 78),
    (79, 111),
    (112, 150),
    (151, 190),
]


def main() -> None:
    sources = build_manifest()
    validate(sources)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for number, (first, last) in enumerate(PARTS, start=1):
        destination = OUTPUT_DIR / f"365-Day-Family-Bible-Adventure-Etsy-Part-{number}.pdf"
        assemble(
            destination,
            sources[first - 1 : last],
            quality=JPEG_QUALITY,
            subsampling=2,
            target_dpi=TARGET_DPI,
        )
        size = destination.stat().st_size
        if size >= MAX_BYTES:
            raise ValueError(
                f"{destination.name} is {size / 1_000_000:.2f} MB; "
                "it exceeds Etsy's 20 MB upload ceiling"
            )
        print(
            f"Part {number}: global pages {first}-{last}; "
            f"{last - first + 1} pages; {size / 1_000_000:.2f} MB; {TARGET_DPI} DPI"
        )


if __name__ == "__main__":
    main()

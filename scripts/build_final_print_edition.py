"""Build and validate the exact 190-page print-edition manifest.

The finished artwork remains fully AI-generated raster art. This script only
selects the approved files, verifies their order and dimensions, writes the
manifest, and packages the pages into a PDF.
"""

from __future__ import annotations

import re
from pathlib import Path

from PIL import Image

from assemble_raster_pdf import assemble


ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / "production" / "pages"
MANIFEST = ROOT / "production" / "final-page-manifest.txt"
OUTPUT = ROOT / "output" / "pdf" / "365-Day-Family-Bible-Adventure-190-Page-Print-Edition.pdf"
EXPECTED_SIZE = (2550, 3300)


def page(name: str) -> Path:
    return PAGES / name


def week_pages(week: int) -> list[Path]:
    prefix = f"week-{week:02d}"
    devotional = page(f"{prefix}-family-devotional-combined.png")
    readings = list(PAGES.glob(f"{prefix}-days-*.png"))
    readings.sort(key=lambda path: int(re.search(r"days-(\d+)-", path.name).group(1)))
    if len(readings) != 2:
        raise ValueError(f"{prefix}: expected two reading pages, found {len(readings)}")
    return [devotional, *readings]


def build_manifest() -> list[Path]:
    sources: list[Path] = [
        page("opening-01-thank-you-cover.png"),
        page("opening-02-how-it-works.png"),
        page("opening-03-family-covenant.png"),
        page("opening-04-family-goals.png"),
        page("opening-05-year-map-directory.png"),
        page("opening-06-printing-guide.png"),
    ]
    for week in range(1, 53):
        sources.extend(week_pages(week))
    sources.append(page("day-365-year-end-celebration.png"))
    sources.extend(sorted(PAGES.glob("monthly-*.png")))
    sources.extend(sorted(PAGES.glob("reusable-*.png")))
    sources.extend(sorted(PAGES.glob("bonus-*.png")))
    sources.append(page("190-final-certificate.png"))
    return sources


def validate(sources: list[Path]) -> None:
    if len(sources) != 190:
        raise ValueError(f"Expected 190 pages, found {len(sources)}")
    if len(set(sources)) != 190:
        raise ValueError("Manifest contains duplicate files")

    missing = [path for path in sources if not path.is_file()]
    if missing:
        raise FileNotFoundError("Missing pages:\n" + "\n".join(map(str, missing)))

    wrong_size: list[str] = []
    for index, source in enumerate(sources, start=1):
        with Image.open(source) as image:
            if image.size != EXPECTED_SIZE:
                wrong_size.append(f"{index}: {source.name} is {image.size}")
    if wrong_size:
        raise ValueError("Pages with unexpected dimensions:\n" + "\n".join(wrong_size))


def main() -> None:
    sources = build_manifest()
    validate(sources)
    MANIFEST.write_text(
        "\n".join(f"{index:03d}\t{source.relative_to(ROOT).as_posix()}" for index, source in enumerate(sources, 1))
        + "\n",
        encoding="utf-8",
    )
    assemble(OUTPUT, sources)
    print(f"Built {OUTPUT}")
    print(f"Pages: {len(sources)}")


if __name__ == "__main__":
    main()

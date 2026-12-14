"""Package the validated 190-page edition into GitHub-friendly PDF parts."""

from __future__ import annotations

from pathlib import Path

from assemble_raster_pdf import assemble
from build_final_print_edition import ROOT, build_manifest, validate


OUTPUT_DIR = ROOT / "output" / "pdf"
PARTS = [
    (1, 39, "Part-1-Start-Here-and-Weeks-01-11.pdf"),
    (40, 78, "Part-2-Weeks-12-24.pdf"),
    (79, 117, "Part-3-Weeks-25-37.pdf"),
    (118, 156, "Part-4-Weeks-38-50.pdf"),
    (157, 190, "Part-5-Weeks-51-52-Day-365-and-Resources.pdf"),
]


def main() -> None:
    sources = build_manifest()
    validate(sources)
    for first, last, filename in PARTS:
        destination = OUTPUT_DIR / f"365-Day-Family-Bible-Adventure-{filename}"
        assemble(destination, sources[first - 1 : last], quality=84, subsampling=2)
        print(f"Built {destination.name}: pages {first}-{last}")


if __name__ == "__main__":
    main()

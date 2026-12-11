"""Bump the app's cache-busting version everywhere at once (index.html, every JS import, sw.js).

    py scripts/bump_version.py        # v1 -> v2
Run it before every deploy so returning families get the new code and art instead of a cached copy.
"""
import re
from pathlib import Path

APP = Path(__file__).resolve().parents[1] / "app"


def main():
    sw = (APP / "sw.js").read_text(encoding="utf-8")
    current = int(re.search(r'const V = "\?v=(\d+)"', sw).group(1))
    new = current + 1
    files = [APP / "index.html", APP / "sw.js", *sorted((APP / "js").glob("*.js")), APP.parent / "tests" / "unit.html"]
    for f in files:
        s = f.read_text(encoding="utf-8")
        s2 = re.sub(r"\?v=\d+", f"?v={new}", s)
        s2 = re.sub(r'const CACHE = "fba365-v\d+"', f'const CACHE = "fba365-v{new}"', s2)
        if s2 != s:
            f.write_text(s2, encoding="utf-8")
    print(f"App version {current} -> {new}")


if __name__ == "__main__":
    main()

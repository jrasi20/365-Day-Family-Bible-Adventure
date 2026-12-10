"""Write data/weeks.json (week number, theme, weekly truth) from the same WEEKS table
that generated data/year-plan.json, so huddles never retype week ranges or truths.

Usage: py scripts/export_weeks.py
The daily records are not touched.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from generate_year_plan import WEEKS  # noqa: E402

OUTPUT = ROOT / "data" / "weeks.json"


def main():
    weeks = [
        {"week": n, "theme": theme, "truth": truth[0].upper() + truth[1:] + "."}
        for n, (theme, truth, _readings) in enumerate(WEEKS, 1)
    ]
    weeks.append({"week": 53, "theme": "Year-End Celebration",
                  "truth": "God has been faithful through every page of His story and every day of our year."})
    OUTPUT.write_text(json.dumps(weeks, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT} with {len(weeks)} weeks")


if __name__ == "__main__":
    main()

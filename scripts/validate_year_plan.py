"""Validate the canonical 365-day content source.

Usage:
    py scripts/validate_year_plan.py            # validates data/year-plan.json (+ data/weeks.json)
    py scripts/validate_year_plan.py PATH.json  # validates another copy

Exits 1 and prints every problem when the plan breaks the content contract in
docs/CONTENT_ARCHITECTURE.md. It never rewrites the content.
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PLAN = ROOT / "data" / "year-plan.json"
DEFAULT_WEEKS = ROOT / "data" / "weeks.json"

REQUIRED = ("day", "week", "title", "scripture", "theme", "discover", "do", "pray", "familyPrompt")
TEXT_FIELDS = ("title", "scripture", "theme", "discover", "do", "pray", "familyPrompt")
PROMPT_FIELDS = ("discover", "do", "pray", "familyPrompt")
PLACEHOLDER = re.compile(r"\b(TODO|TBD|FIXME|XXX|lorem|ipsum|placeholder)\b|\[[^\]]*\]|\{\{|\}\}", re.I)
# "Book 1:2-3", "Book 1", "1 Samuel 3:1-10", "Genesis 8:15-9:17", "Psalm 23; John 10:1-11"
_VERSES = r"\d+(?:-\d+(?::\d+)?)?"
REFERENCE = re.compile(r"^(?:[1-3] )?[A-Z][A-Za-z]+(?: (?:of )?[A-Z][A-Za-z]+)* \d+"
                       r"(?::" + _VERSES + r"(?:," + _VERSES + r")*)?(?:-\d+(?::\d+)?)?$")
STEM_LIMIT = 28


def validate(plan, weeks=None):
    """Return a list of human-readable problems (empty when the plan is valid)."""
    problems = []
    if not isinstance(plan, list):
        return ["The plan must be a JSON array of day records."]
    if len(plan) != 365:
        problems.append(f"Expected exactly 365 records, found {len(plan)}.")

    seen_days = Counter()
    for index, record in enumerate(plan):
        where = f"record #{index + 1}"
        if not isinstance(record, dict):
            problems.append(f"{where} is not an object.")
            continue
        day = record.get("day")
        if isinstance(day, int):
            where = f"Day {day}"
            seen_days[day] += 1
            if day != index + 1:
                problems.append(f"{where} is out of sequence (position {index + 1}).")
        else:
            problems.append(f"{where} has a missing or non-integer day.")
        for field in REQUIRED:
            if field not in record:
                problems.append(f"{where} is missing '{field}'.")
        for field in TEXT_FIELDS:
            value = record.get(field)
            if field in record and (not isinstance(value, str) or not value.strip()):
                problems.append(f"{where} has a blank '{field}'.")
            elif isinstance(value, str) and PLACEHOLDER.search(value):
                problems.append(f"{where} '{field}' looks like placeholder text: {value!r}")
        week = record.get("week")
        if not isinstance(week, int) or not 1 <= week <= 53:
            problems.append(f"{where} has an invalid week {week!r}.")
        elif isinstance(day, int) and 1 <= day <= 364 and week != (day - 1) // 7 + 1:
            problems.append(f"{where} should be in week {(day - 1) // 7 + 1}, not {week}.")
        ref = record.get("scripture")
        if isinstance(ref, str) and ref.strip():
            for part in ref.split(";"):
                if not REFERENCE.match(part.strip()):
                    problems.append(f"{where} has an unusual Scripture reference format: {ref!r}")
                    break

    for day, count in seen_days.items():
        if count > 1:
            problems.append(f"Day {day} appears {count} times.")
    missing = sorted(set(range(1, 366)) - set(seen_days))
    if missing:
        problems.append(f"Missing day numbers: {missing[:20]}{'…' if len(missing) > 20 else ''}")

    records = [r for r in plan if isinstance(r, dict)]
    by_week = defaultdict(list)
    for r in records:
        if isinstance(r.get("week"), int):
            by_week[r["week"]].append(r)
    for week in range(1, 53):
        if len(by_week.get(week, [])) != 7:
            problems.append(f"Week {week} has {len(by_week.get(week, []))} days; every standard week needs 7.")
        themes = {r.get("theme") for r in by_week.get(week, [])}
        if len(themes) > 1:
            problems.append(f"Week {week} mixes themes: {sorted(map(str, themes))}")
    finale = [r for r in records if r.get("day") == 365]
    if finale and finale[0].get("week") != 53:
        problems.append("Day 365 must be stored as week 53 (the year-end celebration).")
    if len(by_week.get(53, [])) > 1:
        problems.append("Only Day 365 may use week 53.")

    titles = Counter(r.get("title") for r in records)
    for title, count in titles.items():
        if title and count > 1:
            problems.append(f"Duplicate daily title used {count} times: {title!r}")

    for field in PROMPT_FIELDS:
        values = Counter(r.get(field) for r in records if isinstance(r.get(field), str))
        for value, count in values.items():
            if count > 1:
                problems.append(f"Duplicate '{field}' prompt used {count} times: {value!r}")
        stems = Counter(" ".join(re.findall(r"[a-z']+", v.lower())[:6]) for v in values.elements())
        for stem, count in stems.items():
            if count > STEM_LIMIT:
                problems.append(f"'{field}' opening stem {stem!r} is used {count} times (limit {STEM_LIMIT}).")

    if weeks is not None:
        problems.extend(validate_weeks(weeks, by_week))
    return problems


def validate_weeks(weeks, by_week):
    problems = []
    if not isinstance(weeks, list) or len(weeks) != 53:
        return ["data/weeks.json must list 53 weeks (52 + the Day 365 celebration)."]
    for index, w in enumerate(weeks, 1):
        if not isinstance(w, dict) or w.get("week") != index:
            problems.append(f"weeks.json entry {index} has the wrong week number.")
            continue
        for field in ("theme", "truth"):
            if not isinstance(w.get(field), str) or not w[field].strip():
                problems.append(f"weeks.json week {index} has a blank '{field}'.")
        days = by_week.get(index, [])
        if days and w.get("theme") != days[0].get("theme"):
            problems.append(f"weeks.json week {index} theme {w.get('theme')!r} differs from the daily records {days[0].get('theme')!r}.")
    return problems


def main(argv):
    plan_path = Path(argv[1]) if len(argv) > 1 else DEFAULT_PLAN
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    weeks = None
    if len(argv) <= 1 and DEFAULT_WEEKS.exists():
        weeks = json.loads(DEFAULT_WEEKS.read_text(encoding="utf-8"))
    problems = validate(plan, weeks)
    if problems:
        print(f"FAILED: {len(problems)} problem(s) in {plan_path.name}")
        for p in problems:
            print("  -", p)
        return 1
    print(f"OK: {plan_path.name} has 365 valid days in 52 weeks plus the Day 365 celebration"
          + (" and matching weeks.json" if weeks is not None else "") + ".")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

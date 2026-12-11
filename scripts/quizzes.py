"""Weekly quiz + Scripture-card content checks (data/quizzes.json).

Usage:
    py scripts/quizzes.py check            # structure must be valid (exit 1); stale weeks are warnings
    py scripts/quizzes.py check --strict   # release gate: stale or unstamped weeks also fail
    py scripts/quizzes.py stamp 5 6 7      # after reviewing those weeks against the canonical plan

Each quiz carries a 'source' fingerprint of its week's "day|title|scripture" lines.
When the print team changes a week, the fingerprint stops matching and the app hides
that quiz (it never shows questions about readings that changed). Re-read the week,
fix the questions, then stamp it again. The app computes the same FNV-1a hash
(app/js/quiz.js) so the two can never disagree.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "data" / "year-plan.json"
QUIZZES = ROOT / "data" / "quizzes.json"
MIN_QUESTIONS, MAX_QUESTIONS, OPTIONS = 3, 8, 3


def fingerprint(plan, week):
    lines = [f"{r['day']}|{r['title']}|{r['scripture']}" for r in plan if r.get("week") == week]
    h = 0x811C9DC5
    for byte in "\n".join(lines).encode("utf-8"):
        h ^= byte
        h = (h * 0x01000193) & 0xFFFFFFFF
    return f"{h:08x}"


def check(plan, data):
    """Return (problems, stale_weeks). Problems are structural and always fatal."""
    problems, stale = [], []
    weeks_days = {}
    for r in plan:
        weeks_days.setdefault(r["week"], set()).add(r["day"])
    seen = set()
    for i, w in enumerate(data.get("weeks", [])):
        n = w.get("week")
        where = f"Quiz week {n}"
        if not isinstance(n, int) or n not in weeks_days or n > 52:
            problems.append(f"Quiz entry {i + 1} has an invalid week {n!r}.")
            continue
        if n in seen:
            problems.append(f"{where} appears twice.")
        seen.add(n)
        mem = w.get("memory") or {}
        if not str(mem.get("ref", "")).strip() or not str(mem.get("text", "")).strip():
            problems.append(f"{where} needs a memory verse ref and text.")
        qs = w.get("questions") or []
        if not MIN_QUESTIONS <= len(qs) <= MAX_QUESTIONS:
            problems.append(f"{where} has {len(qs)} questions (need {MIN_QUESTIONS}-{MAX_QUESTIONS}).")
        texts = set()
        for j, q in enumerate(qs, 1):
            tag = f"{where} question {j}"
            if q.get("day") not in weeks_days[n]:
                problems.append(f"{tag} points at day {q.get('day')}, which is not in week {n}.")
            for f in ("q", "explain"):
                if not str(q.get(f, "")).strip():
                    problems.append(f"{tag} is missing '{f}'.")
            opts = q.get("options") or []
            if len(opts) != OPTIONS or len({str(o).strip().lower() for o in opts}) != OPTIONS or not all(str(o).strip() for o in opts):
                problems.append(f"{tag} needs {OPTIONS} different, non-empty options (correct answer first).")
            key = str(q.get("q", "")).strip().lower()
            if key in texts:
                problems.append(f"{tag} repeats another question.")
            texts.add(key)
        if w.get("source") != fingerprint(plan, n):
            stale.append(n)
    return problems, stale


def load():
    return json.loads(PLAN.read_text(encoding="utf-8")), json.loads(QUIZZES.read_text(encoding="utf-8"))


def main(argv):
    if len(argv) < 2 or argv[1] not in ("check", "stamp"):
        print(__doc__)
        return 2
    plan, data = load()
    if argv[1] == "stamp":
        targets = {int(a) for a in argv[2:]}
        if not targets:
            print("Name the weeks you reviewed, e.g. py scripts/quizzes.py stamp 5 6")
            return 2
        for w in data["weeks"]:
            if w["week"] in targets:
                w["source"] = fingerprint(plan, w["week"])
                print(f"Stamped week {w['week']}: {w['source']}")
        QUIZZES.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return 0
    problems, stale = check(plan, data)
    for p in problems:
        print("PROBLEM:", p)
    if stale:
        print(f"{'PROBLEM' if '--strict' in argv else 'WARNING'}: weeks changed since their quiz was reviewed "
              f"(hidden in the app until re-stamped): {', '.join(map(str, stale))}")
    if problems or (stale and "--strict" in argv):
        return 1
    print(f"OK: {len(data['weeks'])} weekly quizzes, {sum(len(w['questions']) for w in data['weeks'])} questions"
          f"{'' if not stale else f', {len(stale)} awaiting review'}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

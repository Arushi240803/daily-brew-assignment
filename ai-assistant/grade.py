"""Helps you grade answers by hand (the assignment says hand grading is fine).

  python grade.py            grade your REAL results (results_baseline.json, results_mine.json)
For each answer it shows the question, what a good answer contains (eval/expected.md), the answer,
and an AUTO-HINT (keyword check from eval/checks.json). The hint is only a helper; YOU decide.
Type g = good, b = bad, s = skip for now, q = save and quit. Grades are saved in eval/grades_*.json.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def expected_lines():
    rows = {}
    for line in (HERE / "eval" / "expected.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|[^|]*\|\s*(.*?)\s*\|\s*$", line)
        if m:
            rows[m.group(1)] = m.group(2)
    return rows


def auto_hint(number, answer, checks):
    """PASS if every must_include_any group has a word in the answer and no must_not word appears."""
    rule = checks.get(str(number), {})
    text = answer.lower()
    ok_groups = all(any(w in text for w in group) for group in rule.get("must_include_any", []))
    forbidden = [w for w in rule.get("must_not", []) if w in text]
    return ("PASS" if ok_groups and not forbidden else "CHECK"), forbidden


def grade_file(label, results_file, grades_file, expected, checks):
    results = json.loads(results_file.read_text(encoding="utf-8"))
    if results and results[0].get("mock"):
        print(f"{results_file.name} is MOCK data. Grading mock answers is meaningless; run a real evaluation first.")
        return
    grades = json.loads(grades_file.read_text(encoding="utf-8")) if grades_file.exists() else {}
    for i, r in enumerate(results, 1):
        if str(i) in grades:
            continue
        hint, forbidden = auto_hint(i, r["answer"], checks)
        print(f"\n=== {label} | Q{i}: {r['question']}\nEXPECTED: {expected.get(str(i), '?')}\nANSWER  : {r['answer']}")
        print(f"AUTO-HINT: {hint}" + (f" (forbidden words found: {forbidden})" if forbidden else ""))
        choice = input("good / bad / skip / quit? [g/b/s/q] ").strip().lower()
        if choice == "q":
            break
        if choice in ("g", "b"):
            grades[str(i)] = "good" if choice == "g" else "bad"
            grades_file.write_text(json.dumps(grades, indent=2), encoding="utf-8")
    print(f"{label}: {sum(v == 'good' for v in grades.values())} good, {sum(v == 'bad' for v in grades.values())} bad, "
          f"{15 - len(grades)} not graded")


if __name__ == "__main__":
    expected = expected_lines()
    checks = json.loads((HERE / "eval" / "checks.json").read_text(encoding="utf-8"))
    for label, name in (("BASELINE", "baseline"), ("MINE", "mine")):
        rf = HERE / f"results_{name}.json"
        if not rf.exists():
            print(f"{rf.name} not found. Run a real evaluation first: python run_eval.py")
            continue
        grade_file(label, rf, HERE / "eval" / f"grades_{name}.json", expected, checks)

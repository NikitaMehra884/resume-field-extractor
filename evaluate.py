import json
from pathlib import Path

from extractor import extract_resume


BASE_DIR = Path(__file__).parent
RESUME_DIR = BASE_DIR / "data" / "resumes"
GROUND_TRUTH_FILE = BASE_DIR / "data" / "ground_truth.json"

FIELDS = ["name", "email", "total_years_experience", "skills"]


def find_expected(ground_truth, resume_name):
    for item in ground_truth:
        if item.get("file") == resume_name:
            return item
    return None


def explain_failure(field, expected_val, actual_val):
    if field == "name":
        if actual_val is None:
            return "Name extractor skipped lines with labels, '@', or digits and found no matching name line."
        return f"Expected '{expected_val}' but picked '{actual_val}' (likely matched a title/header line above the name)."

    if field == "email":
        return f"Expected '{expected_val}' but extracted '{actual_val}'."

    if field == "total_years_experience":
        if actual_val == 0.0 and expected_val > 0:
            return "No matching work experience section heading or supported date range was found."
        if actual_val > expected_val:
            return "Overlapping or extra date ranges were summed together, inflating the total."
        return f"Expected {expected_val} years but calculated {actual_val} years."

    if field == "skills":
        missing = sorted(set(expected_val) - set(actual_val))
        extra = sorted(set(actual_val) - set(expected_val))
        parts = []
        if missing:
            parts.append(f"missed {missing}")
        if extra:
            parts.append(f"incorrectly added {extra}")
        return "Skill mismatch: " + ", ".join(parts) + "."

    return "Field mismatch."


def evaluate():
    with open(GROUND_TRUTH_FILE, "r", encoding="utf-8") as file:
        ground_truth = json.load(file)

    total = 0
    exact_matches = 0
    correct = {field: 0 for field in FIELDS}
    failures = []

    print("\nPER-RESUME RESULTS")
    print("=" * 60)

    for resume_file in sorted(RESUME_DIR.glob("*.txt")):
        resume_name = resume_file.name
        expected = find_expected(ground_truth, resume_name)

        if expected is None:
            print(f"WARNING: Ground truth missing for {resume_name}")
            continue

        resume_text = resume_file.read_text(encoding="utf-8")
        actual = extract_resume(resume_text)
        total += 1

        row_errors = []

        for field in FIELDS:
            exp_val = expected[field]
            act_val = actual.get(field)

            if field == "skills":
                matched = set(exp_val) == set(act_val or [])
            else:
                matched = exp_val == act_val

            if matched:
                correct[field] += 1
            else:
                row_errors.append({
                    "field": field,
                    "expected": exp_val,
                    "actual": act_val,
                    "reason": explain_failure(field, exp_val, act_val),
                })

        status = "PASS" if not row_errors else "FAIL"
        print(f"\n[{status}] {resume_name}")
        print(f"  Expected: name={expected['name']!r}, email={expected['email']!r}, "
              f"exp={expected['total_years_experience']}, skills={expected['skills']}")
        print(f"  Actual:   name={actual['name']!r}, email={actual['email']!r}, "
              f"exp={actual['total_years_experience']}, skills={actual['skills']}")

        if row_errors:
            failures.append({
                "resume": resume_name,
                "error_count": len(row_errors),
                "errors": row_errors,
            })
        else:
            exact_matches += 1

    print("\n\nSUMMARY")
    print("=" * 60)

    total_field_checks = total * len(FIELDS)
    total_field_correct = sum(correct.values())

    for field in FIELDS:
        acc = (correct[field] / total * 100) if total else 0.0
        print(f"{field}: {acc:.2f}% ({correct[field]}/{total})")

    overall_field_acc = (total_field_correct / total_field_checks * 100) if total_field_checks else 0.0
    exact_acc = (exact_matches / total * 100) if total else 0.0

    print(f"\nOverall field accuracy: {overall_field_acc:.2f}% ({total_field_correct}/{total_field_checks})")
    print(f"Exact-match resumes: {exact_acc:.2f}% ({exact_matches}/{total})")
    print(f"Total resumes evaluated: {total}")
    print(f"Resumes with errors: {len(failures)}")

    failures.sort(key=lambda item: (-item["error_count"], item["resume"]))
    worst = failures[:5]

    print(f"\nWORST FAILURE CASES (showing {len(worst)} of {len(failures)})")
    print("=" * 60)

    if not worst:
        print("No failures found.")
    else:
        for index, failure in enumerate(worst, start=1):
            print(f"\n{index}. {failure['resume']} ({failure['error_count']} field(s) wrong)")
            for err in failure["errors"]:
                print(f"   - {err['field']}: expected {err['expected']!r}, got {err['actual']!r}")
                print(f"     Why: {err['reason']}")


if __name__ == "__main__":
    evaluate()

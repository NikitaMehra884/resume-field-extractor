
import json
from pathlib import Path

from pdf_reader import read_pdf
from extractor import extract_resume


with open("data/ground_truth.json", "r", encoding="utf-8") as file:
    ground_truth = json.load(file)

total = len(ground_truth)

correct = {
    "name": 0,
    "email": 0,
    "total_years_experience": 0,
    "skills": 0,
}

failures = []

for item in ground_truth:
    pdf_path = Path("data/resumes") / item["file"]

    resume_text = read_pdf(str(pdf_path))
    result = extract_resume(resume_text)

    row_errors = []

    for field in correct:
        expected = item[field]
        actual = result.get(field)

        if field == "skills":
            expected = set(expected)
            actual = set(actual or [])

        if expected == actual:
            correct[field] += 1
        else:
            row_errors.append({
                "field": field,
                "expected": item[field],
                "actual": result.get(field),
            })

    if row_errors:
        failures.append({
            "resume": item["file"],
            "errors": row_errors,
        })

print("\nEvaluation Results")
print("-----------------")

for field, count in correct.items():
    accuracy = (count / total) * 100
    print(f"{field}: {accuracy:.2f}% ({count}/{total})")

print("\nWorst 5 failures")
print("----------------")

for failure in failures[:5]:
    print(json.dumps(failure, indent=4))

print(f"\nTotal resumes evaluated: {total}")
print(f"Resumes with errors: {len(failures)}")

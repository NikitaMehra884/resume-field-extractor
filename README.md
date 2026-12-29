# Resume Field Extractor

A simple rule-based Python tool that reads a plain-text resume (`.txt`) and extracts:

1. Name
2. Email
3. Total years of work experience
4. List of skills

The output is printed as JSON.

## Approach

This project uses standard Python libraries (`re`, `datetime`, `json`, `pathlib`) with regular expressions and keyword matching against a predefined list of skills.

I chose a rule-based approach because it is easy to read, explain, test, and run locally without any LLM, paid API, or complex ML model.

## Project Structure

```text
resume-extractor/
    extractor.py
    main.py
    evaluate.py
    generate_dataset.py
    data/
        resumes/
        ground_truth.json
    tests/
        test_extractor.py
    README.md
    NOTES.md
    requirements.txt
    .gitignore
```

## Requirements

- Python 3.9 or higher (tested with Python 3.15.2)
- `pytest` (for running tests)

## Installation (Windows PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run the Extractor

```powershell
python main.py data/resumes/resume_01.txt
```

### Sample Input (`data/resumes/resume_01.txt`)

```text
Aarav Sharma
Email: aarav.sharma@example.com
Phone: +91-90000-00001

WORK EXPERIENCE
Software Developer - Acme Tech
Jan 2022 - Dec 2023
Built internal automation scripts and reporting tools.

EDUCATION
B.Tech Computer Science, 2018 - 2022

SKILLS
Python, SQL, Git
```

### Sample Output JSON

```json
{
    "name": "Aarav Sharma",
    "email": "aarav.sharma@example.com",
    "total_years_experience": 1.92,
    "skills": [
        "Python",
        "SQL",
        "Git"
    ]
}
```

## Run Tests

```powershell
python -m pytest tests -v
```

## Reproduce Evaluation Results

The repository already includes the 20 synthetic plain-text resumes in `data/resumes/` and their manually checked answers in `data/ground_truth.json`.

To regenerate the 20 `.txt` resumes if needed:

```powershell
python generate_dataset.py
```

To run the evaluation:

```powershell
python evaluate.py
```

### Latest Evaluation Summary (20 synthetic resumes)

| Field | Accuracy |
|---|---:|
| Name | 85.00% (17/20) |
| Email | 100.00% (20/20) |
| Total years experience | 75.00% (15/20) |
| Skills | 100.00% (20/20) |

- Overall field accuracy: **90.00% (72/80)**
- Exact-match resumes: **65.00% (13/20)**
- Resumes with errors: **7 / 20**

See [NOTES.md](NOTES.md) for failure analysis and the failed experiment.

## Known Limitations

- Only supports plain-text (`.txt`) resumes, not PDFs or scanned images.
- Name extraction picks the first simple 2–4 word line in the top 10 lines, so labels like `Name: ...`, job titles above the name, or `Name | email` on one line can fail.
- Year-only date ranges (`2020 - 2023`) right after a word on the previous line can fail because `\s+` in `date_pattern` matches newlines.
- `YYYY-MM` date ranges (like `2021-03 - 2023-09`) are not matched by `date_pattern` even though `parse_date` can parse them.
- Unusual work section headings like `CAREER SUMMARY` are not matched.
- Overlapping employment date ranges are summed directly, which can double-count months.
- Skill extraction only finds exact names listed in `SKILLS` (aliases like `Postgres` or `JS` are not mapped).
- Results are measured on 20 synthetic resumes and may be lower on real-world resumes.

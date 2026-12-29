# Notes

## 1. My Approach

I built a small rule-based resume extractor in plain Python (`extractor.py`). It takes resume text as a string and returns a dictionary with `name`, `email`, `total_years_experience`, and `skills`.

- `extract_email` uses a standard regex to grab the first email address.
- `extract_name` scans the first 10 lines and picks the first line with 2 to 4 words that does not contain `@`, digits, `resume`/`cv`, or labels like `Name:`.
- `extract_experience` looks inside common work experience headings (`WORK EXPERIENCE`, `PROFESSIONAL EXPERIENCE`, `EMPLOYMENT HISTORY`, `WORK HISTORY`, `EXPERIENCE`) so education dates are skipped, finds date ranges, parses them with `datetime.strptime`, and sums positive month differences.
- `extract_skills` checks each skill from a fixed `SKILLS` list using boundary checks (`(?<![A-Za-z0-9+#])` and `(?![A-Za-z0-9+#])`) so `C` is not falsely matched inside `C++` or `C#`.

I kept `main.py`, `evaluate.py`, and `generate_dataset.py` simple and separated so each file has one job and is easy to walk through in an interview.

## 2. Two Important Decisions (and Rejected Alternatives)

### Decision 1: Rule-based Python instead of an LLM or ML model
- Why I chose it: No API key, no cost, deterministic output, and easy to explain line by line.
- Alternative rejected: Calling an LLM API. It adds external dependencies, cost, and non-deterministic output, and the assignment specifically asks for a simple rule-based approach.

### Decision 2: Plain-text (`.txt`) resumes instead of PDFs
- Why I chose it: The assignment asks for plain-text resumes and minimal dependencies. Dropping `pypdf` and `reportlab` removed unnecessary setup steps and left only `pytest` in `requirements.txt`.
- Alternative rejected: Keeping PDF parsing with `pdf_reader.py` and OCR. It adds extra libraries and failure modes that are outside the core task.

## 3. One Thing That Is Currently Wrong or Unfinished

In `extractor.py`, the `date_pattern` inside `extract_experience` uses `\s+` in `[A-Za-z]{3,9}\s+\d{4}`. Because `\s+` matches newlines (`\n`), a year-only date range right under a company name can accidentally match the last word of the previous line plus the start year (for example, `Grid\n2020` in `resume_06.txt` and `Engineer\n2019` in `resume_09.txt`). When `parse_date` receives `Grid\n2020`, it fails and returns `None`, so both resumes return `0.0` years instead of `3.0`.

Other real gaps that show up in the evaluation:
- `extract_name` misses `Name: Meera Kapoor` (`resume_06.txt`), `Manav Bhat | manav.bhat@example.com | New Delhi` (`resume_19.txt`), and picks `Senior Backend Engineer` over `Rohan Mehta` (`resume_17.txt`).
- `date_pattern` does not match `YYYY-MM` ranges (`resume_10.txt`).
- `section_pattern` does not include `CAREER SUMMARY` (`resume_13.txt`).
- Overlapping jobs in `resume_11.txt` are summed (`2.83` instead of `1.92`).

## 4. What I Would Improve With One Extra Day

- Replace `\s+` with `[ \t]+` in `date_pattern` so month-year matches do not cross line breaks.
- Add `YYYY-MM` support to `date_pattern` so it matches what `parse_date` already supports.
- Merge overlapping `(start_date, end_date)` intervals before summing months.
- Add a few more section headings like `CAREER SUMMARY` and strip `Name:` prefixes instead of skipping them.
- Add a small skip list of common job title words (like `Engineer`, `Developer`, `Work Experience`) when picking the candidate name.

## 5. How the Evaluation Dataset Was Created and Checked

I updated `generate_dataset.py` to write 20 synthetic plain-text resumes in `data/resumes/`. Instead of reusing one identical template, I varied the layouts, email formats, date formats (`Jan 2022 - Dec 2023`, `January 2021 to July 2023`, `03/2021 - 09/2022`, `01-2022 to 01-2024`, `2020 - 2023`, `2021-03 - 2023-09`, en-dash `–`), section order, and edge cases (missing email, fresher with no experience, missing skills section, overlapping jobs, `C`/`C++`/`C#` together, skills embedded in sentences, and `Name:` / title-above-name / pipe-separated headers).

I wrote `data/ground_truth.json` separately by reading each resume and calculating the expected values by hand instead of copying output from `extractor.py`.

## 6. What the Results Mean (and Their Limitations)

Running `python evaluate.py` on the 20 synthetic resumes gives:
- `name`: 85.00% (17/20)
- `email`: 100.00% (20/20)
- `total_years_experience`: 75.00% (15/20)
- `skills`: 100.00% (20/20)
- Overall field accuracy: 90.00% (72/80)
- Exact-match resumes: 65.00% (13/20)
- Resumes with errors: 7/20

Worst 5 failure cases reported by `evaluate.py`:
1. `resume_06.txt` (2 fields wrong): `name` returned `'Work Experience'` instead of `'Meera Kapoor'` because `Name:` was skipped; `total_years_experience` returned `0.0` instead of `3.0` because `\s+` matched across the newline (`Grid\n2020`).
2. `resume_09.txt` (1 field wrong): `total_years_experience` returned `0.0` instead of `3.0` for the same newline regex bug (`Engineer\n2019`).
3. `resume_10.txt` (1 field wrong): `total_years_experience` returned `0.0` instead of `2.5` because `2021-03 - 2023-09` is not matched by `date_pattern`.
4. `resume_11.txt` (1 field wrong): `total_years_experience` returned `2.83` instead of `1.92` because the overlapping freelance job was summed with the full-time job.
5. `resume_13.txt` (1 field wrong): `total_years_experience` returned `0.0` instead of `3.0` because `CAREER SUMMARY` is not in `section_pattern`.

(The other 2 failing resumes were `resume_17.txt` and `resume_19.txt`, both on `name`.)

These numbers only reflect 20 small synthetic resumes I wrote myself. They do not represent accuracy on real-world resumes, where two-column layouts, typos, unusual headings, and skill aliases are much more common.

## 7. Failed Experiment

- **Change tried**: Removed the work-experience section check in `extract_experience` so `date_pattern` scanned the entire resume text instead of stopping at `EDUCATION`/`SKILLS`. I wanted to see if that would fix missed headings like `CAREER SUMMARY` (`resume_13.txt`).
- **Accuracy before**:
  - `name`: 85.00% (17/20)
  - `email`: 100.00% (20/20)
  - `total_years_experience`: 75.00% (15/20)
  - `skills`: 100.00% (20/20)
  - Overall field accuracy: 90.00% (72/80)
  - Exact-match resumes: 65.00% (13/20)
  - Resumes with errors: 7
- **Accuracy after**:
  - `name`: 85.00% (17/20)
  - `email`: 100.00% (20/20)
  - `total_years_experience`: 60.00% (12/20)
  - `skills`: 100.00% (20/20)
  - Overall field accuracy: 86.25% (69/80)
  - Exact-match resumes: 50.00% (10/20)
  - Resumes with errors: 10
- **Why it did not help**: It fixed `resume_13.txt` (`0.0` -> `3.0`), but it broke 4 other resumes (`resume_01.txt`: `1.92` -> `5.92`, `resume_02.txt`: `2.5` -> `6.5`, `resume_04.txt`: `1.5` -> `5.25`, `resume_14.txt`: `2.5` -> `6.5`) because Education dates got counted as work experience. After measuring the drop, I reverted this change.
- **What this proves and does not prove**: It shows that dropping section filtering altogether hurts accuracy whenever resumes include education dates. It does not prove that unusual headings cannot be supported — adding headings like `CAREER SUMMARY` to `section_pattern` would be a safer fix than scanning the whole resume.

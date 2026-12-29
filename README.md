
# Resume Field Extractor

A Python tool that extracts structured information from PDF resumes and returns JSON.

## Extracted Fields

- Name
- Email
- Total years of professional experience
- Skills

## Approach

This project uses a rule-based extraction approach with Python regular expressions and keyword matching.

PDF text is extracted using `pypdf`. The extracted text is then processed by custom functions.

I chose a rule-based approach because it is lightweight, easy to understand, reproducible, and does not require an external API or model.

## Project Structure

```text
resume-extractor/
├── main.py
├── extractor.py
├── pdf_reader.py
├── evaluate.py
├── generate_dataset.py
├── data/
│   ├── resumes/
│   └── ground_truth.json
├── tests/
│   └── test_extractor.py
├── README.md
└── NOTES.md
```

## Setup

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install pypdf reportlab pytest
```

## Run the Extractor

Place a PDF resume named `resume.pdf` in the project root.

Run:

```powershell
python main.py
```

The extracted information will be printed as JSON.

## Generate Evaluation Dataset

Run:

```powershell
python generate_dataset.py
```

This creates 20 synthetic PDF resumes and their expected answers in `data/ground_truth.json`.

## Run Evaluation

```powershell
python evaluate.py
```

The evaluation reports accuracy for each field and lists resumes with extraction errors.

## Run Tests

```powershell
python -m pytest tests -v
```

## Current Evaluation

The current synthetic dataset contains 20 resumes.

| Field | Accuracy |
|---|---:|
| Name | 100% |
| Email | 100% |
| Experience | 100% |
| Skills | 100% |

These results apply only to the current synthetic dataset and do not represent expected accuracy on real-world resumes.

## Limitations

- Scanned image-only PDFs are not supported without OCR.
- Name extraction depends on resume formatting.
- Experience extraction uses date ranges in work experience sections.
- Overlapping employment periods may be double-counted.
- Skill extraction depends on the predefined skill dictionary.
- Unusual date formats and resume layouts may cause errors.

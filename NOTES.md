
# Development Notes

## Approach

I built a rule-based resume field extractor using Python.

The tool reads PDF resumes using pypdf and extracts:
- Candidate name
- Email address
- Total years of experience
- Skills

I chose a rule-based approach because it is lightweight, explainable, easy to debug, and does not require an external API or model.

## Design Decisions

### Decision 1: Rule-based extraction

I chose regular expressions and predefined skill matching instead of a large language model.

Why:
- No API key or network connection required
- Easy to reproduce
- Easy to explain and debug
- Works well for structured resumes

Rejected option: Using an LLM API for extraction.

Reason: It adds external dependencies, cost, and possible inconsistent output.

### Decision 2: PDF text extraction with pypdf

I used pypdf to read text directly from PDF files.

Rejected option: OCR for every PDF.

Reason: OCR adds extra dependencies and processing complexity. The current scope focuses on text-based PDFs.

## Evaluation

I created 20 synthetic PDF resumes and manually specified expected field values in ground_truth.json.

Initial evaluation:
- Name: 100%
- Email: 100%
- Experience: 100%
- Skills: 90%

After improving skill matching boundaries:
- Name: 100%
- Email: 100%
- Experience: 100%
- Skills: 100%

The initial skill matching incorrectly detected C inside C++.

## Failed Experiment

Experiment: I initially used simple substring matching for skills.

Result:
- Skills accuracy: 90% (18/20)
- Two resumes incorrectly included C when the expected skill was C++.

The change to boundary-aware regular expressions improved skills accuracy to 100% (20/20) on the current synthetic dataset.

Note: This experiment improved accuracy. A separate attempted change that does not improve accuracy will be measured and documented before submission.

## Limitations

- The evaluation dataset contains synthetic resumes.
- Results may not generalize to real-world resume layouts.
- Scanned PDFs require OCR.
- Name extraction depends on formatting.
- Experience extraction may miscalculate overlapping job periods.
- Skills are limited to the predefined dictionary.

## What I Would Improve With One Extra Day

- Test on more diverse real-world resume layouts.
- Add OCR support for scanned PDFs.
- Improve experience calculation for overlapping employment.
- Expand skill matching and handle aliases.
- Add more automated tests and error handling.

## Known Weak Point

The experience extractor currently adds date ranges within the work experience section. If two jobs overlap, the same months may be counted twice.

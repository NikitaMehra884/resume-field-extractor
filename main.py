
from pdf_reader import read_pdf
from extractor import extract_resume
import json

pdf_path = "resume.pdf"

resume_text = read_pdf(pdf_path)

result = extract_resume(resume_text)

print("\nExtracted Resume Data:")
print(json.dumps(result, indent=4))

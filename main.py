import json
import sys
from pathlib import Path

from extractor import extract_resume


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <resume.txt>")
        return

    file_path = Path(sys.argv[1])

    if not file_path.exists():
        print(f"Error: file not found: {file_path}")
        return

    try:
        resume_text = file_path.read_text(encoding="utf-8")
        result = extract_resume(resume_text)

        print(json.dumps(result, indent=4))

    except Exception as error:
        print(f"Error reading resume: {error}")


if __name__ == "__main__":
    main()

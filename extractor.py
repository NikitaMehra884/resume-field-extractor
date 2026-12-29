
import re
from datetime import datetime


SKILLS = [
    "Python", "Java", "C", "C++", "C#", "JavaScript",
    "TypeScript", "HTML", "CSS", "SQL", "React", "Angular",
    "Node.js", "Express", "FastAPI", "Django", "Flask",
    "Spring Boot", "Machine Learning", "Deep Learning",
    "Artificial Intelligence", "NLP", "Computer Vision",
    "TensorFlow", "PyTorch", "Scikit-learn", "Pandas",
    "NumPy", "AWS", "Azure", "Google Cloud", "Docker",
    "Kubernetes", "Git", "GitHub", "MongoDB", "MySQL",
    "PostgreSQL", "REST API", "Linux", "Data Analysis",
    "Excel", "Power BI", "Tableau", "Figma"
]


def clean_text(text):
    return re.sub(r"\s+", " ", text).strip()


def extract_email(text):
    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    match = re.search(pattern, text)

    if match:
        return match.group(0)

    return None


def extract_name(text):
    lines = text.splitlines()

    for line in lines[:10]:
        line = line.strip()

        if not line:
            continue

        if "@" in line:
            continue

        if re.search(r"resume|curriculum vitae|cv", line, re.IGNORECASE):
            continue

        if re.search(r"^(name|email|phone|contact)\s*:", line, re.IGNORECASE):
            continue

        if re.search(r"\d", line):
            continue

        words = line.split()

        if 2 <= len(words) <= 4:
            return line.title()

    return None


def extract_skills(text):
    found_skills = []

    for skill in SKILLS:
        pattern = (
            r"(?<![A-Za-z0-9+#])"
            + re.escape(skill)
            + r"(?![A-Za-z0-9+#])"
        )

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


def parse_date(date_text):
    date_text = date_text.strip()

    formats = [
        "%b %Y",
        "%B %Y",
        "%m/%Y",
        "%m-%Y",
        "%Y-%m",
        "%Y"
    ]

    for date_format in formats:
        try:
            return datetime.strptime(date_text, date_format)
        except ValueError:
            continue

    return None


def extract_experience(text):
    # Only count dates inside work experience sections
    section_pattern = (
        r"(WORK EXPERIENCE|PROFESSIONAL EXPERIENCE|"
        r"EMPLOYMENT HISTORY|WORK HISTORY|EXPERIENCE)"
        r"(.*?)(?="
        r"\n\s*(EDUCATION|PROJECTS|SKILLS|CERTIFICATIONS|ACHIEVEMENTS)\b"
        r"|$)"
    )

    section_match = re.search(
        section_pattern,
        text,
        re.IGNORECASE | re.DOTALL
    )

    if not section_match:
        return 0.0

    experience_text = section_match.group(2)

    date_pattern = (
        r"([A-Za-z]{3,9}\s+\d{4}|\d{1,2}[/-]\d{4}|\d{4})"
        r"\s*(?:-|to|–|—)\s*"
        r"(Present|Current|Now|"
        r"[A-Za-z]{3,9}\s+\d{4}|\d{1,2}[/-]\d{4}|\d{4})"
    )

    date_ranges = re.findall(
        date_pattern,
        experience_text,
        re.IGNORECASE
    )

    total_months = 0

    for start_text, end_text in date_ranges:
        start_date = parse_date(start_text)

        if end_text.lower() in ["present", "current", "now"]:
            end_date = datetime.now()
        else:
            end_date = parse_date(end_text)

        if not start_date or not end_date:
            continue

        months = (
            (end_date.year - start_date.year) * 12
            + end_date.month - start_date.month
        )

        if months > 0:
            total_months += months

    return round(total_months / 12, 2)


def extract_resume(text):
    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "total_years_experience": extract_experience(text),
        "skills": extract_skills(text)
    }


import json
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


RESUME_FOLDER = Path("data/resumes")
RESUME_FOLDER.mkdir(parents=True, exist_ok=True)

# Synthetic candidates and manually specified expected values
candidates = [
    {"name": "Aarav Sharma", "email": "aarav01@example.com", "start": "Jan 2024", "end": "Dec 2025", "skills": ["Python", "SQL", "Git"]},
    {"name": "Riya Verma", "email": "riya02@example.com", "start": "Jan 2023", "end": "Dec 2025", "skills": ["Java", "Spring Boot", "MySQL"]},
    {"name": "Kabir Singh", "email": "kabir03@example.com", "start": "Jun 2022", "end": "Jun 2024", "skills": ["JavaScript", "React", "HTML", "CSS"]},
    {"name": "Ananya Gupta", "email": "ananya04@example.com", "start": "Mar 2024", "end": "Dec 2025", "skills": ["Python", "Machine Learning", "Pandas"]},
    {"name": "Ishaan Joshi", "email": "ishaan05@example.com", "start": "Jan 2021", "end": "Dec 2024", "skills": ["C++", "Linux", "Git"]},
    {"name": "Meera Kapoor", "email": "meera06@example.com", "start": "Jul 2023", "end": "Dec 2025", "skills": ["Java", "SQL", "Docker"]},
    {"name": "Dev Malhotra", "email": "dev07@example.com", "start": "Jan 2022", "end": "Jan 2025", "skills": ["Python", "FastAPI", "PostgreSQL"]},
    {"name": "Sana Khan", "email": "sana08@example.com", "start": "Apr 2024", "end": "Dec 2025", "skills": ["JavaScript", "Node.js", "MongoDB"]},
    {"name": "Aditya Rao", "email": "aditya09@example.com", "start": "Jan 2020", "end": "Dec 2023", "skills": ["C", "C++", "Linux"]},
    {"name": "Tanya Das", "email": "tanya10@example.com", "start": "Jan 2023", "end": "Jun 2025", "skills": ["Python", "Django", "MySQL"]},
    {"name": "Rehan Ali", "email": "rehan11@example.com", "start": "May 2022", "end": "Dec 2025", "skills": ["React", "JavaScript", "GitHub"]},
    {"name": "Pooja Nair", "email": "pooja12@example.com", "start": "Jan 2024", "end": "Dec 2025", "skills": ["SQL", "Excel", "Data Analysis"]},
    {"name": "Arjun Patel", "email": "arjun13@example.com", "start": "Jan 2021", "end": "Dec 2024", "skills": ["Python", "AWS", "Docker"]},
    {"name": "Simran Kaur", "email": "simran14@example.com", "start": "Jun 2023", "end": "Dec 2025", "skills": ["HTML", "CSS", "Angular"]},
    {"name": "Yash Thakur", "email": "yash15@example.com", "start": "Jan 2022", "end": "Dec 2024", "skills": ["Java", "Git", "REST API"]},
    {"name": "Nisha Roy", "email": "nisha16@example.com", "start": "Jan 2024", "end": "Dec 2025", "skills": ["Python", "TensorFlow", "NLP"]},
    {"name": "Rohan Mehta", "email": "rohan17@example.com", "start": "Jan 2020", "end": "Dec 2025", "skills": ["C++", "SQL", "PostgreSQL"]},
    {"name": "Ira Sethi", "email": "ira18@example.com", "start": "Feb 2023", "end": "Dec 2025", "skills": ["JavaScript", "Express", "MongoDB"]},
    {"name": "Manav Bhat", "email": "manav19@example.com", "start": "Jan 2022", "end": "Dec 2025", "skills": ["Python", "Flask", "Git"]},
    {"name": "Diya Bose", "email": "diya20@example.com", "start": "Jan 2024", "end": "Dec 2025", "skills": ["Java", "SQL", "AWS"]},
]

ground_truth = []

for index, candidate in enumerate(candidates, start=1):
    filename = f"resume_{index:02}.pdf"
    filepath = RESUME_FOLDER / filename

    pdf = canvas.Canvas(str(filepath), pagesize=A4)
    text = pdf.beginText(50, 790)
    text.setFont("Helvetica", 12)

    lines = [
        candidate["name"],
        "Email: " + candidate["email"],
        "",
        "WORK EXPERIENCE",
        "Software Developer",
        candidate["start"] + " - " + candidate["end"],
        "Worked on software development and team projects.",
        "",
        "SKILLS",
        ", ".join(candidate["skills"]),
    ]

    for line in lines:
        text.textLine(line)

    pdf.drawText(text)
    pdf.save()

    # Expected values are specified from the synthetic resume records
    start_month = int(candidate["start"].split()[1]) * 12
    end_month = int(candidate["end"].split()[1]) * 12

    months = end_month - start_month
    # Include month difference from the actual month names
    from datetime import datetime
    start_date = datetime.strptime(candidate["start"], "%b %Y")
    end_date = datetime.strptime(candidate["end"], "%b %Y")
    months = (end_date.year - start_date.year) * 12 + (
        end_date.month - start_date.month
    )

    ground_truth.append({
        "file": filename,
        "name": candidate["name"],
        "email": candidate["email"],
        "total_years_experience": round(months / 12, 2),
        "skills": candidate["skills"],
    })

with open("data/ground_truth.json", "w", encoding="utf-8") as file:
    json.dump(ground_truth, file, indent=4)

print("Generated 20 synthetic PDF resumes.")
print("Ground truth saved to data/ground_truth.json")

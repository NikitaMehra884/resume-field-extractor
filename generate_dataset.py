from pathlib import Path


RESUME_DIR = Path("data/resumes")
RESUME_DIR.mkdir(parents=True, exist_ok=True)


RESUMES = {
    "resume_01.txt": """Aarav Sharma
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
""",
    "resume_02.txt": """Riya Verma
riya_verma99@example.org
Bengaluru, India

PROFESSIONAL EXPERIENCE
Backend Engineer, BrightSoft
January 2021 to July 2023
Developed backend services and database queries.

EDUCATION
B.E. Information Technology (2016 - 2020)

SKILLS
Java | Spring Boot | MySQL
""",
    "resume_03.txt": """KABIR SINGH
Contact: kabir.singh+dev@example.net

EXPERIENCE
Frontend Intern - WebNest
Jun 2020 - Jun 2021

Frontend Developer - PixelCraft
Sep 2021 - Sep 2023

SKILLS
- JavaScript
- React
- HTML
- CSS
""",
    "resume_04.txt": """Ananya Gupta
ananya.g@mail.example.com

OBJECTIVE
Looking for data science roles.

WORK EXPERIENCE
ML Trainee | DataBridge
03/2021 - 09/2022
Built classification models and cleaned tabular datasets.

EDUCATION
B.Tech CSE, 08/2017 - 05/2021

SKILLS
Python, Machine Learning, Pandas, NumPy
""",
    "resume_05.txt": """Ishaan Joshi
ishaan05@example.com

WORK HISTORY
Systems Developer, CoreByte
Jan 2021 – Dec 2024
Worked on performance tuning and Linux tooling.

SKILLS
C++, Linux, Git
""",
    "resume_06.txt": """RESUME
Name: Meera Kapoor
Email: meera.kapoor@example.com

WORK EXPERIENCE
Software Engineer, CloudGrid
2020 - 2023

SKILLS
Java, SQL, Docker
""",
    "resume_07.txt": """Dev Malhotra
Bengaluru, India

WORK EXPERIENCE
Python Developer - FinSpark
Feb 2022 - Feb 2024
Designed REST endpoints and database schemas.

SKILLS
Python, FastAPI, PostgreSQL
""",
    "resume_08.txt": """Sana Khan
Email: sana.khan@example.in

SUMMARY
Final year computer science student seeking first full-time role.

EDUCATION
B.Tech Computer Science
2020 - 2024

PROJECTS
Student Portal using JavaScript, Node.js, and MongoDB.

SKILLS
JavaScript, Node.js, MongoDB
""",
    "resume_09.txt": """Aditya Rao
aditya_rao@example.com

EXPERIENCE
Embedded Software Engineer
2019 - 2022

SKILLS
Languages: C, C++, C#
OS: Linux
""",
    "resume_10.txt": """Tanya Das
Email: tanya.das@example.com

WORK EXPERIENCE
Web Developer - QuickCart
2021-03 - 2023-09
Built ecommerce backend features.

SKILLS
Python, Django, MySQL
""",
    "resume_11.txt": """Rehan Ali
rehan.ali@example.org

WORK EXPERIENCE
UI Developer - AlphaLabs
Jan 2021 - Dec 2022

Freelance Frontend Contractor
Jul 2021 - Jun 2022

SKILLS
React, JavaScript, GitHub
""",
    "resume_12.txt": """Email: pooja.nair@example.com
Phone: 9876543210
Pooja R Nair

WORK EXPERIENCE
Data Analyst, MetricFlow
Jul 2022 - Jan 2024
Created dashboards and weekly KPI reports.

SKILLS
SQL, Excel, Data Analysis, Power BI
""",
    "resume_13.txt": """Arjun Patel
arjun.patel@example.net

CAREER SUMMARY
Cloud Engineer - SkyInfra
Jan 2020 - Jan 2023
Managed containers and cloud deployments.

SKILLS
Python, AWS, Docker, Kubernetes
""",
    "resume_14.txt": """Simran Kaur
simran.kaur@example.com

EDUCATION
B.Tech IT
2017 - 2021

EXPERIENCE
Frontend Engineer - NovaUI
Jun 2021 - Dec 2023

SKILLS
HTML, CSS, Angular, TypeScript
""",
    "resume_15.txt": """Yash Thakur
yash.thakur@example.com

WORK EXPERIENCE
Operations Associate - LogiTrack
04/2021 - 04/2024
Coordinated vendor schedules and client communication.

STRENGTHS
Communication, Teamwork, Time Management
""",
    "resume_16.txt": """Nisha Roy
nisha.roy@example.com

EXPERIENCE
Junior ML Engineer - InsightAI
Jan 2022 - Jul 2024
- Built text classification pipelines using python and NLP.
- Trained neural networks with tensorflow and scikit-learn.
""",
    "resume_17.txt": """CURRICULUM VITAE
Senior Backend Engineer
Rohan Mehta
Email: rohan.m@example.com

WORK EXPERIENCE
Backend Developer - ScaleOps
Jan 2019 - Jan 2024

SKILLS
C++, SQL, PostgreSQL, REST API
""",
    "resume_18.txt": """Ira Sethi
ira.sethi@example.org

WORK EXPERIENCE
Software Engineer Trainee - CodeHive
May 2020 - Nov 2021
- Built APIs and unit tests.

Backend Developer - CodeHive
Jan 2022 - Jul 2023
- Maintained backend services and databases.

SKILLS
JavaScript, Express, MongoDB, Node.js
""",
    "resume_19.txt": """Manav Bhat | manav.bhat@example.com | New Delhi

WORK EXPERIENCE
Software Developer - EasyDocs
Mar 2021 - Sep 2023

SKILLS
Python, Flask, Git, Linux
""",
    "resume_20.txt": """diya bose
email: diya.bose@example.com

EMPLOYMENT HISTORY
Cloud Support Engineer - NetPulse
01-2022 to 01-2024

SKILLS
Java, SQL, AWS, Azure
""",
}


def generate_resumes():
    for filename, content in RESUMES.items():
        file_path = RESUME_DIR / filename
        file_path.write_text(content, encoding="utf-8")

    print(f"Generated {len(RESUMES)} plain-text resumes in {RESUME_DIR}.")


if __name__ == "__main__":
    generate_resumes()

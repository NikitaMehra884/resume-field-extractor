
from extractor import (
    extract_email,
    extract_name,
    extract_skills,
    extract_experience,
    extract_resume,
)


def test_email_extraction():
    text = "Candidate email: test.person@example.com"
    assert extract_email(text) == "test.person@example.com"


def test_name_extraction():
    text = """
    Aarav Sharma
    aarav.sharma@example.com
    Python Developer
    """
    assert extract_name(text) == "Aarav Sharma"


def test_c_and_cpp_are_distinguished():
    text = "Skills: C++ and Python"
    skills = extract_skills(text)

    assert "C++" in skills
    assert "C" not in skills


def test_multiple_skills():
    text = "Python, Java, SQL and Docker"
    skills = extract_skills(text)

    assert "Python" in skills
    assert "Java" in skills
    assert "SQL" in skills
    assert "Docker" in skills


def test_experience_calculation_multiple_jobs():
    text = """
    WORK EXPERIENCE
    Intern
    Jun 2020 - Jun 2021

    Developer
    Sep 2021 - Sep 2023
    """
    assert extract_experience(text) == 3.0


def test_experience_excludes_education():
    text = """
    WORK EXPERIENCE
    Software Developer
    Jan 2022 - Dec 2023

    EDUCATION
    B.Tech
    Jan 2018 - Dec 2021
    """

    assert extract_experience(text) == 1.92


def test_missing_email_and_fields():
    text = """
    Dev Malhotra
    Bengaluru, India
    """
    result = extract_resume(text)

    assert result["name"] == "Dev Malhotra"
    assert result["email"] is None
    assert result["total_years_experience"] == 0.0
    assert result["skills"] == []


def test_extract_resume_empty_text():
    result = extract_resume("")

    assert result == {
        "name": None,
        "email": None,
        "total_years_experience": 0.0,
        "skills": [],
    }


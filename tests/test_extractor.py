
from extractor import extract_email, extract_skills, extract_experience


def test_email_extraction():
    text = "Candidate email: test.person@example.com"
    assert extract_email(text) == "test.person@example.com"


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

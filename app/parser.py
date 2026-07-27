import re
def extract_details(text):
    #Extract contact information from resume text.

    #Args:text (str): Extracted resume text.

    #Returns:dict: Dictionary containing email, phone number,LinkedIn profile, and GitHub profile.
    #Extract email address
    email_match=re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",text)
    if email_match:
        email = email_match.group()
    else:
        email = None
    #Extract phone number
    phone_match = re.search(
        r"(\+?\d[\d\s\-]{8,}\d)",
        text
    )
    phone = phone_match.group() if phone_match else None
    #Extract Linkedin URL
    linkedin_match = re.search(
        r"https?://(?:www\.)?linkedin\.com/in/[A-Za-z0-9_-]+/?",
        text
    )
    linkedin = linkedin_match.group() if linkedin_match else None

    # Extract GitHub profile
    github_match = re.search(
        r"https?://(?:www\.)?github\.com/[A-Za-z0-9_-]+/?",
        text
    )
    github = github_match.group() if github_match else None

    return {
        "email": email,
        "phone": phone,
        "linkedin": linkedin,
        "github": github
    }
def extract_skills(text):
    skills_database = [
        "Python",
        "SQL",
        "FastAPI",
        "Docker",
        "Git",
        "TensorFlow",
        "PyTorch",
        "Machine Learning",
        "Deep Learning",
        "Pandas",
        "NumPy"
    ]
    found_skills=[]
    for skill in skills_database:
        if skill.lower() in text.lower():
            found_skills.append(skill)
    return found_skills
def extract_summary(text):
    return text[:300]
import re
def extract_details(text):
    email_match=re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",text)
    if email_match:
        email = email_match.group()
    else:
        email = None
    phone_match = re.search(
        r"(\+?\d[\d\s\-]{8,}\d)",
        text
    )
    phone = phone_match.group() if phone_match else None
    linkedin_match = re.search(
        r"https?://(?:www\.)?linkedin\.com/in/[A-Za-z0-9_-]+/?",
        text
    )
    linkedin = linkedin_match.group() if linkedin_match else None

    # GitHub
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

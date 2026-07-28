from app.llm import analyze_resume

resume = """
John Doe

Python
FastAPI
Docker
AWS

Built machine learning projects using Python and FastAPI.
"""

result = analyze_resume(resume)

print(result)
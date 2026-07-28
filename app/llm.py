import os
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)
def analyze_resume(resume_text:str) ->  str:
    prompt = f"""
You are an experienced technical recruiter.

Analyze the following resume.

Provide:

1. A short professional summary.
2. Three strengths.
3. Three weaknesses.
4. Five suggested improvements.

Resume:

{resume_text}
"""
    response=client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )
    return response.choices[0].message.content
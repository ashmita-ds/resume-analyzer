import os
import json
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)
def analyze_resume(resume_text:str) ->  str:
    prompt = f"""
You are an expert technical recruiter.

Analyze the following resume.

Return ONLY valid JSON.

Do not include markdown.

Do not include explanations.

The JSON must follow EXACTLY this format:

{{
    "summary": "...",
    "strengths": [
        "...",
        "...",
        "..."
    ],
    "weaknesses": [
        "...",
        "...",
        "..."
    ],
    "recommendations": [
        "...",
        "...",
        "..."
    ]
}}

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
    content = response.choices[0].message.content
    return json.loads(content)
from pydantic import BaseModel
class AIAnalysis(BaseModel):
    summary:str
    strengths: list[str]
    weaknesses:list[str]
    recommendations: list[str]
class ResumeDetails(BaseModel):
    email: str | None = None
    phone: str | None = None
    linkedin: str | None = None
    github: str | None = None
    skills: list[str] = []
    analysis: AIAnalysis
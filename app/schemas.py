from pydantic import BaseModel
class ResumeDetails(BaseModel):
    email: str | None = None
    phone: str | None = None
    linkedin: str | None = None
    github: str | None = None
    skills: list[str] = []
    summary: str | None = None
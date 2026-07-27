from fastapi import FastAPI
from app.routers import router
app=FastAPI(title="AI Resume Analyzer",
    description="Extract contact information from PDF resumes.",
    version="1.0.0")
app.include_router(router)
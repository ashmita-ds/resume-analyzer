from fastapi import APIRouter, HTTPException
from fastapi import File,UploadFile
from app.services import extract_text
from app.parser import extract_details, extract_skills
from app.schemas import ResumeDetails
from app.llm import analyze_resume
router=APIRouter()
@router.get("/")
def home():
    return {
        "message": "AI Resume-Analyzer API"
    }
@router.get("/health")
def health():
    return {
    "status": "healthy"
}
@router.post("/parse-resume", response_model=ResumeDetails)
def parseresume(file: UploadFile=File(...)):
    """
    Upload a PDF resume and extract contact information.

    Args:
        file (UploadFile): Uploaded PDF resume.

    Returns:
        ResumeDetails: Parsed contact information.
    """
    if file.content_type!="application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )
    try:
        pdf_bytes = file.file.read()

        text = extract_text(pdf_bytes)
        details = extract_details(text)
        skills = extract_skills(text)
        analysis = analyze_resume(text)
        if not text.strip():
            raise HTTPException(
                status_code=400,
                detail="The uploaded PDF contains no readable text."
            )

        return ResumeDetails(**details, skills=skills, analysis=analysis)

    except HTTPException:
        # Re-raise HTTPExceptions unchanged
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing PDF: {str(e)}"
        )
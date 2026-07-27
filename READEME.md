# AI Resume Analyzer

An AI-powered Resume Analyzer built with **FastAPI** that extracts text from PDF resumes and identifies key contact information such as email addresses, phone numbers, LinkedIn profiles, and GitHub profiles.

This project serves as the foundation for a complete AI resume analysis system that will later include skills extraction, experience parsing, education detection, ATS scoring, and job description matching using Large Language Models (LLMs).

---

## Features

Current Features

- Upload PDF resumes
- Extract text using PyMuPDF
- Extract:
  - Email address
  - Phone number
  - LinkedIn profile
  - GitHub profile
- Input validation for uploaded files
- Error handling for invalid or corrupted PDFs
- Pydantic response models
- Interactive Swagger API documentation

---

## Tech Stack

- Python
- FastAPI
- PyMuPDF (fitz)
- Pydantic
- Regular Expressions (Regex)
- Uvicorn

---

## Project Structure

```text
resume-analyzer/
│
├── app/
│   ├── main.py
│   ├── routers.py
│   ├── services.py
│   ├── parser.py
│   ├── schemas.py
│   └── prompts.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/resume-analyzer.git
```

Navigate into the project

```bash
cd resume-analyzer
```

Create a virtual environment

### Windows

```bash
python -m venv .venv
```

Activate it

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the FastAPI server

```bash
uvicorn app.main:app --reload
```

Open the interactive API documentation

```
http://127.0.0.1:8000/docs
```

---

## API Endpoint

### Parse Resume

**POST**

```
/parse-resume
```

Upload a PDF resume and receive structured contact information.

### Example Response

```json
{
    "email": "john.doe@email.com",
    "phone": "+44 7123456789",
    "linkedin": "https://linkedin.com/in/johndoe",
    "github": "https://github.com/johndoe"
}
```

---

## Current Workflow

```
Upload PDF
      │
      ▼
Validate File
      │
      ▼
Extract Text (PyMuPDF)
      │
      ▼
Parse Contact Details (Regex)
      │
      ▼
Validate Response (Pydantic)
      │
      ▼
Return JSON Response
```

---

## Planned Features

This project is under active development.

Upcoming improvements include:

- AI-powered resume parsing using LLMs
- Skills extraction
- Education extraction
- Work experience extraction
- Professional summary generation
- Resume scoring
- ATS compatibility analysis
- Job description matching
- Skill gap analysis
- Resume improvement suggestions

---

## Example Technologies Planned

- OpenAI API / Ollama
- LangChain
- FAISS / ChromaDB
- Sentence Transformers
- Docker
- PostgreSQL

---

## Learning Objectives

This project is being built to strengthen skills in:

- FastAPI
- REST API development
- Backend engineering
- Python
- Data validation with Pydantic
- AI application development
- Resume parsing
- LLM integration
- Git and GitHub workflow

---

## Future Roadmap

- [x] Build FastAPI application
- [x] Upload PDF resumes
- [x] Extract resume text
- [x] Parse contact information
- [x] Add response models
- [ ] Integrate LLM for structured extraction
- [ ] Resume scoring
- [ ] ATS compatibility checker
- [ ] Job description matching
- [ ] Docker deployment

---

## Author

**Ashmita Singh**

MSc Advanced Computing  
Imperial College London

GitHub: https://github.com/ashmita-ds

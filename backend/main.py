# main.py
from fastapi import FastAPI, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware

# Create FastAPI app
app = FastAPI()

# Allow requests from frontend (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root endpoint (test)
@app.get("/")
def read_root():
    return {"message": "AI Career Agent Backend Running!"}

# Endpoint to process resume
@app.post("/process_resume/")
async def process_resume(
    resume: UploadFile,
    job_title: str = Form(...),
    job_description: str = Form(...)
):
    # Simulate resume processing
    updated_resume_text = f"Resume '{resume.filename}' rewritten for job '{job_title}'"
    return {
        "message": "Resume processed successfully!",
        "updated_resume": updated_resume_text
    }

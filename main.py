from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import shutil
from fastapi.responses import FileResponse
from report_generator import generate_report
from database import resume_collection
from datetime import datetime

from pdf_parser import extract_text_from_pdf
from analyzer import analyze_resume
from cloudinary_service import upload_resume
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
)

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    os.makedirs("uploads", exist_ok=True)

    path = f"uploads/{file.filename}"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    cloudinary_result = upload_resume(path)

    resume_url = cloudinary_result["secure_url"]

    text = extract_text_from_pdf(path)

    analysis = analyze_resume(text)

    result = resume_collection.insert_one({
        "filename": file.filename,
        "resume_url": resume_url,
        "resume_text": text,
        **analysis
    })

    return {
        "analysis_id": str(result.inserted_id),
        "filename": file.filename,
        "resume_url": resume_url,
        "text": text,
        "created_at": datetime.utcnow(),
        **analysis
    }
@app.post("/download-report")
async def download_report(file: UploadFile = File(...)):

    path = f"uploads/{file.filename}"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    text = extract_text_from_pdf(path)

    analysis = analyze_resume(text)

    pdf_path = generate_report(
        file.filename.replace(".pdf", ""),
        analysis,
        text
    )

    return FileResponse(
        path=pdf_path,
        media_type="application/pdf",
        filename="Resume_Analysis_Report.pdf"
    )
@app.post("/generate-report")
async def generate_report_api(data: dict):

    pdf_path = generate_report(
        "resume",
        data,
        data.get("text", "")
    )

    return FileResponse(
        pdf_path,
        media_type="application/pdf",
        filename="Resume_Report.pdf"
    )
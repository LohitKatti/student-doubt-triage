from fastapi import FastAPI
from app.schemas import TriageRequest, TriageResponse
from app.service import triage_student_doubt

# Create FastAPI application
app = FastAPI()

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "ok"}

# Student doubt triage endpoint
@app.post("/triage", response_model=TriageResponse)
def triage_doubt(request: TriageRequest):
    return triage_student_doubt(request)

    
from fastapi import FastAPI, HTTPException
from logger import logger
from schemas import TextRequest, SummaryResponse
from services import summarize_text

app = FastAPI(title="AI-Ready REST API")

# Mevcut root ve health endpoint’ler
@app.get("/")
async def root():
    logger.info("Root endpoint called")
    return {"message": "API is running"}

@app.get("/health")
async def health_check():
    logger.info("Health check requested")
    return {"status": "ok"}

# Yeni eklenen değişken ve endpoint’ler
request_count = 0

@app.post("/summarize", response_model=SummaryResponse)
async def summarize(request: TextRequest):
    global request_count
    request_count += 1
    logger.info("Summarize endpoint called")

    if not request.text.strip():
        logger.error("Empty text received")
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    summary = summarize_text(request.text)
    return {"summary": summarize_text(request.text)}

@app.get("/stats")
async def stats():
    return {"total_requests": request_count}

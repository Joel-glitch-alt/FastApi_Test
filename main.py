from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.routes import upload, analyze
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

app = FastAPI(
    title="Image Analysis API",
    description="API for uploading and analyzing skin images",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(upload.router)
app.include_router(analyze.router)

@app.get("/")
async def root():
    return {
        "message": "Image Analysis API",
        "version": "1.0.0",
        "endpoints": {
            "upload": "POST /upload",
            "analyze": "POST /analyze"
        }
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from .api.endpoints import router
from .database import engine
from .models import Base
from .config import settings

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="Medical Hub API",
    description="FastAPI backend for Medical Hub application",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(router, prefix="/api")

# Mount static files for media
if os.path.exists(settings.upload_dir):
    app.mount("/media", StaticFiles(directory=settings.upload_dir), name="media")

@app.get("/")
async def root():
    return {"message": "Medical Hub API is running!"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"} 
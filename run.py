import sys
import os
import uvicorn

# Change to the directory containing run.py
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Add the directory containing run.py to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.config import settings

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )

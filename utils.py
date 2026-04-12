import os
import aiofiles
from fastapi import UploadFile
from datetime import datetime
import uuid
from .config import settings

async def save_upload_file(upload_file: UploadFile, folder: str) -> str:
    """Save uploaded file and return the file path"""
    # Create directory if it doesn't exist
    upload_dir = os.path.join(settings.upload_dir, folder)
    os.makedirs(upload_dir, exist_ok=True)
    
    # Generate unique filename
    file_extension = os.path.splitext(upload_file.filename)[1]
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = os.path.join(upload_dir, unique_filename)
    
    # Save file
    async with aiofiles.open(file_path, 'wb') as out_file:
        content = await upload_file.read()
        await out_file.write(content)
    
    # Return relative path for database storage
    return os.path.join(folder, unique_filename)

def validate_file_size(file_size: int) -> bool:
    """Validate file size"""
    return file_size <= settings.max_file_size

def validate_file_type(filename: str, allowed_extensions: list) -> bool:
    """Validate file type"""
    file_extension = os.path.splitext(filename)[1].lower()
    return file_extension in allowed_extensions 
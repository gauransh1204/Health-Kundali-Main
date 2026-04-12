from pydantic_settings import BaseSettings
from typing import List
import os

class Settings(BaseSettings):
    # Supabase Configuration (optional, not used in core app)
    supabase_url: str = ""
    supabase_key: str = ""
    supabase_service_role_key: str = ""

    # Database Configuration
    database_url: str = "sqlite:///../medical_hub.db"

    # FastAPI Configuration
    secret_key: str = "default_secret_key_change_in_production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # File Upload Configuration
    upload_dir: str = "./media"
    max_file_size: int = 10485760  # 10MB

    # CORS Configuration
    allowed_origins: List[str] = ["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:3001", "http://127.0.0.1:3001", "http://localhost:3002", "http://127.0.0.1:3002"]

    # Server Configuration
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = True
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings() 
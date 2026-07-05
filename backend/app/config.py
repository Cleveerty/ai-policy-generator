from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # OpenAI Configuration
    openai_api_key: str = ""
    
    # Database Configuration
    database_url: str = "sqlite:///./documents.db"
    
    # Application Configuration
    app_name: str = "AI Policy Generator"
    app_version: str = "1.0.0"
    debug: bool = False
    
    # CORS Configuration
    allowed_origins: str = "http://localhost:8000,http://localhost:3000"
    
    # JWT Configuration
    secret_key: str = "your-secret-key-change-this"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()

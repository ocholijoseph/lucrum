"""
Configuration settings for Lucrum application
Enterprise-grade security and performance settings
"""

from pydantic import BaseSettings, validator
from typing import List, Optional
import os

class Settings(BaseSettings):
    # Application
    APP_NAME: str = "Lucrum Financial Statement Generator"
    VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # Security
    SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    JWT_REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # Database
    DATABASE_URL: str
    DATABASE_TEST_URL: Optional[str] = None
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5173"]
    
    @validator("CORS_ORIGINS", pre=True)
    def assemble_cors_origins(cls, v):
        if isinstance(v, str):
            return [i.strip() for i in v.split(",")]
        return v
    
    # File Upload
    MAX_UPLOAD_SIZE_MB: int = 10
    ALLOWED_UPLOAD_EXTENSIONS: List[str] = ["csv", "xlsx", "xls"]
    
    @validator("ALLOWED_UPLOAD_EXTENSIONS", pre=True)
    def assemble_extensions(cls, v):
        if isinstance(v, str):
            return [i.strip() for i in v.split(",")]
        return v
    
    # Performance
    TRIAL_BALANCE_PROCESSING_TIMEOUT_SECONDS: int = 10
    STATEMENT_GENERATION_TIMEOUT_SECONDS: int = 3
    
    # Professional License Verification
    LICENSE_VERIFICATION_API_URL: str
    LICENSE_VERIFICATION_API_KEY: str
    
    # Export Settings
    EXPORT_STORAGE_PATH: str = "./exports"
    EXPORT_URL_EXPIRY_HOURS: int = 24
    
    # Deployment
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    WORKERS: int = 4
    
    class Config:
        env_file = ".env"
        case_sensitive = True

# Global settings instance
settings = Settings()

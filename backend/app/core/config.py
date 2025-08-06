from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # API Configuration
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "User Provisioning System"
    VERSION: str = "1.0.0"
    
    # CORS Configuration
    BACKEND_CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://frontend:3000",
        "http://localhost:8080",
        "http://localhost:8000"
    ]
    
    # Database Configuration
    DATABASE_URL: str = "sqlite:///./provisioning.db"
    
    class Config:
        case_sensitive = True
        env_file = ".env"


settings = Settings() 
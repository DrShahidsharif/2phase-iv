import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings:
    """Application settings loaded from environment variables"""
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./test.db")
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    API_PREFIX: str = "/api"
    PROJECT_NAME: str = "Task Manager API"
    VERSION: str = "1.0.0"
    ALLOWED_HOSTS: list = ["*"]  # In production, restrict this to specific hosts
    SECRET_KEY: str = os.getenv("BETTER_AUTH_SECRET") or os.getenv("JWT_SECRET") or "fallback_secret_key_for_development"
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")

settings = Settings()
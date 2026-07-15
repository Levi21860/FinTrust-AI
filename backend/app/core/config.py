from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import List

class Settings(BaseSettings):
    # App
    APP_NAME: str = "FinTrust AI"
    SECRET_KEY: str = "change_this_in_production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days

    # AI Keys
    OPENAI_API_KEY: str = ""   # Optional — kept for future use
    GEMINI_API_KEY: str = ""

    # Storage paths
    UPLOAD_DIR: str = "./data/uploads"
    CHROMADB_DIR: str = "./data/chromadb"
    DATABASE_URL: str = "sqlite:///./fintrust.db"
    BACKEND_CORS_ORIGINS: str = "http://localhost:5173,http://localhost:3000"

    # RAG config
    CHUNK_SIZE: int = 800
    CHUNK_OVERLAP: int = 150
    RETRIEVAL_K: int = 5
    EMBED_MODEL: str = "gemini-embedding-2"   # Latest Google embedding — 3072 dims
    GEMINI_MODEL: str = "gemini-flash-lite-latest" # Lite model to avoid free-tier quota limits

    class Config:
        env_file = ".env"
        extra = "ignore"

    @property
    def cors_origins(self) -> List[str]:
        return [
            origin.strip()
            for origin in self.BACKEND_CORS_ORIGINS.split(",")
            if origin.strip()
        ]

@lru_cache()
def get_settings() -> Settings:
    return Settings()

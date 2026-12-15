import os
from pathlib import Path
from dotenv import load_dotenv
from pydantic_settings import BaseSettings

# Root directory of the project
BASE_DIR = Path(__file__).resolve().parent.parent.parent
load_dotenv(BASE_DIR / ".env", override=False)

class Settings(BaseSettings):
    PROJECT_NAME: str = "Reso AI - Autonomous Customer Support System"
    VERSION: str = "1.0.0"
    API_PREFIX: str = "/api"
    
    # Gemini API
    GEMINI_API_KEY: str = ""
    LLM_MODEL: str = "gemini-3.6-flash"
    
    # Databases
    MONGODB_URI: str = "mongodb://localhost:27017"
    MONGODB_DB_NAME: str = "reso_ai_db"
    CHROMA_PERSIST_DIRECTORY: str = str(BASE_DIR / "chroma_db")
    
    # RAG Settings
    KNOWLEDGE_BASE_DIR: str = str(BASE_DIR / "knowledge_base")
    TOP_K_RESULTS: int = 4
    
    # Logging
    LOG_LEVEL: str = "INFO"

    # Optional HuggingFace Token
    HF_TOKEN: str = ""

    class Config:
        env_file = str(BASE_DIR / ".env")
        env_file_encoding = "utf-8"
        extra = "ignore"

settings = Settings()
if settings.HF_TOKEN:
    os.environ["HF_TOKEN"] = settings.HF_TOKEN


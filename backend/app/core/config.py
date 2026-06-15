from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # App config
    APP_NAME: str = "ALEX AI Assistant"
    DEBUG: bool = True
    
    # Database (SQLite fallback instead of Postgres)
    DATABASE_URL: str = "sqlite+aiosqlite:///./alex.db"

    # Redis (Fallback to in-memory dictionary since Docker is skipped)
    USE_REDIS: bool = False

    # ChromaDB (Local persistent client instead of Docker HTTP client)
    CHROMA_PERSIST_DIR: str = "./chroma_data"

    # Redis
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379

    # ChromaDB
    CHROMA_HOST: str = "localhost"
    CHROMA_PORT: int = 8000

    # Models
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    PRIMARY_LOCAL_MODEL: str = "qwen"
    
    # API Keys
    OPENAI_API_KEY: str | None = None
    GEMINI_API_KEY: str | None = None

    class Config:
        env_file = ".env"

settings = Settings()

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Core App Settings
    app_name: str = "RAG Chatbot Backend"
    app_version: str = "0.1.0"
    debug: bool = False
    
    # Security Settings
    secret_key: str = "supersecretkey"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # Infrastructure Settings
    database_url: str
    qdrant_url: str
    qdrant_api_key: str
    openai_api_key: str
    anthropic_api_key: str

    class Config:
        env_file = ".env"
        extra = "ignore"  # This prevents crashes if .env has extra variables

settings = Settings()

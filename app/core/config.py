from pydantic import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://postgres:password@db:5432/ai_explorer"
    JWT_SECRET: str = "super-secret"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    MCP_SEARCH_URL: str = "http://duck-duck-go-mcp:8000/search"
    MCP_IMAGE_URL: str = "http://flux-imagegen-mcp:8000/generate"

    class Config:
        env_file = ".env"

settings = Settings()

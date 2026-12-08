from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    SQLALCHEMY_DATABASE_URL: str = "sqlite+aiosqlite:///database.db"
    HOST: str = "localhost"
    PORT: int = 8000
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    JWT_SECRET_KEY: str = "CHANGE-ME-IN-ENVIRONMENT"
    JWT_ALGORITHM: str = "HS256"
    SQL_ECHO: bool = False
    CORS_ORIGINS: str = "http://127.0.0.1:5500, http://localhost:5500"
    ENVIRONMENT: str = "development"
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    
    @property
    def cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]


settings = Settings()
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./dev.db"  # luego cambiaremos a Postgres
    API_V1_PREFIX: str = "/api/v1"
    PROJECT_NAME: str = "Panaderia API"

    class Config:
        env_file = ".env"

settings = Settings()

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    ENV: str = "local"
    PROJECT_NAME: str = "Photowalker API"

    class Config:
        env_file = ".env"

settings = Settings()

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    ENV: str = "local"
    PROJECT_NAME: str = "Photowalker API"

    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "photowalker"
    DB_USER: str = "photowalker"
    DB_PASSWORD: str = "photowalker_dev_password"

    class Config:
        env_file = ".env"

    @property
    def async_database_url(self) -> str:
        return (
            f"postgresql+asyncpg://"
            f"{self.DB_USER}:{self.DB_PASSWORD}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )

settings = Settings()

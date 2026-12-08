from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "My FastAPI App"
    debug: bool = True

    database_url: str
    database_pool_size: int = 5
    max_overflow: int = 10
    pool_pre_ping: bool = True

    secret_key: str

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = "sqlite:///./factoryiq.db"
    demo_user: str = "demo@aerotech.example"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()

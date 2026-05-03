from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    GROQ_API_KEY: str = ""
    GROQ_MODEL: str = "meta-llama/llama-4-scout-17b-16e-instruct"
    DATABASE_URL: str = "sqlite:///./salesbot.db"

    class Config:
        env_file = ".env"


settings = Settings()

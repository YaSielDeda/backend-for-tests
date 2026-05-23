import os

class Settings:
    APP_NAME: str = "AWS FastAPI Service"
    ENV: str = os.getenv("ENV", "dev")

settings = Settings()
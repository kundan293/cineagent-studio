import os
from pydantic import BaseModel

class Config(BaseModel):
    APP_NAME: str = "CineAgent Studio"
    VERSION: str = "1.0.0"
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    DEFAULT_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    OFFLINE_MODE: bool = False

config = Config()
if not config.GEMINI_API_KEY:
    config.OFFLINE_MODE = True

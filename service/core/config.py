from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal

class Settings(BaseSettings):
    """
    Application Configuration
    """
    PROJECT_NAME: str = "IntentHub Service"
    DEBUG: bool = False
    
    # Logging
    LOG_LEVEL: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    LOG_DIR: str = "logs"
    LOG_RETENTION: str = "30 days"
    LOG_ROTATION: str = "10 MB"

    # Model
    DASHSCOPE_API_KEY: str = Field(..., description="Dashscope API Key")
    MODEL_ID: str = Field("qwen3-8b-ft-202601281959-5f81-intent", description="Model ID for Dashscope")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding='utf-8',
        extra="ignore",
        case_sensitive=True
    )

settings = Settings()

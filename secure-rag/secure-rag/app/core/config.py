from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    # -------------------------
    # MinIO
    # -------------------------
    MINIO_ENDPOINT: str = Field(default="minio:9000")
    MINIO_ACCESS_KEY: str = Field(default="minioadmin")
    MINIO_SECRET_KEY: str = Field(default="minioadmin")
    MINIO_BUCKET: str = Field(default="documents")

    # -------------------------
    # LLM
    # -------------------------
    LLM_PROVIDER: str = Field(default="vllm")
    VLLM_BASE_URL: str = Field(default="http://vllm:8001/v1")
    LLM_MODEL: str = Field(default="mistral")

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()

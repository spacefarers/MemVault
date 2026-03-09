from __future__ import annotations

from pathlib import Path
from typing import Literal

from pydantic import BaseSettings, Field


class Settings(BaseSettings):
    env: Literal["development", "production", "test"] = Field(
        default="development", alias="MEMVAULT_ENV"
    )

    data_dir: Path = Field(default=Path("./data"), alias="MEMVAULT_DATA_DIR")
    db_path: Path = Field(
        default=Path("./data/state/memvault.db"), alias="MEMVAULT_DB_PATH"
    )

    llm_api_base: str = Field(
        default="http://localhost:8001/v1", alias="MEMVAULT_LLM_API_BASE"
    )
    llm_api_key: str = Field(default="changeme", alias="MEMVAULT_LLM_API_KEY")
    llm_model: str = Field(
        default="qwen3.5-9b-instruct", alias="MEMVAULT_LLM_MODEL"
    )

    embedding_api_base: str = Field(
        default="http://localhost:8001/v1", alias="MEMVAULT_EMBEDDING_API_BASE"
    )
    embedding_api_key: str = Field(
        default="changeme", alias="MEMVAULT_EMBEDDING_API_KEY"
    )
    embedding_model: str = Field(
        default="text-embedding-3-small", alias="MEMVAULT_EMBEDDING_MODEL"
    )

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


_settings: Settings | None = None


def get_settings() -> Settings:
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings


def ensure_data_subdirs() -> None:
    s = get_settings()
    for sub in ("inbox", "managed", "parsed", "thumbs", "index", "state"):
        (s.data_dir / sub).mkdir(parents=True, exist_ok=True)


"""Configuration management for Scam Shield."""

import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
_ENV_PATH = _PROJECT_ROOT / ".env"


@dataclass(frozen=True)
class AppConfig:
    """Application configuration loaded from environment variables."""

    gemini_api_key: str
    gemini_model: str = "gemini-3.5-flash-lite"
    max_text_length: int = 5000
    max_image_size_mb: int = 10
    max_image_dimension: int = 1600

    @property
    def has_api_key(self) -> bool:
        """Return True if a non-placeholder Gemini API key is configured."""
        key = (self.gemini_api_key or "").strip()
        return bool(key) and key != "your_gemini_api_key_here"


def _read_secret(name: str, default: str = "") -> str:
    """Read a config value from environment variables, falling back to Streamlit secrets."""
    val = os.getenv(name, "").strip()
    if val:
        return val
    try:
        import streamlit as st

        secret_val = st.secrets.get(name, "")
        if secret_val:
            return str(secret_val).strip()
    except Exception:
        pass
    return default


def get_config() -> AppConfig:
    """Load and return the application configuration."""
    load_dotenv(dotenv_path=_ENV_PATH, override=True)
    return AppConfig(
        gemini_api_key=_read_secret("GEMINI_API_KEY", ""),
        gemini_model=_read_secret("GEMINI_MODEL", "gemini-3.5-flash-lite") or "gemini-3.5-flash-lite",
    )

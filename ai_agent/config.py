"""Runtime configuration for the inventory AI agent."""

from __future__ import annotations

import os
from dataclasses import dataclass


DEFAULT_BEDROCK_MODEL_ID = "amazon.nova-lite-v1:0"
RENDER_API_BASE_URL = "https://inventory-api-qvhj.onrender.com"
LOCAL_API_BASE_URL = "http://127.0.0.1:5000"


def get_default_api_base_url() -> str:
    configured_url = os.getenv("INVENTORY_API_BASE_URL")
    is_render = bool(
        os.getenv("RENDER")
        or os.getenv("RENDER_SERVICE_NAME")
        or os.getenv("RENDER_EXTERNAL_URL")
    )

    if is_render:
        if configured_url and "localhost" not in configured_url and "127.0.0.1" not in configured_url:
            return configured_url
        return RENDER_API_BASE_URL

    if configured_url:
        return configured_url

    return LOCAL_API_BASE_URL


@dataclass(frozen=True)
class Settings:
    """Application settings loaded from environment variables."""

    api_base_url: str = get_default_api_base_url()
    api_timeout_seconds: float = float(os.getenv("INVENTORY_API_TIMEOUT_SECONDS", "10"))

    aws_region: str = os.getenv("AWS_REGION", os.getenv("AWS_DEFAULT_REGION", "us-east-1"))
    bedrock_model_id: str = os.getenv("BEDROCK_MODEL_ID", DEFAULT_BEDROCK_MODEL_ID)
    bedrock_temperature: float = float(os.getenv("BEDROCK_TEMPERATURE", "0.2"))


settings = Settings()

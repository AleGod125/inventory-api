"""Runtime configuration for the inventory AI agent."""

from __future__ import annotations

import os
from dataclasses import dataclass


DEFAULT_BEDROCK_MODEL_ID = "amazon.nova-lite-v1:0"


@dataclass(frozen=True)
class Settings:
    """Application settings loaded from environment variables."""

    api_base_url: str = os.getenv("INVENTORY_API_BASE_URL", "https://inventory-api-qvhj.onrender.com")
    api_timeout_seconds: float = float(os.getenv("INVENTORY_API_TIMEOUT_SECONDS", "10"))

    aws_region: str = os.getenv("AWS_REGION", os.getenv("AWS_DEFAULT_REGION", "us-east-1"))
    bedrock_model_id: str = os.getenv("BEDROCK_MODEL_ID", DEFAULT_BEDROCK_MODEL_ID)
    bedrock_temperature: float = float(os.getenv("BEDROCK_TEMPERATURE", "0.2"))


settings = Settings()

"""Reusable HTTP client for the existing Flask inventory API."""

from __future__ import annotations

from typing import Any

import requests

from ai_agent.config import settings


class InventoryApiError(RuntimeError):
    """Raised when the Flask inventory API cannot satisfy a request."""


class InventoryApiClient:
    """Small wrapper around requests for the inventory Flask API."""

    def __init__(
        self,
        base_url: str = settings.api_base_url,
        timeout_seconds: float = settings.api_timeout_seconds,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout_seconds = timeout_seconds

    def get(self, path: str) -> Any:
        """Perform a GET request and return the decoded JSON payload."""

        normalized_path = path if path.startswith("/") else f"/{path}"
        url = f"{self.base_url}{normalized_path}"

        try:
            response = requests.get(url, timeout=self.timeout_seconds)
            response.raise_for_status()
        except requests.RequestException as exc:
            raise InventoryApiError(f"Error calling inventory API at {url}: {exc}") from exc

        try:
            payload = response.json()
        except ValueError as exc:
            raise InventoryApiError(f"Inventory API returned non-JSON data at {url}") from exc

        return payload


api_client = InventoryApiClient()

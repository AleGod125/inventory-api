from __future__ import annotations

from typing import Any

from flask import Request


class AppError(Exception):
    def __init__(self, message: str, status_code: int = 400, details: Any = None):
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.details = details or {}


def ensure_not_blank(value: str | None, field_name: str) -> None:
    if value is None or not str(value).strip():
        raise AppError(f"{field_name} is required", 400)


def require_json_fields(request: Request, required_fields: list[str]) -> dict[str, Any]:
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        raise AppError("Request body must be a valid JSON object", 400)

    missing_fields = [
        field
        for field in required_fields
        if field not in payload or payload[field] is None or str(payload[field]).strip() == ""
    ]

    if missing_fields:
        raise AppError(
            "Missing required fields",
            400,
            {"missing_fields": missing_fields},
        )

    return payload

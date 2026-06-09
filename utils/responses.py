from __future__ import annotations

from typing import Any

from flask import jsonify


def json_response(
    data: Any = None,
    message: str = "Operation completed",
    status_code: int = 200,
):
    return jsonify(
        {"success": True, "data": data if data is not None else {}, "message": message}
    ), status_code


def error_response(message: str, status_code: int = 400, details: Any = None):
    return jsonify({"success": False, "data": details or {}, "message": message}), status_code

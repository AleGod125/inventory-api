from __future__ import annotations

import sys
from concurrent.futures import ThreadPoolExecutor, TimeoutError
from pathlib import Path
from typing import Any

from utils.validators import AppError, ensure_not_blank


class ChatService:
    AGENT_TIMEOUT_SECONDS = 60

    def __init__(self) -> None:
        self.agent_project_path = Path(__file__).resolve().parents[2] / "agnteIA"

    def send_message(self, message: str) -> str:
        if not isinstance(message, str):
            raise AppError("message must be a text value", 400)

        ensure_not_blank(message, "message")
        executor = ThreadPoolExecutor(max_workers=1)
        future = executor.submit(self._run_agent, message.strip())

        try:
            return self._to_plain_text(future.result(timeout=self.AGENT_TIMEOUT_SECONDS))
        except TimeoutError as exc:
            future.cancel()
            raise AppError("AI agent timeout", 504) from exc
        except AppError:
            raise
        except Exception as exc:
            raise self._map_agent_error(exc) from exc
        finally:
            executor.shutdown(wait=False, cancel_futures=True)

    def _run_agent(self, message: str) -> Any:
        self._ensure_agent_project_on_path()

        try:
            from ai_agent.main import ask_agent
        except ImportError as exc:
            raise AppError(
                "AI agent dependencies are not installed or agnteIA is not importable",
                500,
            ) from exc

        return ask_agent(message)

    def _ensure_agent_project_on_path(self) -> None:
        if not self.agent_project_path.exists():
            raise AppError("AI agent project agnteIA was not found", 500)

        agent_path = str(self.agent_project_path)
        if agent_path not in sys.path:
            sys.path.insert(0, agent_path)

    def _to_plain_text(self, agent_response: Any) -> str:
        if agent_response is None:
            return ""

        if isinstance(agent_response, str):
            return agent_response.strip()

        message = getattr(agent_response, "message", None)
        if message is not None:
            return str(message).strip()

        return str(agent_response).strip()

    def _map_agent_error(self, exc: Exception) -> AppError:
        error_name = exc.__class__.__name__.lower()
        error_module = exc.__class__.__module__.lower()
        error_message = str(exc)
        normalized_message = error_message.lower()

        if "inventoryapierror" in error_name or "inventory api" in normalized_message:
            return AppError("AI agent tool error", 502, {"error": error_message})

        if (
            "bedrock" in error_module
            or "botocore" in error_module
            or "bedrock" in normalized_message
        ):
            return AppError("Bedrock agent error", 502, {"error": error_message})

        if "timeout" in error_name or "timed out" in normalized_message:
            return AppError("AI agent timeout", 504, {"error": error_message})

        return AppError("Unexpected AI agent error", 500, {"error": error_message})

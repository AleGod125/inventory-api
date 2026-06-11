"""Reusable agent service optimized for Flask and REST API usage."""

from __future__ import annotations

import logging
import re
import time
from threading import Lock
from typing import Any

from botocore.exceptions import BotoCoreError, ClientError, ConnectTimeoutError, ReadTimeoutError

from ai_agent.agent import create_agent
from ai_agent.services.api_client import InventoryApiError

logger = logging.getLogger(__name__)

_agent_instance: Any | None = None
_agent_lock = Lock()
_THINKING_PATTERN = re.compile(r"<thinking>.*?</thinking>", flags=re.DOTALL | re.IGNORECASE)
_RESPONSE_TAG_PATTERN = re.compile(r"</?response>", flags=re.IGNORECASE)


def get_agent() -> Any:
    """Return a singleton Strands agent instance."""

    global _agent_instance
    if _agent_instance is None:
        with _agent_lock:
            if _agent_instance is None:
                logger.info("initializing_inventory_agent")
                _agent_instance = create_agent()
    return _agent_instance


def _content_to_text(content: Any) -> str:
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        return " ".join(filter(None, (_content_to_text(item) for item in content))).strip()

    if isinstance(content, dict):
        if isinstance(content.get("text"), str):
            return content["text"]
        for key in ("content", "message", "output"):
            if key in content:
                text = _content_to_text(content[key])
                if text:
                    return text

    return ""


def response_to_text(response: Any) -> str:
    """Convert a Strands response object to plain assistant text."""

    if response is None:
        return ""

    if isinstance(response, str):
        return _sanitize_text(response)

    for attr_name in ("message", "content", "output"):
        attr_value = getattr(response, attr_name, None)
        text = _content_to_text(attr_value)
        if text:
            return _sanitize_text(text)

    if isinstance(response, dict):
        text = _content_to_text(response)
        if text:
            return _sanitize_text(text)

    return _sanitize_text(str(response))


def _sanitize_text(text: str) -> str:
    cleaned = _THINKING_PATTERN.sub("", text)
    cleaned = _RESPONSE_TAG_PATTERN.sub("", cleaned)
    return cleaned.strip()


class AgentService:
    """Facade used by Flask to ask the inventory assistant a question."""

    def ask(self, message: str) -> str:
        """Ask the agent and always return plain text."""

        started_at = time.perf_counter()

        if not isinstance(message, str) or not message.strip():
            logger.warning("invalid_prompt")
            return "No pude procesar la solicitud porque el mensaje esta vacio."

        prompt = message.strip()
        logger.info("agent_prompt_received", extra={"prompt": prompt})

        try:
            response = get_agent()(prompt)
            text = response_to_text(response)
            elapsed_ms = round((time.perf_counter() - started_at) * 1000, 2)
            logger.info(
                "agent_response_completed",
                extra={"elapsed_ms": elapsed_ms},
            )
            return text or "No recibi una respuesta textual del agente."
        except InventoryApiError as exc:
            elapsed_ms = round((time.perf_counter() - started_at) * 1000, 2)
            logger.exception("agent_tool_failure", extra={"elapsed_ms": elapsed_ms})
            return f"No pude consultar la API de inventario: {exc}"
        except (ConnectTimeoutError, ReadTimeoutError, TimeoutError) as exc:
            elapsed_ms = round((time.perf_counter() - started_at) * 1000, 2)
            logger.exception("agent_timeout", extra={"elapsed_ms": elapsed_ms})
            return f"La solicitud al agente excedio el tiempo de espera: {exc}"
        except ClientError as exc:
            elapsed_ms = round((time.perf_counter() - started_at) * 1000, 2)
            logger.exception("bedrock_client_error", extra={"elapsed_ms": elapsed_ms})
            code = exc.response.get("Error", {}).get("Code", "ClientError")
            return f"Amazon Bedrock no pudo procesar la solicitud ({code})."
        except BotoCoreError as exc:
            elapsed_ms = round((time.perf_counter() - started_at) * 1000, 2)
            logger.exception("bedrock_unavailable", extra={"elapsed_ms": elapsed_ms})
            return f"Amazon Bedrock no esta disponible en este momento: {exc}"
        except Exception as exc:  # noqa: BLE001 - REST boundary must never leak internals.
            elapsed_ms = round((time.perf_counter() - started_at) * 1000, 2)
            logger.exception("agent_unexpected_error", extra={"elapsed_ms": elapsed_ms})
            return f"Ocurrio un error inesperado al procesar la solicitud: {exc}"


agent_service = AgentService()

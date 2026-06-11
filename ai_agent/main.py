"""AgentCore and minimal CLI entry point for the inventory AI agent."""

from __future__ import annotations

import argparse
from typing import Any

from ai_agent.services.agent_service import agent_service

try:
    from bedrock_agentcore import BedrockAgentCoreApp
except ImportError:  # pragma: no cover - dependency is provided in AgentCore runtime.
    BedrockAgentCoreApp = None  # type: ignore[assignment]


app = BedrockAgentCoreApp() if BedrockAgentCoreApp is not None else None


def ask_agent(query: str) -> str:
    """Run a single user query through the reusable agent service."""

    return agent_service.ask(query)


if app is not None:

    @app.entrypoint
    def invoke(payload: dict[str, Any]) -> dict[str, str]:
        """Amazon Bedrock AgentCore Runtime entrypoint."""

        user_message = (
            payload.get("prompt")
            or payload.get("query")
            or payload.get("message")
            or "Resume el estado actual del inventario."
        )
        return {"result": ask_agent(str(user_message))}


def run_query(query: str) -> None:
    """Run one query and print the assistant response."""

    print(ask_agent(query))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Agente administrativo de inventario y facturacion.",
    )
    parser.add_argument(
        "query",
        nargs="?",
        help="Pregunta para el agente.",
    )
    parser.add_argument(
        "--serve-agentcore",
        action="store_true",
        help="Levanta el servidor local compatible con Bedrock AgentCore.",
    )
    args = parser.parse_args()
    if not args.serve_agentcore and not args.query:
        parser.error("debes enviar una pregunta o usar --serve-agentcore")
    return args


def main() -> None:
    args = parse_args()

    if args.serve_agentcore:
        if app is None:
            raise RuntimeError(
                "bedrock-agentcore no esta instalado. Ejecuta: pip install -r requirements.txt"
            )
        app.run()
        return

    run_query(args.query)


if __name__ == "__main__":
    main()

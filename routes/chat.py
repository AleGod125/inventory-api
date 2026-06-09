from __future__ import annotations

from flask import Blueprint, jsonify, request

from services.chat_service import ChatService
from utils.validators import require_json_fields

chat_bp = Blueprint("chat", __name__)
chat_service = ChatService()


@chat_bp.post("/chat")
def chat():
    """POST /chat - Send a natural-language message to the existing Bedrock agent."""
    payload = require_json_fields(request, ["message"])
    response = chat_service.send_message(payload["message"])
    return jsonify({"response": response})

"""Strands Agent configuration backed by Amazon Bedrock."""

from __future__ import annotations

from strands import Agent
from strands.models import BedrockModel

from ai_agent.config import settings
from ai_agent.prompts.system_prompt import SYSTEM_PROMPT
from ai_agent.tools import TOOLS


def create_agent() -> Agent:
    """Create the inventory assistant with Bedrock and registered tools."""

    bedrock_model = BedrockModel(
        model_id=settings.bedrock_model_id,
        region_name=settings.aws_region,
        temperature=settings.bedrock_temperature,
    )

    return Agent(
        model=bedrock_model,
        system_prompt=SYSTEM_PROMPT,
        tools=TOOLS,
        callback_handler=None,
    )

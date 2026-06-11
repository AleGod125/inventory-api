"""Strands tools for revenue and category statistics."""

from __future__ import annotations

import logging
from typing import Any

from strands import tool

from ai_agent.services.api_client import api_client

logger = logging.getLogger(__name__)


@tool
def get_category_stats() -> Any:
    """Return revenue and inventory statistics grouped by category."""

    logger.info("agent_tool_used", extra={"tool": "get_category_stats"})
    return api_client.get("/stats/categories")


@tool
def get_total_revenue() -> Any:
    """Return the total revenue statistic for the business."""

    logger.info("agent_tool_used", extra={"tool": "get_total_revenue"})
    return api_client.get("/stats/revenue")

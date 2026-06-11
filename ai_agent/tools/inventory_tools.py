"""Strands tools for inventory-related API operations."""

from __future__ import annotations

import logging
from typing import Any
from urllib.parse import quote

from strands import tool

from ai_agent.services.api_client import api_client

logger = logging.getLogger(__name__)


@tool
def get_inventory() -> Any:
    """Return the complete current inventory from the Flask API."""

    logger.info("agent_tool_used", extra={"tool": "get_inventory"})
    return api_client.get("/inventory")


@tool
def get_product(product_id: str) -> Any:
    """Return one product by its product_id from the Flask API."""

    logger.info("agent_tool_used", extra={"tool": "get_product", "product_id": product_id})
    return api_client.get(f"/inventory/{quote(str(product_id), safe='')}")


@tool
def get_low_stock() -> Any:
    """Return products currently classified as low stock."""

    logger.info("agent_tool_used", extra={"tool": "get_low_stock"})
    return api_client.get("/inventory/low-stock")


@tool
def get_top_revenue() -> Any:
    """Return products ordered by highest revenue."""

    logger.info("agent_tool_used", extra={"tool": "get_top_revenue"})
    return api_client.get("/inventory/top-revenue")


@tool
def get_inventory_by_category(category: str) -> Any:
    """Return inventory products filtered by category."""

    logger.info("agent_tool_used", extra={"tool": "get_inventory_by_category", "category": category})
    return api_client.get(f"/inventory/category/{quote(str(category), safe='')}")

"""Tool registration helpers for the inventory AI agent."""

from ai_agent.tools.inventory_tools import (
    get_inventory_by_category,
    get_inventory,
    get_low_stock,
    get_product,
    get_top_revenue,
)
from ai_agent.tools.stats_tools import get_category_stats, get_total_revenue

TOOLS = [
    get_inventory,
    get_product,
    get_low_stock,
    get_top_revenue,
    get_inventory_by_category,
    get_category_stats,
    get_total_revenue,
]

__all__ = [
    "TOOLS",
    "get_inventory",
    "get_product",
    "get_low_stock",
    "get_top_revenue",
    "get_inventory_by_category",
    "get_category_stats",
    "get_total_revenue",
]

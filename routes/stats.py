from __future__ import annotations

from flask import Blueprint

from services.stats_service import StatsService
from utils.responses import json_response

stats_bp = Blueprint("stats", __name__, url_prefix="/stats")
stats_service = StatsService()


@stats_bp.get("/revenue")
def get_revenue():
    """GET /stats/revenue - Return total revenue from Store_inventory."""
    return json_response(stats_service.get_total_revenue())


@stats_bp.get("/categories")
def get_categories():
    """GET /stats/categories - Return aggregated statistics by category."""
    return json_response(stats_service.get_categories_stats())

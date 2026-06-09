from __future__ import annotations

from flask import Blueprint

from services.inventory_service import InventoryService
from utils.responses import json_response

inventory_bp = Blueprint("inventory", __name__, url_prefix="/inventory")
inventory_service = InventoryService()


@inventory_bp.get("")
def get_inventory():
    """GET /inventory - Return all inventory products."""
    return json_response(inventory_service.get_all_products())


@inventory_bp.get("/low-stock")
def get_low_stock_products():
    """GET /inventory/low-stock - Return products below the stock threshold."""
    return json_response(inventory_service.get_low_stock_products())


@inventory_bp.get("/top-revenue")
def get_top_revenue_product():
    """GET /inventory/top-revenue - Return products ordered by highest revenue."""
    return json_response(inventory_service.get_top_revenue_products())


@inventory_bp.get("/category/<category>")
def get_products_by_category(category: str):
    """GET /inventory/category/<category> - Return products filtered by category."""
    return json_response(inventory_service.get_products_by_category(category))


@inventory_bp.get("/<product_id>")
def get_product(product_id: str):
    """GET /inventory/<product_id> - Return one product by id."""
    return json_response(inventory_service.get_product_by_id(product_id))

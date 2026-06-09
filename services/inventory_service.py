from __future__ import annotations

from typing import Any

from config import Config, get_supabase_client
from models.inventory import InventoryProduct
from utils.validators import AppError, ensure_not_blank


class InventoryService:
    def __init__(self):
        self.client = get_supabase_client()
        self.table_name = Config.STORE_INVENTORY_TABLE

    def get_all_products(self) -> list[dict[str, Any]]:
        records = self._select_inventory()
        return [InventoryProduct.from_record(record).to_dict() for record in records]

    def get_product_by_id(self, product_id: str) -> dict[str, Any]:
        ensure_not_blank(product_id, "product_id")
        response = (
            self.client.table(self.table_name)
            .select("*")
            .eq("product_id", product_id)
            .limit(1)
            .execute()
        )
        records = response.data or []
        if not records:
            raise AppError("Product not found", 404)
        return InventoryProduct.from_record(records[0]).to_dict()

    def get_low_stock_products(self) -> list[dict[str, Any]]:
        products = self.get_all_products()
        return [
            product
            for product in products
            if product["inventory_level"] <= Config.LOW_STOCK_THRESHOLD
        ]

    def get_products_by_category(self, category: str) -> list[dict[str, Any]]:
        ensure_not_blank(category, "category")
        response = (
            self.client.table(self.table_name)
            .select("*")
            .ilike("category", category)
            .execute()
        )
        return [
            InventoryProduct.from_record(record).to_dict()
            for record in (response.data or [])
        ]

    def get_top_revenue_product(self) -> dict[str, Any]:
        products = self.get_all_products()
        if not products:
            return {}
        return max(products, key=lambda product: product["revenue"])

    def get_top_revenue_products(self, limit: int = 10) -> list[dict[str, Any]]:
        products = self.get_all_products()
        return sorted(products, key=lambda product: product["revenue"], reverse=True)[:limit]

    def _select_inventory(self) -> list[dict[str, Any]]:
        response = self.client.table(self.table_name).select("*").execute()
        return response.data or []

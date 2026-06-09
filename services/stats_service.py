from __future__ import annotations

from collections import defaultdict
from typing import Any

from services.inventory_service import InventoryService


class StatsService:
    def __init__(self):
        self.inventory_service = InventoryService()

    def get_total_revenue(self) -> dict[str, Any]:
        records = self.inventory_service.get_all_products()
        total_revenue = sum(record["revenue"] for record in records)
        return {"revenue": round(total_revenue, 2)}

    def get_categories_stats(self) -> list[dict[str, Any]]:
        grouped: dict[str, dict[str, Any]] = defaultdict(
            lambda: {
                "category": "",
                "revenue": 0.0,
                "inventory_level": 0,
                "units_sold": 0,
                "units_ordered": 0,
            }
        )

        for record in self.inventory_service.get_all_products():
            category = record["category"]
            grouped[category]["category"] = category
            grouped[category]["revenue"] += record["revenue"]
            grouped[category]["inventory_level"] += record["inventory_level"]
            grouped[category]["units_sold"] += record["units_sold"]
            grouped[category]["units_ordered"] += record["units_ordered"]

        return sorted(grouped.values(), key=lambda item: item["revenue"], reverse=True)

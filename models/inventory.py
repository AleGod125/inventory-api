from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass
class InventoryProduct:
    revenue: float
    product_id: str
    category: str
    inventory_level: int
    units_sold: int
    units_ordered: int
    price: float
    discount: float

    @classmethod
    def from_record(cls, record: dict[str, Any]) -> "InventoryProduct":
        return cls(
            revenue=float(record.get("revenue") or 0),
            product_id=str(record.get("product_id") or ""),
            category=str(record.get("category") or ""),
            inventory_level=int(record.get("inventory_level") or 0),
            units_sold=int(record.get("units_sold") or 0),
            units_ordered=int(record.get("units_ordered") or 0),
            price=float(record.get("price") or 0),
            discount=float(record.get("discount") or 0),
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

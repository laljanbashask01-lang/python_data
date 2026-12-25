"""
order_manager.py — Order Storage & Management
=============================================
Creates and tracks orders. Uses JSON file for persistence.
For production, replace with PostgreSQL/MySQL.
"""

import json
import os
from datetime import datetime
from typing import Optional, Dict, Any

from shop_data import PRODUCTS

ORDERS_FILE = "orders.json"


class OrderManager:
    def __init__(self):
        self._orders: Dict[str, Any] = {}
        self._counter = 0
        self._load()

    def _load(self):
        if os.path.exists(ORDERS_FILE):
            try:
                with open(ORDERS_FILE, "r") as f:
                    data = json.load(f)
                    self._orders = data.get("orders", {})
                    self._counter = data.get("counter", 0)
            except Exception:
                self._orders = {}
                self._counter = 0

    def _save(self):
        with open(ORDERS_FILE, "w") as f:
            json.dump({"orders": self._orders, "counter": self._counter}, f, indent=2)

    def create(self, phone: str, cart: dict, address: str, total: int) -> str:
        self._counter += 1
        order_id = f"ORD-{self._counter:04d}"

        items = []
        for pid, qty in cart.items():
            if pid in PRODUCTS:
                p = PRODUCTS[pid]
                items.append({
                    "product_id": pid,
                    "name": p["name"],
                    "price": p["price"],
                    "qty": qty,
                    "subtotal": p["price"] * qty,
                })

        self._orders[order_id] = {
            "order_id": order_id,
            "phone": phone,
            "items": items,
            "address": address,
            "total": total,
            "status": "pending",
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
        }
        self._save()
        return order_id

    def get(self, order_id: str) -> Optional[Dict[str, Any]]:
        return self._orders.get(order_id.upper())

    def update_status(self, order_id: str, status: str):
        if order_id in self._orders:
            self._orders[order_id]["status"] = status
            self._orders[order_id]["updated_at"] = datetime.now().isoformat()
            self._save()

    def all_orders(self) -> Dict[str, Any]:
        return self._orders

    def orders_by_status(self, status: str) -> list:
        return [o for o in self._orders.values() if o["status"] == status]

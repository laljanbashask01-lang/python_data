"""
admin.py — Owner Dashboard Routes
===================================
Simple API endpoints for the shop owner to:
- View all orders
- Update order status
- See today's revenue
"""

from fastapi import APIRouter, HTTPException
from typing import Optional
from datetime import datetime, date

router = APIRouter(prefix="/admin", tags=["Admin"])


def setup_admin(app, orders):
    """Attach admin routes to the FastAPI app."""

    @app.get("/admin/orders")
    def list_orders(status: Optional[str] = None, date_filter: Optional[str] = None):
        """List all orders, optionally filtered by status or date."""
        all_orders = list(orders.all_orders().values())

        if status:
            all_orders = [o for o in all_orders if o["status"] == status]

        if date_filter:
            all_orders = [o for o in all_orders if o["created_at"].startswith(date_filter)]

        # Sort newest first
        all_orders.sort(key=lambda x: x["created_at"], reverse=True)
        return {"total": len(all_orders), "orders": all_orders}

    @app.get("/admin/orders/{order_id}")
    def get_order(order_id: str):
        """Get a single order by ID."""
        order = orders.get(order_id)
        if not order:
            raise HTTPException(status_code=404, detail="Order not found")
        return order

    @app.post("/admin/orders/{order_id}/status")
    def update_order_status(order_id: str, status: str):
        """
        Update order status.
        Valid: pending → paid → preparing → shipped → delivered
        """
        valid_statuses = ["pending", "paid", "preparing", "shipped", "delivered", "cancelled"]
        if status not in valid_statuses:
            raise HTTPException(status_code=400, detail=f"Invalid status. Use: {valid_statuses}")
        order = orders.get(order_id)
        if not order:
            raise HTTPException(status_code=404, detail="Order not found")
        orders.update_status(order_id, status)
        return {"message": f"Order {order_id} updated to '{status}'"}

    @app.get("/admin/dashboard")
    def dashboard():
        """Quick stats for the owner."""
        all_orders = list(orders.all_orders().values())
        today = date.today().isoformat()
        today_orders = [o for o in all_orders if o["created_at"].startswith(today)]

        total_revenue = sum(o["total"] for o in all_orders if o["status"] != "cancelled")
        today_revenue = sum(o["total"] for o in today_orders if o["status"] != "cancelled")

        status_counts = {}
        for o in all_orders:
            status_counts[o["status"]] = status_counts.get(o["status"], 0) + 1

        return {
            "today": {
                "orders": len(today_orders),
                "revenue": today_revenue,
            },
            "all_time": {
                "orders": len(all_orders),
                "revenue": total_revenue,
            },
            "by_status": status_counts,
        }

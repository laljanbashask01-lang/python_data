"""
WhatsApp Shop Bot - Main Application
=====================================
A complete WhatsApp ordering system for small businesses.
Customers browse, order, pay — owner gets notified automatically.
"""

from fastapi import FastAPI, Request, Form
from fastapi.responses import PlainTextResponse
from twilio.twiml.messaging_response import MessagingResponse
from dotenv import load_dotenv
import os
import json

from shop_data import SHOP_CONFIG, PRODUCTS
from session_manager import SessionManager
from order_manager import OrderManager
from payment import create_payment_link
from notifier import notify_owner

load_dotenv()

app = FastAPI(title="WhatsApp Shop Bot")
sessions = SessionManager()
orders = OrderManager()

# ─── Bot Logic ────────────────────────────────────────────────────────────────

def handle_message(phone: str, message: str) -> str:
    msg = message.strip().lower()
    session = sessions.get(phone)
    state = session.get("state", "start")

    # ── GREET / RESTART ───────────────────────────────────────────────────────
    if msg in ["hi", "hello", "start", "menu", "hlo", "hey"]:
        sessions.reset(phone)
        return (
            f"👋 Welcome to *{SHOP_CONFIG['name']}*!\n\n"
            f"📍 {SHOP_CONFIG['address']}\n"
            f"📞 {SHOP_CONFIG['phone']}\n\n"
            "Please reply with a number:\n\n"
            "1️⃣  Browse Products\n"
            "2️⃣  View My Cart\n"
            "3️⃣  Track My Order\n\n"
            "_Type_ *menu* _anytime to restart._"
        )

    # ── MAIN MENU ─────────────────────────────────────────────────────────────
    if state == "start":
        if msg == "1":
            sessions.set(phone, {"state": "browsing", "cart": {}, "page": 0})
            return build_product_list(0)
        elif msg == "2":
            cart = session.get("cart", {})
            return show_cart(cart) if cart else "🛒 Your cart is empty.\n\nType *menu* to start shopping."
        elif msg == "3":
            sessions.set(phone, {"state": "tracking"})
            return "🔍 Please enter your *Order ID* (e.g. ORD-001):"
        else:
            return "❓ Please reply *1*, *2*, or *3*.\n\nOr type *menu* to see the main menu."

    # ── BROWSING ──────────────────────────────────────────────────────────────
    if state == "browsing":
        cart = session.get("cart", {})

        if msg == "next":
            page = session.get("page", 0) + 1
            sessions.update(phone, {"page": page})
            return build_product_list(page)

        if msg == "prev":
            page = max(0, session.get("page", 0) - 1)
            sessions.update(phone, {"page": page})
            return build_product_list(page)

        if msg == "cart":
            return show_cart(cart) if cart else "🛒 Cart is empty. Send a product number to add items."

        if msg == "checkout":
            if not cart:
                return "🛒 Your cart is empty! Add items first."
            sessions.update(phone, {"state": "checkout_address"})
            return "🏠 Please enter your *delivery address*:\n\n_(e.g. 12-3-45, MG Road, Guntur, 522001)_"

        # Add item by number
        try:
            choice = int(msg)
            product_keys = list(PRODUCTS.keys())
            if 1 <= choice <= len(product_keys):
                pid = product_keys[choice - 1]
                product = PRODUCTS[pid]
                cart[pid] = cart.get(pid, 0) + 1
                sessions.update(phone, {"cart": cart})
                qty = cart[pid]
                return (
                    f"✅ Added *{product['name']}* to cart!\n"
                    f"Qty: {qty} × ₹{product['price']} = ₹{qty * product['price']}\n\n"
                    f"Reply:\n"
                    f"• A number to add more\n"
                    f"• *cart* to view cart\n"
                    f"• *checkout* to place order\n"
                    f"• *next* / *prev* for more products"
                )
            else:
                return f"❌ Invalid choice. Please pick 1–{len(product_keys)}."
        except ValueError:
            return (
                "❓ I didn't understand that.\n\n"
                "Send a *product number* to add it, or:\n"
                "• *cart* — view cart\n"
                "• *checkout* — place order\n"
                "• *next* / *prev* — browse pages\n"
                "• *menu* — main menu"
            )

    # ── CHECKOUT: GET ADDRESS ─────────────────────────────────────────────────
    if state == "checkout_address":
        if len(message.strip()) < 10:
            return "⚠️ Address seems too short. Please enter your full delivery address."
        sessions.update(phone, {"state": "checkout_confirm", "address": message.strip()})
        cart = session.get("cart", {})
        summary = build_order_summary(cart, message.strip())
        return summary + "\n\nReply *YES* to confirm or *NO* to cancel."

    # ── CHECKOUT: CONFIRM ─────────────────────────────────────────────────────
    if state == "checkout_confirm":
        if msg == "yes":
            cart = session.get("cart", {})
            address = session.get("address", "")
            total = calculate_total(cart)
            order_id = orders.create(phone, cart, address, total)

            # Create Razorpay payment link
            pay_link = create_payment_link(order_id, total, phone)

            sessions.update(phone, {"state": "awaiting_payment", "order_id": order_id})

            return (
                f"🎉 *Order {order_id} placed!*\n\n"
                f"💰 Amount: ₹{total}\n"
                f"📍 Address: {address}\n\n"
                f"💳 *Pay now:*\n{pay_link}\n\n"
                "_Once payment is confirmed, you'll get a message and the shop owner will prepare your order._"
            )

        elif msg == "no":
            sessions.update(phone, {"state": "browsing"})
            return "❌ Order cancelled.\n\nYour cart is saved. Type *cart* to view or *menu* to restart."
        else:
            return "Please reply *YES* to confirm or *NO* to cancel."

    # ── AWAITING PAYMENT ──────────────────────────────────────────────────────
    if state == "awaiting_payment":
        order_id = session.get("order_id")
        return (
            f"⏳ Your order *{order_id}* is awaiting payment.\n\n"
            "Once you pay, we'll confirm automatically.\n\n"
            "Type *menu* to start a new order."
        )

    # ── ORDER TRACKING ────────────────────────────────────────────────────────
    if state == "tracking":
        order_id = message.strip().upper()
        order = orders.get(order_id)
        if order:
            status_emoji = {"pending": "⏳", "paid": "✅", "preparing": "👨‍🍳", "shipped": "🚚", "delivered": "📦"}.get(order["status"], "❓")
            return (
                f"📦 *Order {order_id}*\n\n"
                f"Status: {status_emoji} {order['status'].upper()}\n"
                f"Total: ₹{order['total']}\n"
                f"Address: {order['address']}\n\n"
                "Type *menu* to go back."
            )
        else:
            return f"❌ Order *{order_id}* not found.\n\nCheck your order ID and try again, or type *menu*."

    # ── FALLBACK ──────────────────────────────────────────────────────────────
    return "🤖 Type *menu* to start shopping!"


# ─── Helper Functions ─────────────────────────────────────────────────────────

PAGE_SIZE = 5

def build_product_list(page: int) -> str:
    keys = list(PRODUCTS.keys())
    total_pages = (len(keys) + PAGE_SIZE - 1) // PAGE_SIZE
    page = min(page, total_pages - 1)
    start = page * PAGE_SIZE
    chunk = keys[start: start + PAGE_SIZE]

    lines = [f"🛍️ *Products* (Page {page+1}/{total_pages})\n"]
    for i, pid in enumerate(chunk, start=start + 1):
        p = PRODUCTS[pid]
        stock = "✅" if p["stock"] > 0 else "❌"
        lines.append(f"{i}. {stock} *{p['name']}*\n   ₹{p['price']} — {p['description']}")

    lines.append(f"\n_Reply with a number to add to cart._")
    if page < total_pages - 1:
        lines.append("_*next* — more products_")
    if page > 0:
        lines.append("_*prev* — previous page_")
    lines.append("_*cart* — view cart | *checkout* — place order_")
    return "\n".join(lines)


def show_cart(cart: dict) -> str:
    if not cart:
        return "🛒 Cart is empty."
    lines = ["🛒 *Your Cart*\n"]
    total = 0
    for pid, qty in cart.items():
        if pid in PRODUCTS:
            p = PRODUCTS[pid]
            subtotal = p["price"] * qty
            total += subtotal
            lines.append(f"• {p['name']} × {qty} = ₹{subtotal}")
    lines.append(f"\n💰 *Total: ₹{total}*")
    lines.append("\nReply *checkout* to order or *menu* to continue shopping.")
    return "\n".join(lines)


def build_order_summary(cart: dict, address: str) -> str:
    lines = ["📋 *Order Summary*\n"]
    total = 0
    for pid, qty in cart.items():
        if pid in PRODUCTS:
            p = PRODUCTS[pid]
            subtotal = p["price"] * qty
            total += subtotal
            lines.append(f"• {p['name']} × {qty} = ₹{subtotal}")
    lines.append(f"\n💰 Total: ₹{total}")
    lines.append(f"📍 Deliver to: {address}")
    return "\n".join(lines)


def calculate_total(cart: dict) -> int:
    return sum(PRODUCTS[pid]["price"] * qty for pid, qty in cart.items() if pid in PRODUCTS)


# ─── Twilio Webhook ───────────────────────────────────────────────────────────

@app.post("/webhook", response_class=PlainTextResponse)
async def webhook(
    Body: str = Form(...),
    From: str = Form(...)
):
    phone = From.replace("whatsapp:", "")
    reply_text = handle_message(phone, Body)

    resp = MessagingResponse()
    resp.message(reply_text)
    return str(resp)


# ─── Payment Webhook (Razorpay) ───────────────────────────────────────────────

@app.post("/payment/callback")
async def payment_callback(request: Request):
    data = await request.json()
    order_id = data.get("payload", {}).get("payment", {}).get("entity", {}).get("notes", {}).get("order_id")
    status = data.get("event", "")

    if "payment.captured" in status and order_id:
        orders.update_status(order_id, "paid")
        order = orders.get(order_id)
        if order:
            notify_owner(order_id, order)
        return {"status": "ok"}

    return {"status": "ignored"}


# ─── Health Check ─────────────────────────────────────────────────────────────

@app.get("/")
def health():
    return {
        "status": "running",
        "shop": SHOP_CONFIG["name"],
        "products": len(PRODUCTS)
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

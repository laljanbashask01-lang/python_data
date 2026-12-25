"""
notifier.py — Owner Notification System
========================================
Sends WhatsApp message to shop owner when a new order is paid.
Uses Twilio WhatsApp API.
"""

import os
from twilio.rest import Client
from dotenv import load_dotenv
from shop_data import SHOP_CONFIG

load_dotenv()

TWILIO_SID    = os.getenv("TWILIO_ACCOUNT_SID", "")
TWILIO_TOKEN  = os.getenv("TWILIO_AUTH_TOKEN", "")
TWILIO_NUMBER = os.getenv("TWILIO_WHATSAPP_NUMBER", "whatsapp:+14155238886")


def notify_owner(order_id: str, order: dict):
    """
    Sends WhatsApp message to owner with full order details.
    """
    items_text = "\n".join(
        f"  • {item['name']} × {item['qty']} = ₹{item['subtotal']}"
        for item in order["items"]
    )

    message = (
        f"🛒 *NEW ORDER — {order_id}*\n\n"
        f"📱 Customer: {order['phone']}\n\n"
        f"📦 Items:\n{items_text}\n\n"
        f"💰 Total: ₹{order['total']}\n"
        f"📍 Deliver to:\n{order['address']}\n\n"
        f"✅ Payment: CONFIRMED\n"
        f"🕐 Time: {order['created_at'][:16].replace('T', ' ')}\n\n"
        f"_Reply to this number to contact customer._"
    )

    owner_number = f"whatsapp:{SHOP_CONFIG['owner_whatsapp']}"

    try:
        client = Client(TWILIO_SID, TWILIO_TOKEN)
        client.messages.create(
            from_=TWILIO_NUMBER,
            to=owner_number,
            body=message
        )
        print(f"[Notifier] Owner notified for order {order_id}")
    except Exception as e:
        # Log only — don't crash the app if notification fails
        print(f"[Notifier] Failed to notify owner: {e}")
        print(f"[Notifier] Order message was:\n{message}")


def notify_customer_confirmed(phone: str, order_id: str, order: dict):
    """
    Sends confirmation message to customer after payment.
    """
    message = (
        f"✅ *Payment Confirmed!*\n\n"
        f"Thank you for ordering from *{SHOP_CONFIG['name']}*!\n\n"
        f"🆔 Order: {order_id}\n"
        f"💰 Total: ₹{order['total']}\n"
        f"📍 Delivery to: {order['address']}\n\n"
        f"⏱️ Estimated delivery: 1–3 hours\n\n"
        f"Track your order anytime — type *menu* and choose option 3."
    )

    customer_number = f"whatsapp:{phone}"

    try:
        client = Client(TWILIO_SID, TWILIO_TOKEN)
        client.messages.create(
            from_=TWILIO_NUMBER,
            to=customer_number,
            body=message
        )
        print(f"[Notifier] Customer {phone} notified for order {order_id}")
    except Exception as e:
        print(f"[Notifier] Failed to notify customer: {e}")

"""
payment.py — Razorpay Payment Link Generator
=============================================
Creates a payment link for each order.
Customer clicks it and pays via UPI, card, netbanking, etc.
"""

import os
import razorpay
from dotenv import load_dotenv

load_dotenv()

RAZORPAY_KEY_ID     = os.getenv("RAZORPAY_KEY_ID", "rzp_test_XXXXXXXXXX")
RAZORPAY_KEY_SECRET = os.getenv("RAZORPAY_KEY_SECRET", "XXXXXXXXXXXXXXXXXXXX")
SHOP_NAME           = os.getenv("SHOP_NAME", "Sri Lakshmi Store")


def create_payment_link(order_id: str, amount_inr: int, phone: str) -> str:
    """
    Creates a Razorpay payment link.
    Returns the short URL the customer can tap to pay.
    """
    try:
        client = razorpay.Client(auth=(RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET))

        data = {
            "amount": amount_inr * 100,         # Razorpay uses paise (₹1 = 100 paise)
            "currency": "INR",
            "accept_partial": False,
            "description": f"Payment for {order_id} at {SHOP_NAME}",
            "customer": {
                "contact": phone,
            },
            "notify": {
                "sms": True,
                "email": False,
            },
            "reminder_enable": True,
            "notes": {
                "order_id": order_id,
                "shop": SHOP_NAME,
            },
            "callback_url": os.getenv("APP_URL", "https://yourapp.com") + "/payment/callback",
            "callback_method": "get",
        }

        link = client.payment_link.create(data)
        return link.get("short_url", "Payment link unavailable")

    except Exception as e:
        # In dev/test mode, return a dummy link
        print(f"[Payment] Razorpay error: {e}")
        return f"https://rzp.io/demo/{order_id}"   # Dummy for testing

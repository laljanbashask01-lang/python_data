"""
shop_data.py — Shop Configuration & Product Catalog
=====================================================
Edit SHOP_CONFIG and PRODUCTS for each new client shop.
"""

# ─── Shop Details ─────────────────────────────────────────────────────────────

SHOP_CONFIG = {
    "name": "Sri Lakshmi General Store",
    "address": "12-3-45, Brodipet, Guntur, AP 522002",
    "phone": "+91-9876543210",
    "owner_whatsapp": "+919876543210",   # Owner's WhatsApp number
    "currency": "INR",
    "delivery_charge": 30,              # ₹30 flat delivery
    "min_order": 100,                   # Minimum order ₹100
    "working_hours": "8 AM – 9 PM",
}

# ─── Product Catalog ──────────────────────────────────────────────────────────
# Format:
#   "product_id": {
#       "name": str,
#       "price": int (in ₹),
#       "description": str,
#       "category": str,
#       "stock": int (0 = out of stock),
#   }

PRODUCTS = {
    # ── Groceries ─────────────────────────────────────────────────────────────
    "rice_5kg": {
        "name": "Basmati Rice 5kg",
        "price": 350,
        "description": "Premium long-grain basmati",
        "category": "Groceries",
        "stock": 50,
    },
    "toor_dal_1kg": {
        "name": "Toor Dal 1kg",
        "price": 120,
        "description": "Fresh yellow lentils",
        "category": "Groceries",
        "stock": 30,
    },
    "sunflower_oil_1l": {
        "name": "Sunflower Oil 1L",
        "price": 145,
        "description": "Fortune refined oil",
        "category": "Groceries",
        "stock": 25,
    },
    "aashirvaad_atta_5kg": {
        "name": "Aashirvaad Atta 5kg",
        "price": 240,
        "description": "Whole wheat flour",
        "category": "Groceries",
        "stock": 20,
    },
    "sugar_1kg": {
        "name": "Sugar 1kg",
        "price": 45,
        "description": "White refined sugar",
        "category": "Groceries",
        "stock": 100,
    },

    # ── Dairy ─────────────────────────────────────────────────────────────────
    "milk_1l": {
        "name": "Amul Milk 1L",
        "price": 60,
        "description": "Full cream fresh milk",
        "category": "Dairy",
        "stock": 40,
    },
    "curd_500g": {
        "name": "Amul Curd 500g",
        "price": 35,
        "description": "Fresh set curd",
        "category": "Dairy",
        "stock": 20,
    },
    "butter_100g": {
        "name": "Amul Butter 100g",
        "price": 55,
        "description": "Salted table butter",
        "category": "Dairy",
        "stock": 15,
    },

    # ── Snacks ────────────────────────────────────────────────────────────────
    "lays_classic": {
        "name": "Lays Classic 80g",
        "price": 20,
        "description": "Salted potato chips",
        "category": "Snacks",
        "stock": 60,
    },
    "biscuits_parleg": {
        "name": "Parle-G Biscuits 800g",
        "price": 65,
        "description": "India's favourite biscuit",
        "category": "Snacks",
        "stock": 45,
    },

    # ── Household ─────────────────────────────────────────────────────────────
    "vim_bar": {
        "name": "Vim Dishwash Bar 300g",
        "price": 30,
        "description": "Removes tough grease",
        "category": "Household",
        "stock": 35,
    },
    "surf_excel_1kg": {
        "name": "Surf Excel 1kg",
        "price": 175,
        "description": "Detergent powder",
        "category": "Household",
        "stock": 20,
    },
    "dettol_soap": {
        "name": "Dettol Soap 125g",
        "price": 42,
        "description": "Antibacterial soap",
        "category": "Household",
        "stock": 50,
    },

    # ── Beverages ─────────────────────────────────────────────────────────────
    "brooke_bond_250g": {
        "name": "Brooke Bond Tea 250g",
        "price": 115,
        "description": "Premium CTC tea",
        "category": "Beverages",
        "stock": 25,
    },
    "nescafe_100g": {
        "name": "Nescafe Classic 100g",
        "price": 210,
        "description": "Instant coffee",
        "category": "Beverages",
        "stock": 10,
    },
}

# 🛒 WhatsApp Shop Bot

A complete WhatsApp ordering system for small businesses built in Python.
Customers browse, add to cart, pay via Razorpay — owner gets notified on WhatsApp.

---

## 📁 Project Structure

```
whatsapp_shop/
├── main.py            ← Main bot logic + FastAPI server
├── shop_data.py       ← Shop config + product catalog (edit per client)
├── session_manager.py ← Customer conversation state tracking
├── order_manager.py   ← Order creation + persistence (JSON file)
├── payment.py         ← Razorpay payment link generator
├── notifier.py        ← WhatsApp notification to owner
├── admin.py           ← Owner dashboard API routes
├── requirements.txt   ← Python dependencies
└── .env.example       ← Environment variable template
```

---

## 🚀 Setup Guide

### Step 1 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 2 — Configure environment
```bash
cp .env.example .env
# Edit .env with your real API keys
```

### Step 3 — Get API Keys

#### Twilio (WhatsApp)
1. Sign up at https://www.twilio.com
2. Go to Messaging → Try WhatsApp
3. Copy your Account SID and Auth Token
4. Your sandbox number is: whatsapp:+14155238886

#### Razorpay (Payments)
1. Sign up at https://razorpay.com
2. Dashboard → Settings → API Keys
3. Generate Test Key ID and Secret

### Step 4 — Edit shop data
Open `shop_data.py` and update:
- `SHOP_CONFIG` — shop name, address, owner number
- `PRODUCTS` — your actual products and prices

### Step 5 — Run the server
```bash
python main.py
```
Server starts at http://localhost:8000

### Step 6 — Expose to internet (for Twilio webhook)
```bash
# Install ngrok: https://ngrok.com
ngrok http 8000
# Copy the https URL (e.g. https://abc123.ngrok.io)
```

### Step 7 — Set Twilio Webhook
1. Go to Twilio Console → Messaging → Sandbox settings
2. Set "When a message comes in" to:
   `https://abc123.ngrok.io/webhook`
3. Save

### Step 8 — Test!
Send "hi" to your Twilio WhatsApp sandbox number.

---

## 💬 Customer Flow

```
Customer: hi
Bot: Welcome to Sri Lakshmi Store! Reply 1 to browse...

Customer: 1
Bot: 🛍️ Products (Page 1/3)
     1. Basmati Rice 5kg — ₹350
     2. Toor Dal 1kg — ₹120
     ...

Customer: 1
Bot: ✅ Added Basmati Rice to cart! Reply checkout to order.

Customer: checkout
Bot: 🏠 Please enter your delivery address...

Customer: 12-3 MG Road Guntur
Bot: 📋 Order Summary... Reply YES to confirm.

Customer: yes
Bot: 🎉 Order ORD-0001! Pay here: https://rzp.io/...

[Customer pays]

Owner gets WhatsApp: 🛒 NEW ORDER — ORD-0001 ...
```

---

## 📊 Admin Dashboard

```bash
# View all orders
GET /admin/orders

# Today's revenue
GET /admin/dashboard

# Update order status
POST /admin/orders/ORD-0001/status?status=shipped
```

---

## 💰 Selling This to Businesses

### Pricing Model
| Package | Price |
|---------|-------|
| Setup fee | ₹3,000 – ₹5,000 |
| Monthly subscription | ₹800 – ₹1,500/month |
| Per-transaction fee | Optional: 1-2% |

### What you do per new client
1. Copy this project
2. Edit `shop_data.py` with their products
3. Deploy to Render.com (free) or Railway.app (₹500/mo)
4. Set up Twilio sandbox for their number
5. Test and hand over

### Deployment (Render.com — Free tier)
1. Push code to GitHub
2. Go to render.com → New Web Service
3. Connect GitHub repo
4. Add environment variables
5. Deploy — done!

---

## 🔧 For Production

- Replace `SessionManager` with Redis
- Replace `OrderManager` JSON with PostgreSQL
- Add WhatsApp Business API (not sandbox) for production numbers
- Add SSL certificate
- Set up monitoring (UptimeRobot — free)

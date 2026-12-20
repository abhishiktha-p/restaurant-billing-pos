from datetime import datetime
import random
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# In-memory store for placed orders (swap for SQLite/JSON later if needed)
ORDERS = []

CODES = {
    "FIRST10": {"type": "percent", "value": 10, "label": "First order, 10% off"},
    "COMBO": {
        "type": "flat",
        "value": 60,
        "label": "Combo, Rs. 60 off",
        "need": ["Burger", "Fries", "Coke"],
    },
}

MENU = [
    {"n": "Pizza", "cat": "Mains", "p": 450, "c": "#b8893a", "d": 1, "sz": [["Small", -100], ["Regular", 0], ["Large", 150]], "ex": ["Extra cheese", 60]},
    {"n": "Burger", "cat": "Mains", "p": 250, "c": "#8f5b4a", "d": 0, "sz": [["Single", 0], ["Double", 120]], "ex": ["Cheese slice", 30]},
    {"n": "Fries", "cat": "Sides", "p": 100, "c": "#c2a14d", "d": 0, "sz": [["Regular", 0], ["Large", 50]], "ex": ["Peri-peri dust", 20]},
    {"n": "Coke", "cat": "Drinks", "p": 80, "c": "#5f8a6e", "d": 0, "sz": [["300 ml", 0], ["500 ml", 30]], "ex": None},
    {"n": "Garlic Bread", "cat": "Sides", "p": 150, "c": "#a68a64", "d": 0, "sz": [["4 pcs", 0], ["6 pcs", 60]], "ex": ["Cheese dip", 35]},
    {"n": "Cold Coffee", "cat": "Drinks", "p": 120, "c": "#6f4e37", "d": 0, "sz": [["Regular", 0], ["Tall", 40]], "ex": ["Whipped cream", 25]},
    {"n": "Taco", "cat": "Mains", "p": 180, "c": "#c87d32", "d": 0, "sz": [["Single", 0], ["Duo", 150]], "ex": ["Guacamole", 40]},
    {"n": "Ice Cream", "cat": "Desserts", "p": 90, "c": "#b56576", "d": 0, "sz": [["Single scoop", 0], ["Double scoop", 60]], "ex": ["Choco drizzle", 20]},
]


def unit_price(item_idx: int, size_idx: int, extra: bool) -> int:
    m = MENU[item_idx]
    total = m["p"] + m["sz"][size_idx][1]
    if extra and m["ex"]:
        total += m["ex"][1]
    return total


def calc_discount(subtotal: int, item_names: set, promo: str):
    if not promo:
        return 0, "", "", False
    code = CODES.get(promo)
    if not code:
        return 0, f'“{promo}” is not a valid code. Try FIRST10 or COMBO.', "", True
    if "need" in code:
        missing = [n for n in code["need"] if n not in item_names]
        if missing:
            return 0, f"COMBO needs a burger, fries and a coke. Add the {' and '.join(missing)}.", "", True
    amount = round(subtotal * code["value"] / 100) if code["type"] == "percent" else min(code["value"], subtotal)
    return amount, f"Code applied: {code['label']}.", code["label"], False


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/order", methods=["POST"])
def place_order():
    data = request.get_json(force=True)
    items = data.get("items", [])
    mode = data.get("mode", "Dine in")
    promo = (data.get("promo") or "").strip().upper()

    if not items:
        return jsonify({"error": "Cart is empty"}), 400

    subtotal = 0
    count = 0
    names = set()
    summary = []

    for line in items:
        i = int(line["i"])
        s = int(line["s"])
        x = bool(line.get("x", False))
        q = max(1, int(line["q"]))
        m = MENU[i]
        price = unit_price(i, s, x)
        line_total = price * q
        subtotal += line_total
        count += q
        names.add(m["n"])
        summary.append({
            "name": m["n"],
            "size": m["sz"][s][0],
            "extra": m["ex"][0] if (x and m["ex"]) else None,
            "qty": q,
            "total": line_total,
        })

    disc_amt, disc_msg, disc_label, bad = calc_discount(subtotal, names, promo)
    total = subtotal - disc_amt
    order_no = random.randint(100, 999)
    eta = min(25, 8 + count * 2)

    order = {
        "order_no": order_no,
        "mode": mode,
        "eta": eta,
        "subtotal": subtotal,
        "discount": disc_amt,
        "discount_label": disc_label,
        "total": total,
        "items": summary,
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }
    ORDERS.append(order)
    print(f"[ORDER #{order_no}] {mode} | Total: Rs. {total} | Items: {count}")
    return jsonify(order), 201


@app.route("/api/orders", methods=["GET"])
def list_orders():
    return jsonify(ORDERS)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
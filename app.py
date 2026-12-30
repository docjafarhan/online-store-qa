"""Demo Gadget Store: a fictional electronics store. No real payments. All money is in integer cents."""
from flask import Flask, abort, flash, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = "local-practice-only"

PRODUCTS = {
    1: {"name": "USB-C Cable", "category": "Accessories", "price": 1000, "stock": 50},
    2: {"name": "Wireless Mouse", "category": "Accessories", "price": 2500, "stock": 10},
    3: {"name": "Headphones", "category": "Audio", "price": 8000, "stock": 5},
    4: {"name": "Mechanical Keyboard", "category": "Accessories", "price": 12000, "stock": 2},
    5: {"name": "Smart Speaker", "category": "Audio", "price": 6000, "stock": 0},
}
COUPONS = {"SAVE10": 10}            # percent off
TAX_BASIS_POINTS = 825              # 8.25%
SHIPPING, FREE_SHIPPING_AT = 799, 10000
orders = []


def reset():
    orders.clear()


@app.template_filter("usd")
def usd(cents):
    return f"${cents / 100:,.2f}"


def cart_summary():
    cart = session.get("cart", {})
    lines = [{"id": int(i), "qty": q, **PRODUCTS[int(i)], "total": PRODUCTS[int(i)]["price"] * q}
             for i, q in cart.items()]
    subtotal = sum(x["total"] for x in lines)
    discount = subtotal * COUPONS.get(session.get("coupon"), 0) // 100
    net = subtotal - discount
    shipping = 0 if not lines or net >= FREE_SHIPPING_AT else SHIPPING
    tax = (net * TAX_BASIS_POINTS + 5000) // 10000
    return {"lines": lines, "count": sum(cart.values()), "subtotal": subtotal, "discount": discount,
            "shipping": shipping, "tax": tax, "total": net + shipping + tax}


def set_quantity(pid, qty):
    """Returns False if there is not enough stock."""
    if qty > PRODUCTS[pid]["stock"]:
        flash(f"Only {PRODUCTS[pid]['stock']} in stock")
        return False
    cart = dict(session.get("cart", {}))
    if qty > 0:
        cart[str(pid)] = qty
    else:
        cart.pop(str(pid), None)
    session["cart"] = cart
    return True


@app.context_processor
def cart_count():
    return {"cart_count": sum(session.get("cart", {}).values())}


@app.get("/")
def catalog():
    q, cat, sort = (request.args.get(k, "") for k in ("q", "category", "sort"))
    items = [{"id": i, **p} for i, p in PRODUCTS.items()
             if q.lower() in p["name"].lower() and cat in ("", p["category"])]
    if sort in ("low", "high"):
        items.sort(key=lambda p: p["price"], reverse=sort == "high")
    return render_template("catalog.html", items=items, q=q, cat=cat, sort=sort,
                           categories=sorted({p["category"] for p in PRODUCTS.values()}))


@app.post("/cart/add/<int:pid>")
def add(pid):
    if pid not in PRODUCTS:
        abort(404)
    if set_quantity(pid, session.get("cart", {}).get(str(pid), 0) + 1):
        flash(f"{PRODUCTS[pid]['name']} added to cart")
    return redirect(url_for("catalog"))


@app.get("/cart")
def cart():
    return render_template("cart.html", c=cart_summary(), coupon=session.get("coupon"))


@app.post("/cart/update/<int:pid>")
def update(pid):
    qty = request.form.get("qty", type=int)
    if pid not in PRODUCTS or qty is None or qty < 0:
        abort(400)
    set_quantity(pid, qty)
    return redirect(url_for("cart"))


@app.post("/cart/coupon")
def coupon():
    code = request.form.get("code", "").strip().upper()
    if code in COUPONS:
        session["coupon"] = code
        flash(f"Coupon {code} applied")
    else:
        flash("Invalid coupon")
    return redirect(url_for("cart"))


@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    c = cart_summary()
    if not c["lines"]:
        return redirect(url_for("cart"))
    if request.method == "POST":
        if not request.form.get("name", "").strip() or "@" not in request.form.get("email", ""):
            flash("Enter your name and a valid email")
        else:
            orders.append(c["total"])
            session.clear()
            return render_template("confirmation.html", number=1000 + len(orders), total=c["total"])
    return render_template("checkout.html", c=c)


if __name__ == "__main__":
    app.run(port=5052)

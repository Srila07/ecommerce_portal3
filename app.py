from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "mysecretkey123"

# Product database
products = [
    {"id": 1,  "name": "Short Tops", "price": 450, "img": "/static/img/top.jpg", "category": "tops"},
    {"id": 2,  "name": "Smart Watch", "price": 100, "img": "/static/img/watch.jpg", "category": "electronics"},
    {"id": 3,  "name": "Suitcase", "price": 120, "img": "/static/img/4.jpg", "category": "bags"},
    {"id": 4,  "name": "Bags", "price": 1100, "img": "/static/img/5.jpg", "category": "bags"},
    {"id": 5,  "name": "Face Wash", "price": 350, "img": "/static/img/6.jpg", "category": "beauty"},
    {"id": 6,  "name": "Winter Jackets", "price": 900, "img": "/static/img/7.jpg", "category": "tops"},
    {"id": 7,  "name": "Braclets", "price": 250, "img": "/static/img/8.jpg", "category": "beauty"},
    {"id": 8,  "name": "Kettle", "price": 700, "img": "/static/img/9.jpg", "category": "kitchen"},
    {"id": 9,  "name": "Bluetooth Speaker", "price": 650, "img": "/static/img/10.jpg", "category": "electronics"},
    {"id": 10, "name": "Portable Charger", "price": 850, "img": "/static/img/11.jpeg", "category": "electronics"},
]

# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("index.html", products=products)


# ---------------- ADD TO CART ----------------
@app.route("/add-to-cart/<int:id>")
def add_to_cart(id):
    if "cart" not in session:
        session["cart"] = []

    cart = session["cart"]

    # Check if product already in cart
    for item in cart:
        if item["id"] == id:
            item["qty"] += 1
            session.modified = True
            return redirect(url_for("cart"))

    # If not in cart, add new
    for p in products:
        if p["id"] == id:
            cart.append({
                "id": p["id"],
                "name": p["name"],
                "price": p["price"],
                "img": p["img"],
                "qty": 1
            })

    session.modified = True
    return redirect(url_for("cart"))


# ---------------- CART PAGE ----------------
@app.route("/cart")
def cart():
    cart = session.get("cart", [])
    total = sum(item["price"] * item["qty"] for item in cart)
    return render_template("cart.html", cart=cart, total=total)


# ---------------- INCREASE QTY ----------------
@app.route("/increase/<int:id>")
def increase(id):
    for item in session.get("cart", []):
        if item["id"] == id:
            item["qty"] += 1
            break
    session.modified = True
    return redirect(url_for("cart"))


# ---------------- DECREASE QTY ----------------
@app.route("/decrease/<int:id>")
def decrease(id):
    cart = session.get("cart", [])
    for item in cart:
        if item["id"] == id:
            item["qty"] -= 1
            if item["qty"] <= 0:
                cart.remove(item)
            break
    session.modified = True
    return redirect(url_for("cart"))


# ---------------- REMOVE ITEM ----------------
@app.route("/remove/<int:id>")
def remove(id):
    session["cart"] = [item for item in session.get("cart", []) if item["id"] != id]
    session.modified = True
    return redirect(url_for("cart"))


# ---------------- CLEAR CART ----------------
@app.route("/clear-cart")
def clear_cart():
    session["cart"] = []
    return redirect(url_for("home"))


# ---------------- PAYMENT ----------------
@app.route("/payment")
def payment():
    cart = session.get("cart", [])
    total = sum(item["price"] * item["qty"] for item in cart)
    return render_template("payment.html", total=total)


@app.route("/process-payment", methods=["POST"])
def process_payment():
    session["cart"] = []
    return "<h1 style='text-align:center;color:green'>Payment Successful! 🎉</h1>"


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)

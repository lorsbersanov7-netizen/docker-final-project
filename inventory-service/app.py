from flask import Flask, request, jsonify
import os

app = Flask(__name__)
STOCK = {"apple": 10, "banana": 5, "orange": 0}

@app.route("/health")
def health():
    return {"status": "ok", "service": "inventory-service"}

@app.route("/check", methods=["POST"])
def check():
    data = request.json
    product = data.get("product")
    qty = data.get("qty", 1)
    available = STOCK.get(product, 0) >= qty
    return jsonify({"product": product, "available": available, "stock": STOCK.get(product, 0)})

@app.route("/stock")
def stock():
    return jsonify(STOCK)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8081)

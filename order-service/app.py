from flask import Flask, request, jsonify
import requests, os, time
import psycopg2

app = Flask(__name__)
DB = dict(host="db", dbname="appdb", user="postgres", password="postgres")
INVENTORY_URL = os.getenv("INVENTORY_URL", "http://inventory-service:8081")

def get_db():
    for _ in range(10):
        try:
            return psycopg2.connect(**DB)
        except Exception:
            time.sleep(2)
    raise

@app.route("/health")
def health():
    return {"status": "ok", "service": "order-service"}

@app.route("/orders", methods=["POST"])
def create_order():
    data = request.json
    product = data.get("product")
    qty = data.get("qty", 1)
    # Проверяем наличие через inventory-service
    r = requests.post(f"{INVENTORY_URL}/check", json={"product": product, "qty": qty})
    if r.status_code != 200 or not r.json().get("available"):
        return jsonify({"error": "out of stock"}), 400
    conn = get_db(); cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS orders (id SERIAL PRIMARY KEY, product TEXT, qty INT)")
    cur.execute("INSERT INTO orders (product, qty) VALUES (%s, %s) RETURNING id", (product, qty))
    oid = cur.fetchone()[0]; conn.commit(); cur.close(); conn.close()
    # Уведомляем notification-service
    try:
        requests.post("http://notification-service:8082/notify", json={"order_id": oid, "product": product})
    except Exception:
        pass
    return jsonify({"order_id": oid, "product": product, "qty": qty})

@app.route("/orders")
def list_orders():
    conn = get_db(); cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS orders (id SERIAL PRIMARY KEY, product TEXT, qty INT)")
    cur.execute("SELECT id, product, qty FROM orders ORDER BY id")
    rows = cur.fetchall(); cur.close(); conn.close()
    return jsonify([{"id": r[0], "product": r[1], "qty": r[2]} for r in rows])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

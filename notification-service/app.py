from flask import Flask, request, jsonify

app = Flask(__name__)
NOTIFICATIONS = []

@app.route("/health")
def health():
    return {"status": "ok", "service": "notification-service"}

@app.route("/notify", methods=["POST"])
def notify():
    data = request.json
    NOTIFICATIONS.append(data)
    return jsonify({"status": "notified", "count": len(NOTIFICATIONS)})

@app.route("/notifications")
def notifications():
    return jsonify(NOTIFICATIONS)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8082)

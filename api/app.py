import os
import logging
from flask import Flask, request, jsonify
from flask_cors import CORS
from api.model_service import predict as model_predict
from database.db_connection import insert_transaction, fetch_transactions

LOG = logging.getLogger("api")
logging.basicConfig(level=logging.INFO)

app = Flask(__name__)
CORS(app)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "api"}), 200


@app.route("/predict", methods=["POST"])
def predict_endpoint():
    payload = request.get_json(silent=True)
    if not payload:
        return jsonify({"error": "Invalid JSON"}), 400

    required = ["account_id", "amount"]
    if any(k not in payload for k in required):
        return jsonify({"error": f"Missing required fields: {required}"}), 400

    result = model_predict(payload)

    insert_transaction(
        account_id=payload.get("account_id"),
        amount=payload.get("amount"),
        merchant=payload.get("merchant"),
        balance=payload.get("balance"),
        location=payload.get("location"),
        prediction=result["label"],
        fraud_probability=result["fraud_probability"]
    )

    return jsonify(result), 200


@app.route("/transactions/recent", methods=["GET"])
def recent_transactions():
    limit = int(request.args.get("limit", 10))
    rows = fetch_transactions(limit=limit)
    return jsonify({"recent": rows}), 200


@app.route("/stats", methods=["GET"])
def stats():
    rows = fetch_transactions(limit=10000)
    total = len(rows)
    fraud_count = sum(1 for r in rows if r.get("prediction") == "Fraud")
    return jsonify({"total": total, "fraud_count": fraud_count}), 200


if __name__ == "__main__":
    port = int(os.getenv("API_PORT", 5000))
    app.run(host="0.0.0.0", port=port)

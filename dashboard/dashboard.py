from flask import Flask, render_template, jsonify
from database.db_connection import get_connection  # ✅ shared module

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/data")
def data():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT COUNT(*) AS total FROM transactions")
    total = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) AS fraud_count FROM transactions WHERE prediction='Fraud'")
    fraud_count = cursor.fetchone()["fraud_count"]

    cursor.execute("""
        SELECT id, amount, prediction, created_at
        FROM transactions
        ORDER BY created_at DESC
        LIMIT 10
    """)
    recent_transactions = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify({
        "total": total,
        "fraud_count": fraud_count,
        "recent": recent_transactions
    })

if __name__ == "__main__":
    app.run(debug=True, port=6000)
@app.route("/health")
def health():
    return jsonify({"status": "ok", "service": "dashboard"}), 200

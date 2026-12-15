import os
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def index():
    return jsonify({"status": "ok", "message": "App is running"})


@app.route("/health")
def health():
    db_url = os.environ.get("DATABASE_URL")
    if not db_url:
        payload = {"status": "ok", "database": "not_configured"}
        return jsonify(payload), 200

    try:
        import psycopg2

        conn = psycopg2.connect(db_url, connect_timeout=3)
        cur = conn.cursor()
        cur.execute("SELECT 1;")
        cur.close()
        conn.close()
        payload = {"status": "ok", "database": "connected"}
        return jsonify(payload), 200
    except Exception as exc:
        payload = {"status": "error", "detail": str(exc)}
        return jsonify(payload), 500


@app.route("/notes", methods=["POST"])
def create_note():
    payload = {"status": "created"}
    return jsonify(payload), 201


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)


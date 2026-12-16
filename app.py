import os
from flask import Flask, jsonify, request
import time
import logging

# Logging configuration
logging.basicConfig(level=logging.INFO)


app = Flask(__name__)


@app.before_request
def before_request():
    request.start_time = time.time()


@app.after_request
def after_request(response):
    if hasattr(request, 'start_time'):
        duration = time.time() - request.start_time
        logging.info(
            f"Method: {request.method} | Path: {request.path} | "
            f"Status: {response.status_code} | Time: {duration:.4f}s"
        )
    return response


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
    data = request.get_json(silent=True)
    if not data or not str(data.get("content", "")).strip():
        payload = {"status": "error", "message": "Note content is required"}
        return jsonify(payload), 400

    payload = {"status": "created", "content": data["content"].strip()}
    return jsonify(payload), 201


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

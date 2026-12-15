from flask import Flask, jsonify, request
import os
import psycopg2

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():
    if 'DATABASE_URL' in os.environ:

        try:
            conn = psycopg2.connect(os.environ['DATABASE_URL'])
            conn.close()
        except Exception as e:
            return jsonify({"status": "error", "message": str(e)}), 500

    return jsonify({"status": "ok"}), 200


@app.route(
    "/notes", methods=["POST"]
)
def create_note():
    data = request.get_json()
    if not data or 'content' not in data:
        return jsonify({'error': 'Bad request'}), 400
    # your existing logic to save the note
    if not data:
        return jsonify({"error": "Bad request"}), 400
    return jsonify({"message": "Note created"}), 201


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, threaded=True, debug=False)

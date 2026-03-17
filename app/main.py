from datetime import datetime, timezone
from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return "DevOps Flask app is running", 200


@app.get("/health")
def health():
    return jsonify(status="ok"), 200


@app.get("/time")
def time_now():
    # Use UTC to keep output consistent across environments
    now = datetime.now(timezone.utc).isoformat()
    return jsonify(utc_time=now), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

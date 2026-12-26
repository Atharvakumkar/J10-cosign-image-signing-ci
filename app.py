import os
from flask import Flask, jsonify

app = Flask(__name__)
APP_VERSION = os.environ.get("APP_VERSION", "1.0.0")


@app.get("/health")
def health():
    return jsonify({
        "status": "ok",
        "service": "j10-cosign-ci",
        "version": APP_VERSION,
        "signing": "cosign"
    }), 200


@app.get("/")
def index():
    return jsonify({
        "message": "J10 Cosign Image Signing & Verification CI Service",
        "version": APP_VERSION
    }), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)

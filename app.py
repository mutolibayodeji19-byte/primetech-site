import json
import os
from flask import Flask, jsonify, send_from_directory

BASE = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, static_folder=os.path.join(BASE, "static"), static_url_path="/static")


def load_products():
    with open(os.path.join(BASE, "products.json"), encoding="utf-8") as f:
        return json.load(f)


@app.get("/")
def home():
    return send_from_directory(app.static_folder, "index.html")


@app.get("/api/products")
def products():
    return jsonify(load_products())


@app.get("/healthz")
def healthz():
    return jsonify(ok=True)


if __name__ == "__main__":
    port = int(os.environ.get("SERVER_PORT") or os.environ.get("PORT") or 8080)
    app.run(host="0.0.0.0", port=port)

import os
from flask import Flask, send_from_directory

BASE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(BASE, "public")
app = Flask(__name__, static_folder=PUBLIC, static_url_path="")


@app.get("/")
def home():
    return send_from_directory(PUBLIC, "index.html")


@app.get("/healthz")
def healthz():
    return {"ok": True}


if __name__ == "__main__":
    port = int(os.environ.get("SERVER_PORT") or os.environ.get("PORT") or 8080)
    app.run(host="0.0.0.0", port=port)

import os

import requests
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__, static_folder=None)

APPS_SCRIPT_URL = os.environ.get("APPS_SCRIPT_URL", "")
LOGO = "logo.png"


@app.route("/")
def index():
    return send_from_directory(app.root_path, "index.html")


@app.route("/" + LOGO)
def logo():
    return send_from_directory(app.root_path, LOGO)


@app.route("/banner.webp")
def banner():
    return send_from_directory(app.root_path, "banner.webp")


@app.route("/submit-lead", methods=["POST"])
def submit_lead():
    dados = request.get_json(silent=True) or {}
    if not APPS_SCRIPT_URL:
        print("APPS_SCRIPT_URL não configurada: lead não foi salvo.")
        return jsonify({"ok": False}), 503
    try:
        resposta = requests.post(APPS_SCRIPT_URL, json=dados, timeout=10)
        resposta.raise_for_status()
        if resposta.json().get("ok") is not True:
            raise ValueError("planilha não confirmou a gravação")
    except (requests.RequestException, ValueError) as err:
        print("Falha ao enviar lead para a planilha:", err)
        return jsonify({"ok": False}), 502
    return jsonify({"ok": True})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)

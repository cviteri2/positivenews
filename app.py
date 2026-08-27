import datetime
import json
import os

from flask import Flask, Response, jsonify, render_template, request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
WEEKLY_DIR = os.path.join(DATA_DIR, "weekly")
HISTORICO_DIR = os.path.join(WEEKLY_DIR, "historico")
LATEST_PATH = os.path.join(WEEKLY_DIR, "latest.json")

app = Flask(__name__)


def _read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/countries")
def api_countries():
    """Datos estáticos por país (nombre, bandera, población) para todo el mundo."""
    return jsonify(_read_json(os.path.join(DATA_DIR, "countries_static.json")))


@app.route("/api/curiosidades")
def api_curiosidades():
    """Datos curiosos por país, solo para los países de América cubiertos en el MVP."""
    return jsonify(_read_json(os.path.join(DATA_DIR, "curiosidades.json")))


@app.route("/api/noticias")
def api_noticias():
    """Noticias positivas de la semana actual, generadas por el pipeline semanal."""
    if not os.path.exists(LATEST_PATH):
        return jsonify({"semana_inicio": None, "generado_en": None, "paises": {}})
    return jsonify(_read_json(LATEST_PATH))


@app.route("/api/ingest", methods=["POST"])
def api_ingest():
    """
    Recibe el JSON semanal generado por el pipeline externo (tarea programada de Claude)
    y lo guarda como la semana vigente, archivando además una copia histórica.
    Requiere el encabezado X-Ingest-Secret con el valor de la variable de entorno
    INGEST_SECRET configurada en el panel de PythonAnywhere.
    """
    expected_secret = os.environ.get("INGEST_SECRET")
    provided_secret = request.headers.get("X-Ingest-Secret")

    if not expected_secret or not provided_secret or provided_secret != expected_secret:
        return jsonify({"error": "unauthorized"}), 401

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict) or "paises" not in payload:
        return jsonify({"error": "invalid payload"}), 400

    os.makedirs(HISTORICO_DIR, exist_ok=True)

    with open(LATEST_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    semana_inicio = payload.get("semana_inicio")
    if semana_inicio:
        try:
            week_label = datetime.date.fromisoformat(semana_inicio).strftime("%G-W%V")
        except ValueError:
            week_label = semana_inicio
    else:
        week_label = datetime.date.today().strftime("%G-W%V")

    historico_path = os.path.join(HISTORICO_DIR, f"{week_label}.json")
    with open(historico_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    return jsonify({"status": "ok", "paises_recibidos": len(payload.get("paises", {}))}), 200


if __name__ == "__main__":
    app.run(debug=True)

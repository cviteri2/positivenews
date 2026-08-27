#!/usr/bin/env python3
"""
Envía el JSON semanal ya compilado y redactado al endpoint /api/ingest de la
app Flask en PythonAnywhere.

Uso:
    INGEST_SECRET=... python3 post_ingest.py --url https://positivenews.pythonanywhere.com/api/ingest --file semana.json

El secreto se lee de la variable de entorno INGEST_SECRET (nunca como argumento
en texto plano, para que no quede en el historial de la shell ni en logs).
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request


def post_ingest(url, secret, payload):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "X-Ingest-Secret": secret,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.getcode(), resp.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--url", required=True, help="URL completa del endpoint /api/ingest")
    parser.add_argument("--file", required=True, help="Ruta al JSON semanal compilado (ver esquema en el README)")
    args = parser.parse_args()

    secret = os.environ.get("INGEST_SECRET")
    if not secret:
        print("ERROR: falta la variable de entorno INGEST_SECRET", file=sys.stderr)
        sys.exit(1)

    with open(args.file, encoding="utf-8") as f:
        payload = json.load(f)

    status, body = post_ingest(args.url, secret, payload)
    print(f"HTTP {status}")
    print(body)
    sys.exit(0 if status == 200 else 1)


if __name__ == "__main__":
    main()

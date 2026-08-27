#!/usr/bin/env python3
"""
Utilidad de consulta a GDELT DOC 2.0 para el pipeline semanal de noticias positivas.

No decide ni redacta nada por sí sola: solo trae los artículos candidatos.
El criterio de calidad (descartar sátira, propaganda, duplicados, traducciones
defectuosas) y la redacción de los resúmenes en español los aplica la sesión
de Claude que ejecuta el pipeline semanal (ver scripts/PIPELINE.md).

Uso:
    python3 gdelt_query.py --fips EC --nombre Ecuador --nombre-en Ecuador
    python3 gdelt_query.py --fips EC --nombre Ecuador --dias 7 --tono-min 5
"""
import argparse
import json
import sys
import time
import urllib.parse
import urllib.request

GDELT_ENDPOINT = "https://api.gdeltproject.org/api/v2/doc/doc"


def _query(params, retries=3, backoff=2.0):
    url = GDELT_ENDPOINT + "?" + urllib.parse.urlencode(params)
    last_err = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "positivenews-weekly-pipeline/1.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                body = resp.read().decode("utf-8", errors="replace")
                return json.loads(body)
        except Exception as e:  # noqa: BLE001 - queremos capturar cualquier fallo de red/parseo
            last_err = e
            time.sleep(backoff * (attempt + 1))
    raise RuntimeError(f"GDELT query failed after {retries} intentos: {last_err}") from last_err


def query_by_source_country(fips_code, tono_min=5, dias=7, maxrecords=40):
    """Primera pasada: cobertura desde medios locales del país (sourcecountry)."""
    query = f"sourcecountry:{fips_code} tone>{tono_min}"
    params = {
        "query": query,
        "mode": "artlist",
        "format": "json",
        "maxrecords": str(maxrecords),
        "timespan": f"{dias}d",
        "sort": "hybridrel",
    }
    return _query(params)


def query_by_country_name(nombre, tono_min=5, dias=7, maxrecords=40):
    """Segunda pasada: cobertura internacional que menciona al país por nombre."""
    query = f'"{nombre}" tone>{tono_min}'
    params = {
        "query": query,
        "mode": "artlist",
        "format": "json",
        "maxrecords": str(maxrecords),
        "timespan": f"{dias}d",
        "sort": "hybridrel",
    }
    return _query(params)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--fips", required=True, help="Código FIPS 10-4 del país (ver data/gdelt_country_codes_americas.json)")
    parser.add_argument("--nombre", required=True, help="Nombre del país en español, para la búsqueda por nombre")
    parser.add_argument("--nombre-en", default=None, help="Nombre del país en inglés (opcional, pasada adicional)")
    parser.add_argument("--tono-min", type=float, default=5.0)
    parser.add_argument("--dias", type=int, default=7)
    parser.add_argument("--maxrecords", type=int, default=40)
    args = parser.parse_args()

    resultado = {
        "fips": args.fips,
        "por_sourcecountry": query_by_source_country(args.fips, args.tono_min, args.dias, args.maxrecords),
        "por_nombre_es": query_by_country_name(args.nombre, args.tono_min, args.dias, args.maxrecords),
    }
    if args.nombre_en:
        resultado["por_nombre_en"] = query_by_country_name(args.nombre_en, args.tono_min, args.dias, args.maxrecords)

    json.dump(resultado, sys.stdout, ensure_ascii=False, indent=2)
    print()


if __name__ == "__main__":
    main()

"""
Script de construcción de datos estáticos (uso único / re-ejecutable manualmente).

Genera, a partir de datasets abiertos de Natural Earth (admin-0, ~10m):
  - static/world.geojson              (fronteras de todos los países, propiedades reducidas)
  - data/countries_static.json        (nombre ES, ISO-2, bandera, población — TODO el mundo)
  - data/gdelt_country_codes_americas.json  (ISO-2 -> FIPS 10-4, solo países cubiertos)

No se ejecuta en producción ni forma parte del pipeline semanal. Se corre manualmente
cuando haga falta refrescar los datos poblacionales (ver README, "una vez al año").

Fuentes crudas esperadas en /tmp (descargadas de nvkelso/natural-earth-vector):
  /tmp/countries_10m_simplified.geojson   (ne_10m_admin_0_countries, simplificado con mapshaper)
  /tmp/map_units_10m_simplified.geojson   (ne_10m_admin_0_map_units, simplificado con mapshaper)
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

with open("/tmp/countries_10m_simplified.geojson", encoding="utf-8") as f:
    countries = json.load(f)

with open("/tmp/map_units_10m_simplified.geojson", encoding="utf-8") as f:
    map_units = json.load(f)

# Territorios franceses de ultramar que Natural Earth funde con Francia a nivel
# admin-0 "countries", pero que sí aparecen sueltos en "map_units". Los agregamos
# como entidades propias para que sean clickeables por separado en el mapa.
EXTRA_FRENCH_TERRITORIES = {"French Guiana": "GF", "Martinique": "MQ", "Guadeloupe": "GP"}

extra_features = []
for feat in map_units["features"]:
    p = feat["properties"]
    name = p.get("NAME")
    if name in EXTRA_FRENCH_TERRITORIES:
        iso2 = EXTRA_FRENCH_TERRITORIES[name]
        new_props = dict(p)
        new_props["ISO_A2"] = iso2
        new_props["ISO_A2_EH"] = iso2
        new_props["ADMIN"] = name
        extra_features.append({"type": "Feature", "properties": new_props, "geometry": feat["geometry"]})

all_features = countries["features"] + extra_features

# Códigos ISO-2 que Natural Earth marca como "-99" (disputados) o que no son
# entidades administrativas reales (bancos, campos de hielo, bases navales) —
# se excluyen del geojson final: no aportan al propósito del mapa.
EXCLUDE_NAMES = {
    "Bajo Nuevo Bank (Petrel Is.)",
    "Serranilla Bank",
    "Southern Patagonian Ice Field",
    "US Naval Base Guantanamo Bay",
}
ISO2_OVERRIDES = {
    "Norway": "NO",
    "France": "FR",
    "Kosovo": "XK",
}

def resolve_iso2(props):
    iso2 = props.get("ISO_A2")
    if iso2 and iso2 != "-99":
        return iso2
    admin = props.get("ADMIN")
    if admin in ISO2_OVERRIDES:
        return ISO2_OVERRIDES[admin]
    eh = props.get("ISO_A2_EH")
    if eh and eh != "-99":
        return eh
    return None

out_features = []
static_countries = {}

for feat in all_features:
    p = feat["properties"]
    admin = p.get("ADMIN")
    if admin in EXCLUDE_NAMES:
        continue
    iso2 = resolve_iso2(p)
    if not iso2:
        continue

    name_es = p.get("NAME_ES") or p.get("NAME") or admin
    name_en = p.get("NAME") or admin
    pop = int(p.get("POP_EST") or 0)
    fips = p.get("FIPS_10")
    continent = p.get("CONTINENT")
    subregion = p.get("SUBREGION")

    out_features.append({
        "type": "Feature",
        "properties": {
            "iso2": iso2,
            "name_es": name_es,
            "name_en": name_en,
        },
        "geometry": feat["geometry"],
    })

    # Si el mismo ISO2 aparece más de una vez (no debería, pero por robustez)
    # nos quedamos con el primero.
    if iso2 not in static_countries:
        static_countries[iso2] = {
            "iso2": iso2,
            "nombre": name_es,
            "nombre_en": name_en,
            "bandera": f"https://flagcdn.com/w320/{iso2.lower()}.png",
            "bandera_svg": f"https://flagcdn.com/{iso2.lower()}.svg",
            "poblacion": pop,
            "continente": continent,
            "subregion": subregion,
            "fips_10": fips if fips and fips != "-99" else None,
        }

world_geojson = {"type": "FeatureCollection", "features": out_features}

with open(os.path.join(BASE, "static", "world.geojson"), "w", encoding="utf-8") as f:
    json.dump(world_geojson, f, ensure_ascii=False, separators=(",", ":"))

with open(os.path.join(BASE, "data", "countries_static.json"), "w", encoding="utf-8") as f:
    json.dump(static_countries, f, ensure_ascii=False, indent=2, sort_keys=True)

print(f"world.geojson: {len(out_features)} países/territorios")
print(f"countries_static.json: {len(static_countries)} entradas")

# --- Códigos GDELT (FIPS 10-4) para los países/territorios de América cubiertos por el MVP ---
AMERICAS_ISO2 = [
    # 35 estados soberanos miembros de la ONU en América
    "AG", "AR", "BS", "BB", "BZ", "BO", "BR", "CA", "CL", "CO", "CR", "CU", "DM",
    "DO", "EC", "SV", "US", "GD", "GT", "GY", "HT", "HN", "JM", "MX", "NI", "PA",
    "PY", "PE", "KN", "LC", "VC", "SR", "TT", "UY", "VE",
    # Territorios/dependencias no soberanas incluidas por decisión del proyecto
    "PR", "GF", "MQ", "GP", "VI", "VG", "KY", "BM", "AW", "CW", "SX", "TC", "AI",
    "MS", "GL", "FK",
]

gdelt_codes = {}
missing = []
for iso2 in AMERICAS_ISO2:
    entry = static_countries.get(iso2)
    if not entry:
        missing.append(iso2)
        continue
    gdelt_codes[iso2] = {
        "nombre": entry["nombre"],
        "fips_10": entry["fips_10"],
    }

with open(os.path.join(BASE, "data", "gdelt_country_codes_americas.json"), "w", encoding="utf-8") as f:
    json.dump(gdelt_codes, f, ensure_ascii=False, indent=2, sort_keys=True)

print(f"gdelt_country_codes_americas.json: {len(gdelt_codes)} entradas")
if missing:
    print("ADVERTENCIA - no encontrados en el geojson:", missing)
no_fips = [k for k, v in gdelt_codes.items() if not v["fips_10"]]
if no_fips:
    print("ADVERTENCIA - sin fips_10 (requieren código manual):", no_fips)

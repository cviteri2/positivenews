# Mapa Mundial de Noticias Positivas

Mapa político mundial interactivo. Hover/tap sobre un país muestra nombre,
bandera y población; un segundo tap o click abre una vista dividida con
datos curiosos del país (izquierda) y sus noticias positivas de la semana
(derecha).

El MVP cubre contenido (curiosidades + noticias) solo para los ~35 países
soberanos de América más un conjunto de territorios/dependencias no
soberanas (Puerto Rico, Guayana Francesa, islas caribeñas dependientes,
etc. — ver `data/gdelt_country_codes_americas.json`). El resto del mundo se
ve en el mapa desde el día uno, pero muestra "Próximamente".

## Arquitectura

Dos motores separados:

1. **Tarea programada semanal** (una sesión de Claude con su propia
   terminal, fuera de PythonAnywhere): consulta GDELT, filtra y redacta las
   noticias, y hace `POST` del resultado a `/api/ingest`. Ver
   `scripts/PIPELINE.md`.
2. **App Flask en PythonAnywhere** (`app.py`): sirve el mapa y los datos
   estáticos, y expone `/api/ingest` para recibir el JSON semanal.

PythonAnywhere free tier no tiene tareas programadas propias ni acceso
saliente a GDELT/Anthropic, pero sí puede recibir peticiones entrantes sin
restricción — por eso el trabajo pesado se hace afuera.

## Estructura del repo

```
app.py                                 Flask: sirve el mapa y /api/ingest
templates/index.html
static/js/map.js                       Leaflet + hover/click/split-view
static/css/style.css
static/world.geojson                   límites admin-0 (Natural Earth, ~10m simplificado)
data/countries_static.json             nombre/bandera/población, todo el mundo
data/curiosidades.json                 datos curiosos, solo países de América cubiertos
data/gdelt_country_codes_americas.json ISO-2 -> FIPS 10-4, países cubiertos
data/weekly/latest.json                noticias de la semana vigente
data/weekly/historico/                 copias archivadas por semana (histórico)
scripts/build_data.py                  regenera world.geojson + countries_static.json (manual, ~1x/año)
scripts/build_curiosidades.py          autoría de curiosidades.json (manual)
scripts/gdelt_query.py                 consulta GDELT DOC 2.0 (usado por el pipeline semanal)
scripts/post_ingest.py                 hace POST del JSON semanal a /api/ingest
scripts/PIPELINE.md                    instrucciones para la tarea programada
requirements.txt
.env.example                           documenta INGEST_SECRET sin exponer el valor real
```

## Desarrollo local

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
INGEST_SECRET=dev-secret FLASK_APP=app.py flask run
```

Abrir http://127.0.0.1:5000/

## Despliegue en PythonAnywhere

1. Hacer `git pull` en la consola de PythonAnywhere dentro del directorio del
   proyecto (despliegue por git ya configurado).
2. En la pestaña **Web**, sección **Environment variables**, configurar
   `INGEST_SECRET` con un valor secreto (nunca en el código versionado).
3. Confirmar que el WSGI file apunte a `app.app` (Flask app object) de este
   repo.
4. Recargar la web app desde el botón **Reload**.

El endpoint `/api/ingest` lee `data/weekly/latest.json` desde disco en cada
request — no hace falta recargar la app después de cada entrega semanal del
pipeline, solo después de cambios de código.

## Regenerar datos estáticos (población, fronteras)

`scripts/build_data.py` no corre en producción; es una utilidad manual para
cuando haga falta refrescar población/fronteras (ej. una vez al año). Espera
los GeoJSON crudos de Natural Earth (`ne_10m_admin_0_countries` y
`ne_10m_admin_0_map_units`) descargados en `/tmp`; ver comentarios en el
script para las URLs de origen.

## Fuera de alcance del MVP (fase 2+)

- Himno por país (audio con fuentes oficiales de gobierno, reproducción manual, nunca autoplay).
- Vista del archivo histórico navegable en el frontend (los datos ya se archivan desde el MVP).
- Categorías de noticias (ciencia, salud, comunidad, medioambiente).
- Expansión de cobertura de contenido más allá de América.

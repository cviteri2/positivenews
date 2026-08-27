# Pipeline semanal — instrucciones para la tarea programada

Este documento es la instrucción que debe seguir la sesión de Claude
programada semanalmente (tarea con su propia terminal, sin API key de
Anthropic separada — la sesión misma es el motor de curaduría).

## Objetivo

Producir `data/weekly/latest.json` (ver esquema abajo) con 3 a 5 noticias
positivas por país, para cada uno de los países/territorios en
`data/gdelt_country_codes_americas.json`, y entregarlo al sitio en producción
vía `POST /api/ingest`.

## Pasos

1. Cargar `data/gdelt_country_codes_americas.json` para obtener la lista de
   países/territorios cubiertos (ISO-2, nombre en español, código FIPS 10-4).

2. Para cada país:
   a. Ejecutar `scripts/gdelt_query.py --fips <FIPS> --nombre "<nombre ES>"`
      para traer los artículos candidatos (dos pasadas: por `sourcecountry` y
      por nombre del país, ambas con `tone>5`).
   b. Filtrar los candidatos, descartando:
      - Sátira o humor.
      - Contenido duplicado o reciclado (mismo hecho, múltiples medios, quedarse
        con la mejor versión).
      - Traducciones automáticas claramente defectuosas.
      - Cobertura que solo repite comunicados oficiales de un régimen sin
        fuentes independientes (riesgo de propaganda disfrazada de noticia
        positiva) — este es un criterio de calidad editorial, no solo de
        puntaje de tono, y requiere juicio caso por caso.
   c. Quedarse con 3 a 5 historias. Para cada una, redactar en español un
      resumen de 2 a 3 oraciones (no traducir literalmente el titular
      original — sintetizar el hecho), con el nombre del medio fuente y el
      enlace original.
   d. Si un país no tiene suficientes historias que pasen el filtro de
      calidad esa semana, es preferible entregar 1-2 historias sólidas (o
      ninguna) antes que rellenar con contenido dudoso. El frontend maneja
      con normalidad un país sin noticias esa semana.

3. Compilar todos los países en un único JSON con el esquema de
   `data/weekly/latest.json` (ver ejemplo ya versionado en el repo).

4. Enviar el resultado:
   `INGEST_SECRET=<secreto> python3 scripts/post_ingest.py --url https://positivenews.pythonanywhere.com/api/ingest --file <archivo.json>`

   El secreto NUNCA se versiona en git — se configura como variable de
   entorno en el entorno de ejecución de la tarea programada.

5. Registrar en el log de la sesión un resumen corto: cuántos países
   procesados, cuántas historias totales, cuántos artículos candidatos se
   descartaron y por qué categoría (sátira / duplicado / traducción /
   propaganda), para poder auditar sin revisar cada corrida a fondo.

## Calibración

La estrategia de doble pasada (sourcecountry + búsqueda por nombre) es un
punto de partida, no una certeza. Después de las primeras 2-3 corridas
reales, revisar:
- ¿Algún país trae sistemáticamente demasiado ruido (noticias irrelevantes o
  de baja calidad)? Ajustar el `tono-min` o afinar la consulta por nombre.
- ¿Algún país trae muy poca cobertura? Considerar agregar variantes del
  nombre (gentilicio, nombre corto/largo) o relajar el filtro de tono.

## Periodicidad

Por defecto la tarea corre cada 7 días. El intervalo es parametrizable
actualizando la expresión cron de la tarea programada — no hace falta
recrearla.

# -*- coding: utf-8 -*-
"""
Autoría única de data/curiosidades.json para los países/territorios de América
cubiertos por el MVP. No forma parte del pipeline semanal automatizado.
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# capital, idioma(s) principal(es), moneda, dato curioso (2-3 oraciones)
CURIOSIDADES = {
    "AG": ("Saint John's", "Inglés", "Dólar del Caribe Oriental",
        "Antigua y Barbuda tiene supuestamente 365 playas, una para cada día del año. "
        "Es una de las naciones con menor densidad de población del Caribe."),
    "AI": ("The Valley", "Inglés", "Dólar del Caribe Oriental",
        "Anguila es una isla de coral casi plana, sin ríos, famosa por sus playas de arena blanca "
        "y por no tener ningún semáforo en toda la isla."),
    "AR": ("Buenos Aires", "Español", "Peso argentino",
        "Argentina alberga el Aconcagua, la montaña más alta de América y del hemisferio sur, "
        "con 6.961 metros. El tango nació en los barrios portuarios de Buenos Aires a finales del siglo XIX."),
    "AW": ("Oranjestad", "Neerlandés, papiamento", "Florín arubeño",
        "Aruba está fuera del llamado 'cinturón de huracanes', lo que le da un clima seco y soleado "
        "casi todo el año, con apenas 20 pulgadas de lluvia anual."),
    "BB": ("Bridgetown", "Inglés", "Dólar de Barbados",
        "Barbados fue la primera nación caribeña en tener una liga organizada de cricket y es la tierra natal "
        "de la cantante Rihanna. Se convirtió en república en 2021, separándose de la monarquía británica."),
    "BM": ("Hamilton", "Inglés", "Dólar de Bermudas",
        "Bermudas no está en el Caribe sino en el Atlántico Norte. Es célebre por sus playas de arena rosada, "
        "coloreada por conchas microscópicas de foraminíferos."),
    "BO": ("Sucre (capital constitucional) / La Paz (sede de gobierno)", "Español, quechua, aimara y otras 34 lenguas oficiales",
        "Boliviano",
        "Bolivia tiene dos capitales y tiene el mayor salar del mundo, el Salar de Uyuni, que en época de lluvias "
        "se convierte en el espejo natural más grande del planeta."),
    "BR": ("Brasilia", "Portugués", "Real brasileño",
        "Brasil concentra cerca del 60% de la selva amazónica y es el único país de habla portuguesa de América. "
        "Su costa se extiende por más de 7.000 kilómetros de playas."),
    "BS": ("Nassau", "Inglés", "Dólar bahameño",
        "Bahamas está formado por más de 700 islas y cayos, aunque solo unas 30 están habitadas. "
        "Alberga el 'Dean's Blue Hole', uno de los agujeros azules submarinos más profundos del mundo."),
    "BZ": ("Belmopán", "Inglés", "Dólar beliceño",
        "Belice protege la segunda barrera de coral más grande del mundo después de la Gran Barrera australiana, "
        "y es el único país centroamericano donde el inglés es idioma oficial."),
    "CA": ("Ottawa", "Inglés, francés", "Dólar canadiense",
        "Canadá tiene la costa más larga del mundo, con más de 200.000 km, y alberga más lagos "
        "que el resto de países del mundo juntos."),
    "CL": ("Santiago", "Español", "Peso chileno",
        "Chile se extiende más de 4.300 km de norte a sur, apenas 350 km en su punto más ancho. "
        "El desierto de Atacama, el más árido del mundo, convive con glaciares patagónicos en el mismo país."),
    "CO": ("Bogotá", "Español", "Peso colombiano",
        "Colombia es el país con mayor diversidad de aves y orquídeas del planeta, y el segundo en biodiversidad "
        "total después de Brasil, a pesar de tener una fracción de su tamaño."),
    "CR": ("San José", "Español", "Colón costarricense",
        "Costa Rica abolió su ejército en 1948 y hoy genera más del 98% de su electricidad con fuentes renovables. "
        "Alberga cerca del 5% de la biodiversidad mundial."),
    "CU": ("La Habana", "Español", "Peso cubano",
        "Cuba es el archipiélago más grande del Caribe. La Habana Vieja, con su arquitectura colonial, "
        "es Patrimonio de la Humanidad por la UNESCO desde 1982."),
    "CW": ("Willemstad", "Neerlandés, papiamento", "Florín antillano neerlandés",
        "El casco histórico de Willemstad, con sus fachadas de colores vivos junto al mar, "
        "es Patrimonio de la Humanidad por la UNESCO."),
    "DM": ("Roseau", "Inglés", "Dólar del Caribe Oriental",
        "Dominica se conoce como la 'Isla de la Naturaleza del Caribe' por sus más de 365 ríos "
        "y sus bosques tropicales prácticamente intactos."),
    "DO": ("Santo Domingo", "Español", "Peso dominicano",
        "Santo Domingo es la ciudad más antigua fundada por europeos en América, de 1496, "
        "y conserva la primera catedral y universidad del continente."),
    "EC": ("Quito", "Español", "Dólar estadounidense",
        "Ecuador debe su nombre a la línea ecuatorial que lo atraviesa. Las Islas Galápagos, "
        "parte de su territorio, inspiraron a Charles Darwin la teoría de la evolución."),
    "FK": ("Stanley", "Inglés", "Libra malvinense",
        "Las Islas Malvinas albergan una de las mayores concentraciones de vida silvestre marina del Atlántico Sur, "
        "con grandes colonias de pingüinos."),
    "GD": ("Saint George's", "Inglés", "Dólar del Caribe Oriental",
        "Granada es conocida como la 'Isla de las Especias' por ser uno de los mayores productores mundiales "
        "de nuez moscada."),
    "GF": ("Cayena", "Francés", "Euro",
        "La Guayana Francesa alberga el Centro Espacial de Kourou, uno de los puertos espaciales más activos del mundo, "
        "elegido por su cercanía al ecuador."),
    "GL": ("Nuuk", "Groenlandés, danés", "Corona danesa",
        "Groenlandia es la isla no continental más grande del mundo, aunque más del 80% de su superficie "
        "está cubierta por una capa de hielo permanente."),
    "GP": ("Basse-Terre", "Francés", "Euro",
        "Guadalupe tiene forma de mariposa, formada por dos islas separadas por un estrecho canal de manglares, "
        "y alberga un volcán activo, La Soufrière."),
    "GT": ("Ciudad de Guatemala", "Español (y 24 lenguas mayas)", "Quetzal",
        "Guatemala fue el corazón de la civilización maya. Tikal, una de sus ciudades antiguas, "
        "es hoy Patrimonio de la Humanidad rodeado de selva."),
    "GY": ("Georgetown", "Inglés", "Dólar guyanés",
        "Guyana es el único país sudamericano con el inglés como idioma oficial y alberga las Cataratas Kaieteur, "
        "una de las cascadas de caída libre más altas del mundo."),
    "HN": ("Tegucigalpa", "Español", "Lempira",
        "Honduras protege la Barrera de Coral Mesoamericana en sus Islas de la Bahía, uno de los mejores destinos "
        "de buceo del Caribe."),
    "HT": ("Puerto Príncipe", "Francés, criollo haitiano", "Gourde",
        "Haití fue en 1804 la primera nación de América Latina en independizarse y la primera república "
        "liderada por personas negras libres en el mundo."),
    "JM": ("Kingston", "Inglés", "Dólar jamaiquino",
        "Jamaica es la cuna del reggae y del atletismo de velocidad mundial, hogar de leyendas como Usain Bolt. "
        "Sus Montañas Azules producen uno de los cafés más apreciados del mundo."),
    "KN": ("Basseterre", "Inglés", "Dólar del Caribe Oriental",
        "San Cristóbal y Nieves es el país soberano más pequeño de América, tanto en área como en población."),
    "KY": ("George Town", "Inglés", "Dólar caimanés",
        "Islas Caimán es uno de los principales destinos de buceo del mundo gracias a la visibilidad "
        "de sus aguas, con formaciones como 'Stingray City'."),
    "LC": ("Castries", "Inglés", "Dólar del Caribe Oriental",
        "Santa Lucía es la única nación del mundo cuyo nombre honra a una mujer, Santa Lucía de Siracusa. "
        "Sus icónicos picos gemelos, los Pitones, son Patrimonio de la Humanidad."),
    "MQ": ("Fort-de-France", "Francés", "Euro",
        "Martinica fue la tierra natal de Josefina de Beauharnais, futura emperatriz de Francia, "
        "y su Montaña Pelée protagonizó una de las erupciones volcánicas más estudiadas del siglo XX."),
    "MS": ("Little Bay (Plymouth quedó sepultada por un volcán)", "Inglés", "Dólar del Caribe Oriental",
        "Montserrat es conocida como la 'Esmeralda del Caribe' por su herencia irlandesa; "
        "es el único territorio fuera de Irlanda donde el Día de San Patricio es feriado oficial."),
    "MX": ("Ciudad de México", "Español", "Peso mexicano",
        "México es el país con más sitios Patrimonio de la Humanidad de América y el hogar original "
        "del chocolate, el chile, el maíz y el aguacate tal como se conocen hoy en el mundo."),
    "NI": ("Managua", "Español", "Córdoba",
        "Nicaragua es el país más grande de Centroamérica y alberga el Lago de Nicaragua, "
        "uno de los pocos lagos de agua dulce del mundo con tiburones."),
    "PA": ("Ciudad de Panamá", "Español", "Balboa (y dólar estadounidense)",
        "El Canal de Panamá conecta los océanos Atlántico y Pacífico y es uno de los mayores logros "
        "de ingeniería del siglo XX. Panamá es también el único lugar del mundo donde se puede ver el sol salir "
        "por el Pacífico y ponerse por el Atlántico."),
    "PE": ("Lima", "Español, quechua, aimara", "Sol peruano",
        "Perú alberga Machu Picchu, la ciudadela inca que nunca fue encontrada por los conquistadores españoles, "
        "y tiene una de las gastronomías más reconocidas del mundo."),
    "PR": ("San Juan", "Español, inglés", "Dólar estadounidense",
        "Puerto Rico alberga la bahía bioluminiscente de Mosquito Bay, una de las más brillantes del mundo, "
        "y El Yunque, el único bosque tropical del Sistema de Bosques Nacionales de EE. UU."),
    "PY": ("Asunción", "Español, guaraní", "Guaraní",
        "Paraguay es uno de los pocos países bilingües de América donde una lengua indígena, el guaraní, "
        "es idioma oficial hablado por la mayoría de la población."),
    "SR": ("Paramaribo", "Neerlandés", "Dólar surinamés",
        "Surinam es el país más pequeño de Sudamérica y uno de los más boscosos del mundo: "
        "más del 90% de su territorio está cubierto de selva tropical."),
    "SV": ("San Salvador", "Español", "Dólar estadounidense",
        "El Salvador es el país más pequeño de Centroamérica continental y fue el primero del mundo "
        "en adoptar el bitcoin como moneda de curso legal, en 2021."),
    "SX": ("Philipsburg", "Neerlandés, inglés", "Florín antillano neerlandés",
        "San Martín comparte su pequeña isla con territorio francés sin ninguna frontera física, "
        "algo único en el Caribe. Su aeropuerto Princess Juliana es famoso por los aviones que sobrevuelan la playa."),
    "TC": ("Cockburn Town", "Inglés", "Dólar estadounidense",
        "Islas Turcas y Caicos protegen la tercera barrera de coral más grande del mundo "
        "y son un santuario clave para tortugas marinas."),
    "TT": ("Puerto España", "Inglés", "Dólar de Trinidad y Tobago",
        "Trinidad y Tobago es cuna del steelpan (tambor de acero), el único instrumento musical acústico "
        "inventado en el siglo XX, y de su famoso carnaval."),
    "US": ("Washington D. C.", "Inglés (de facto)", "Dólar estadounidense",
        "Estados Unidos alberga el Parque Nacional Yellowstone, el primer parque nacional del mundo, "
        "establecido en 1872, y tiene el mayor número de premios Nobel de ciencia de cualquier país."),
    "UY": ("Montevideo", "Español", "Peso uruguayo",
        "Uruguay fue el primer país de América en legalizar el matrimonio igualitario y la producción "
        "y venta regulada de cannabis, y genera más del 90% de su electricidad con fuentes renovables."),
    "VC": ("Kingstown", "Inglés", "Dólar del Caribe Oriental",
        "San Vicente y las Granadinas está formado por una isla principal y 32 islas e islotes más pequeños, "
        "muchos de ellos destinos de yates de fama mundial."),
    "VE": ("Caracas", "Español", "Bolívar",
        "Venezuela alberga el Salto Ángel, la catarata más alta del mundo con 979 metros de caída ininterrumpida, "
        "ubicada en el Parque Nacional Canaima."),
    "VG": ("Road Town", "Inglés", "Dólar estadounidense",
        "Islas Vírgenes Británicas son consideradas la capital mundial de la navegación a vela "
        "por sus aguas protegidas y vientos constantes."),
    "VI": ("Charlotte Amalie", "Inglés", "Dólar estadounidense",
        "Islas Vírgenes de los Estados Unidos albergan el Parque Nacional Virgin Islands, "
        "que protege gran parte de la isla de Saint John y sus arrecifes de coral."),
}

gdelt = json.load(open(os.path.join(BASE, "data", "gdelt_country_codes_americas.json"), encoding="utf-8"))

missing = sorted(set(gdelt) - set(CURIOSIDADES))
extra = sorted(set(CURIOSIDADES) - set(gdelt))
if missing:
    raise SystemExit(f"Faltan curiosidades para: {missing}")
if extra:
    raise SystemExit(f"Hay curiosidades sobrantes para códigos no cubiertos: {extra}")

out = {}
for iso2, (capital, idioma, moneda, dato) in CURIOSIDADES.items():
    out[iso2] = {
        "capital": capital,
        "idioma": idioma,
        "moneda": moneda,
        "dato_curioso": dato,
    }

with open(os.path.join(BASE, "data", "curiosidades.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2, sort_keys=True)

print(f"curiosidades.json: {len(out)} países/territorios")

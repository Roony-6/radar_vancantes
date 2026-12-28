from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RUTA_DB = RAIZ / "data" / "radar.db"

URL_BUSQUEDA = "https://www.getonbrd.com/api/v0/search/jobs"
TERMINOS = ["data", "machine learning", "ai", "IA", "inteligencia artificial"]
EXPAND = '["company","seniority","modality","location_regions","location_tenants","tags"]'

BLOQUES = ["p", "div", "li", "br", "h1", "h2", "h3", "h4","blockquote", "pre"] #Etiquetas de bloque en las vacantes (para hacer limpieza)

SECCIONES = { #Secciones que estan contenidas entre bloques que son de interes para la limpieza
    "projects": "PROYECTO",
    "functions": "FUNCIONES",
    "description": "REQUISITOS",
    "desirable": "DESEABLES",
    "benefits": "CONDICIONES",
}

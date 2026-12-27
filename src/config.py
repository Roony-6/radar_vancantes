from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RUTA_DB = RAIZ / "data" / "radar.db"

URL_BUSQUEDA = "https://www.getonbrd.com/api/v0/search/jobs"
TERMINOS = ["data", "machine learning", "ai", "IA", "inteligencia artificial"]
EXPAND = '["company","seniority","modality","location_regions","location_tenants","tags"]'
import json
import random

from config import RAIZ
from db import conectar
from texto import construir_texto

CATEGORIAS = ("Data Science / Analytics", "Machine Learning & AI", "Programming")
CANTIDAD = 60
SALIDA = RAIZ / "data" / "muestra.json"


def exportar():
    if SALIDA.exists():
        print("La muestra ya existe; no la cambio.")
        return

    con = conectar()
    filas = con.execute("""
        SELECT id, vacant_raw
        FROM vacantes
        WHERE json_extract(vacant_raw, '$.attributes.category_name') IN (?, ?, ?)
        ORDER BY id
    """, CATEGORIAS).fetchall()
    con.close()

    random.seed(42)
    elegidas = random.sample(filas, CANTIDAD)

    muestra = []
    for vacante_id, raw in elegidas:
        texto = construir_texto(json.loads(raw))
        muestra.append({"vacante_id": vacante_id, "texto": texto})

    SALIDA.write_text(
        json.dumps(muestra, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Exportadas {len(muestra)} vacantes")


if __name__ == "__main__":
    exportar()
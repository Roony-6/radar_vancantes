import hashlib
import time
import json 

from config import RAIZ
from db import conectar,ya_extraida, guardar_extraccion,crear_tablas
from llm import MODELO,extraer


PROMPT_VERSION = "v1" 

def calcular_hash(texto):
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()

def procesar(con, vacante):
    texto = vacante["texto"]
    clave = (vacante["vacante_id"], calcular_hash(texto), PROMPT_VERSION, MODELO)

    if ya_extraida(con, *clave):
        return "SALTADA"

    try:
        inicio = time.perf_counter()
        resultado, uso = extraer(texto)
        latencia_ms = int((time.perf_counter() - inicio) * 1000)
    except Exception as e:
        guardar_extraccion(con, *clave, estado="ERROR", error=str(e))
        return "ERROR"

    guardar_extraccion(
        con, *clave,
        estado="OK",
        resultado_json=resultado.model_dump_json(),
        tokens_entrada=uso.prompt_token_count,
        tokens_salida=uso.candidates_token_count,
        latencia_ms=latencia_ms,
    )
    return "OK"

if __name__ == "__main__":
    muestra = json.loads((RAIZ / "data" / "muestra.json").read_text(encoding="utf-8"))
    con = conectar()
    crear_tablas(con)

    for i, vacante in enumerate(muestra[:59], start=1):
        estado = procesar(con, vacante)
        con.commit()
        print(f"{i}. Vacante {vacante['vacante_id']}: {estado}")
        if estado != "SALTADA":
            time.sleep(4)

    con.close()
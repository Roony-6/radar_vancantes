import httpx
import time
from db import conectar, crear_tablas, guardar_vacante


def recibir_datos(url: str, parametros: dict) -> dict | list | None:
    try:
        res = httpx.get(url, params=parametros, timeout=10.0)
        res.raise_for_status()
    except httpx.HTTPStatusError as e:
        print(f"HTTP error {e.response.status_code}: {e}")
        return None
    except httpx.RequestError as e:
        print(f"Request error: {e}")
        return None

    try:
        return res.json()
    except ValueError as e:
        print(f"Error al decodificar JSON: {e}")
        return None
    
def get_titulos(res,vacantes:list) -> None:
    if res is not None:
        for vac in res["data"]:
            vacantes.append(vac["attributes"]["title"])
    
    
def recolectar_vacantes(url: str, termino: str, por_pagina: int = 100) -> list:
    vacantes = []
    pagina = 1
    total_paginas = 1  

    while pagina <= total_paginas:
        parametros = {"query": termino, "per_page": por_pagina, "page": pagina}
        datos = recibir_datos(url=url, parametros=parametros)

        if datos is None:
            print(f"Falló la página {pagina}. La lista está incompleta.")
            break

        vacantes.extend(datos["data"])
        total_paginas = datos["meta"]["total_pages"]
        print(f"Página {pagina} de {total_paginas}: llevo {len(vacantes)}")

        pagina += 1
        if pagina <= total_paginas:
            time.sleep(1)

    return vacantes
    
    
if __name__ == "__main__":
    urlendpoint = "https://www.getonbrd.com/api/v0/search/jobs"
    #termino = input("Puesto o área que quieres buscar: \n")
    TERMINOS = ["data","machine learning", "ai", "ai engineer", "inteligencia artificial"]
    
    
    con = conectar()
    crear_tablas(conexion=con)
    
    vacantes = []
    for termino in TERMINOS:
        vacantes.extend( recolectar_vacantes(url=urlendpoint, termino=termino))
        ids_distintos = {vac["id"] for vac in vacantes}
        print("Total:", len(vacantes))
        print("Ids distintos:", len(ids_distintos))
    
    
    for vac in vacantes:
        guardar_vacante(conexion=con, vacante=vac)
    
    con.commit()
    print("En la base:", con.execute("SELECT COUNT(*) FROM vacantes").fetchone()[0])
    print("-"*50)
    for categoria, total in con.execute("""
                                        SELECT json_extract(vacant_raw, '$.attributes.category_name') AS categoria,
                                                COUNT(*) AS total
                                                FROM vacantes
                                                GROUP BY categoria
                                                ORDER BY total DESC;
                                        """):
        print(categoria, total)
    
    con.close()
    
    
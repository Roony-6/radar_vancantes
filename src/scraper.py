import httpx
import time
from db import conectar, crear_tablas, guardar_vacante, contar_vacantes, registrar_run
from config import URL_BUSQUEDA, TERMINOS, EXPAND

def recibir_datos(url: str, parametros: dict) -> dict | list | None:
    '''
    Realiza una petición GET a la API de Get on Board y devuelve el JSON.
    
    '''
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
    
    
def recolectar_vacantes(url: str, termino: str, por_pagina: int = 100) -> tuple[list, bool]:
    '''
    Recolecta todas las páginas de vacantes para un término de búsqueda
    Itera sobre cada paginacion de la llmada de la api
    '''
    vacantes = []
    completa = True
    pagina = 1
    total_paginas = 1  

    while pagina <= total_paginas:
        parametros = {"query": termino,
                      "per_page": por_pagina,
                      "page": pagina,
                      "expand": EXPAND}
        datos = recibir_datos(url=url, parametros=parametros)

        if datos is None:
            print(f"Falló la página {pagina}. La lista está incompleta.")
            completa = False
            break

        vacantes.extend(datos["data"])
        total_paginas = datos["meta"]["total_pages"]
        print(f"Página {pagina} de {total_paginas}: llevo {len(vacantes)}")

        pagina += 1
        if pagina <= total_paginas:
            time.sleep(1)

    return vacantes, completa
    
    
if __name__ == "__main__":
    con = conectar()
    crear_tablas(conexion=con)

    for termino in TERMINOS:
        antes = contar_vacantes(con)
        vacantes, completa = recolectar_vacantes(url=URL_BUSQUEDA, termino=termino)

        for vac in vacantes:
            guardar_vacante(conexion=con, vacante=vac)

        nuevas = contar_vacantes(con) - antes
        registrar_run(con, termino, len(vacantes), nuevas, completa)
        con.commit()
        print(f"{termino}: {len(vacantes)} encontradas, {nuevas} nuevas")
        time.sleep(1)

    print("En la base:", contar_vacantes(con))
    con.close()
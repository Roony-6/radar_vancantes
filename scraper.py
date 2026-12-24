import os 
import httpx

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
    for vac in res["data"]:
            vacantes.append(vac["attributes"]["title"])
    
    
    
    
    
    
    
if __name__ == "__main__":
    urlendpoint = "https://www.getonbrd.com/api/v0/search/jobs"
    puesto_in= input("PUesto o area de la que quieres buscar vacantes: \n")

    parametros = {"query":puesto_in,"per_page":5, "page":1}
    vacantes = []
    r =recibir_datos(url=urlendpoint, parametros=parametros)
    
    get_titulos(res=r,vacantes=vacantes)
    print(vacantes)
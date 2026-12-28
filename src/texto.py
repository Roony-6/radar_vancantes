from bs4 import BeautifulSoup
import json
from db import conectar


def obtener_datos(vacante):
    
    soup = BeautifulSoup(vacante["attributes"]["description"], "html.parser")
    
    datos = soup.find("div").text
    return datos
    
    
if __name__ == "__main__":
    con = conectar()
    fila = con.execute(
    "SELECT vacant_raw FROM vacantes ORDER BY vista_en DESC LIMIT 1"
    ).fetchone()
    vacante = json.loads(fila[0])
    print(obtener_datos(vacante=vacante))
    
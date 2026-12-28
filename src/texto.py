from bs4 import BeautifulSoup
import json
from db import conectar
from config import BLOQUES
from config import SECCIONES


def limpiar_html(html):
    if not html:                                # vacío o None
        return ""

    sopa = BeautifulSoup(html, "html.parser")

    for etiqueta in sopa.find_all(BLOQUES):     
        if etiqueta.name == "br":
            etiqueta.replace_with("\n")         
        else:
            etiqueta.append("\n")               

    texto = sopa.get_text()                     

    limpias = []                                
    for linea in texto.splitlines():
        linea = linea.strip()                   
        if linea:                               
            limpias.append(linea)

    return "\n".join(limpias)                   

def obtener_nombres(relacion):
    nombres = []
    for elemento in relacion["data"]:
        nombres.append(elemento["attributes"]["name"])
    return ", ".join(nombres)

def construir_texto(vacante):
    atributos = vacante["attributes"]
    partes = [
        f"TÍTULO: {atributos['title']}",
        f"MODALIDAD: {atributos['remote_modality']}",
        f"PAÍSES: {', '.join(atributos['countries'])}",
    ]

    regiones = obtener_nombres(atributos["location_regions"])
    if regiones:
        partes.append(f"REGIONES: {regiones}")
    paises_candidatos = obtener_nombres(atributos["location_tenants"])
    if paises_candidatos:
        partes.append(f"PAISES CANDIDATOS: {paises_candidatos}")
        
    for seccion, nombre in SECCIONES.items():
        texto = limpiar_html(vacante['attributes'][seccion])
        if texto:
            partes.append(f"{nombre} :\n{texto}")
    return "\n\n".join(partes)    

        
if __name__ == "__main__":
    
    con = conectar()
    for i, fila in enumerate(con.execute(
    "SELECT vacant_raw FROM vacantes ORDER BY vista_en DESC LIMIT 5"
    ).fetchall()):
        
    
        vacante = json.loads(fila[0])
        print(f"---"*50)
        print(f"VACANTE: {i}")
        
        print(construir_texto(vacante))
    con.close()
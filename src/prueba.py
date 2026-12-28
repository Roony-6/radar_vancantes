import json
from collections import Counter
from bs4 import BeautifulSoup
from db import conectar
from consultas import ejecutar
from pprint import pprint
#from consultas import consulta2, consulta3

def mostrar_una_vacante(con):
    fila = con.execute(
    "SELECT vacant_raw FROM vacantes "
    ).fetchone()
    vacante = json.loads(fila[0])
    pprint(vacante,sort_dicts=False, indent=1,width=80)
    return vacante

def obtener_atributos(vacante):
    atributos = tuple(vacante['attributes'].keys())
    print(atributos)
    return atributos
    
def conteo(con):
    PARTES = ["projects", "functions", "description", "desirable", "benefits"]
    conteo = Counter()
    for (raw,) in con.execute("SELECT vacant_raw FROM vacantes"):
        atributos = json.loads(raw)["attributes"]
        for parte in PARTES:
            sopa = BeautifulSoup(atributos[parte] or "", "html.parser")
            conteo.update(etiqueta.name for etiqueta in sopa.find_all(True))
    ETIQUETAS=[]
    for etiqueta, total in conteo.most_common():
        print(etiqueta, total)
        ETIQUETAS.append(etiqueta)
        
    return ETIQUETAS
    
    
if __name__ == "__main__":
    
    con = conectar()
    vacante = mostrar_una_vacante(con)
    print("-"*100)
    for atributo in obtener_atributos(vacante=vacante):
        print(atributo,'\t\t', ' | ', type(vacante['attributes'][atributo]))


    PARTES = ["projects", "functions", "description", "desirable", "benefits"]

    con = conectar()
    conteo = Counter()
    for (raw,) in con.execute("SELECT vacant_raw FROM vacantes"):
        atributos = json.loads(raw)["attributes"]
        for parte in PARTES:
            sopa = BeautifulSoup(atributos[parte] or "", "html.parser")
            conteo.update(etiqueta.name for etiqueta in sopa.find_all(True))
    con.close()

    for etiqueta, total in conteo.most_common():
        print(etiqueta, total)

    
    
    
    
#con = conectar()
#fila = con.execute(
#    "SELECT vacant_raw FROM vacantes ORDER BY vista_en DESC LIMIT 5"
#).fetchone()
#vacante = json.loads(fila[0])
#print(json.dumps(vacante, indent=2, ensure_ascii=False))
#con.close()
#
##consulta2(con=con)
#
#
##Vacantes por seniority.
#
##print(vacante["attributes"]["seniority"])
#print("-"*50)
#pprint(vacante, sort_dicts=False,width=80)
##consulta3(con=con)
#
import json
from db import conectar
from pprint import pprint
#from consultas import consulta2, consulta3

con = conectar()
fila = con.execute(
    "SELECT vacant_raw FROM vacantes ORDER BY vista_en DESC LIMIT 1"
).fetchone()
vacante = json.loads(fila[0])
print(json.dumps(vacante, indent=2, ensure_ascii=False))
con.close()

#consulta2(con=con)

#Vacantes por seniority.

#print(vacante["attributes"]["seniority"])
print("-"*50)
pprint(vacante, sort_dicts=False,width=80)
#consulta3(con=con)
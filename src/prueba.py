import json
from db import conectar
#from consultas import consulta2, consulta3

con = conectar()
fila = con.execute(
    "SELECT vacant_raw FROM vacantes ORDER BY vista_en DESC LIMIT 1"
).fetchone()
vacante = json.loads(fila[0])
print(json.dumps(vacante["attributes"]["company"], indent=2, ensure_ascii=False))
con.close()

#consulta2(con=con)

#Vacantes por seniority. Imprime primero vacante["attributes"]["seniority"] y encuentra la ruta. Probablemente se parece a la de empresa.
print(vacante["attributes"]["seniority"])
#consulta3(con=con)
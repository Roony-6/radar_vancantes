from db import conectar

def ejecutar(con, titulo, sentencia_sql):
        print(f"\n{titulo}")
        for fila in con.execute(sentencia_sql):
                print(*fila, sep=" | ")

def contar_por_empresa(con):
        sentencia = """
        SELECT json_extract(vacant_raw, '$.attributes.company.data.attributes.name') 
        AS empresa,
        COUNT (*) AS total
        FROM vacantes
        GROUP BY empresa
        ORDER BY total DESC
        LIMIT 10;        
        """
        
        ejecutar(con, "Vacantes por empresa",sentencia_sql=sentencia)
        

if __name__ == "__main__":
    con = conectar()
    contar_por_empresa(con)
    con.close()
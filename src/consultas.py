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
        
def contar_por_categoria(con):
        sentencia = """
        SELECT json_extract(vacant_raw,'$.attributes.category_name') AS categoria,
        COUNT (*) AS total
        FROM vacantes
        GROUP BY categoria
        ORDER BY total DESC;        
        """
        ejecutar(con,"Vacantes por cateria", sentencia_sql=sentencia)
        
def contar_por_seniority(con):
        sentencia = """
        SELECT json_extract(vacant_raw,'$.attributes.seniority.data.attributes.name') AS seniority,
        COUNT (*) AS total
        FROM vacantes
        GROUP BY seniority
        ORDER BY total DESC;
        """
        ejecutar(con,"Vacantes por seniority",sentencia_sql=sentencia)
def porcentaje_salario(con):
        sentencia = """
        SELECT COUNT(*) AS total,
        COUNT(salario_min) AS con_salario,
        ROUND(100.0 * COUNT(salario_min) / COUNT(*), 1) AS porcentaje
        FROM vacantes;
        """
        ejecutar(con=con, titulo="Porcentaje de vancantes con salario publicado", sentencia_sql=sentencia)
        
def v_publicadas_por_semana(con):
        sentencia = """
        SELECT strftime('%Y-%W', publicada_en) AS semana,
        COUNT(*) AS total
        FROM vacantes
        GROUP BY semana
        ORDER BY semana DESC
        LIMIT 10;
        """
        ejecutar(con=con,titulo= "Vacantes publicadas por semana",sentencia_sql= sentencia ) 

def ver_corridas(con):
    sentencia = """
    SELECT termino, ejecutado_en, encontradas, nuevas, completa
    FROM runs_ingesta
    ORDER BY id DESC
    LIMIT 15;
    """
    ejecutar(con, "Ver las corridas del scraper", sentencia_sql=sentencia)


if __name__ == "__main__":
    con = conectar()
    contar_por_empresa(con)
    contar_por_categoria(con)
    contar_por_seniority(con)
    porcentaje_salario(con)
    v_publicadas_por_semana(con)
    ver_corridas(con)
    con.close()
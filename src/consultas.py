
def consultas(con):
    for categoria, total in con.execute("""
                                            SELECT json_extract(vacant_raw, '$.attributes.category_name') AS categoria,
                                                    COUNT(*) AS total
                                                    FROM vacantes
                                                    GROUP BY categoria
                                                    ORDER BY total DESC;
                                            """):
            print(categoria, total)
        
#
#def consulta2(con):
#        con.execute("""SELECT json_extract(vacante_raw, '$.attributes.company.data.attributes.name') AS empresa,
#                        COUNT(*) AS total
#                        FROM vacantes
#                        GROUP BY empresa
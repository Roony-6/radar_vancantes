
def consultas(con):
    for categoria, total in con.execute("""
                                            SELECT json_extract(vacant_raw, '$.attributes.category_name') AS categoria,
                                                    COUNT(*) AS total
                                                    FROM vacantes
                                                    GROUP BY categoria
                                                    ORDER BY total DESC;
                                            """):
            print(categoria, total)
        
import json
import sqlite3
from datetime import datetime, timezone
from config import RUTA_DB

def conectar():
    conexion = sqlite3.connect(RUTA_DB)
    return conexion

def crear_tablas(conexion):
    
    conexion.execute("""
                     CREATE TABLE IF NOT EXISTS vacantes(
                         id INTEGER PRIMARY KEY,
                         fuente TEXT NOT NULL,
                         external_id TEXT NOT NULL,
                         titulo TEXT NOT NULL,
                         url TEXT NOT NULL,
                         publicada_en TEXT,
                         salario_min REAL,
                         salario_max REAL,
                         vacant_raw TEXT NOT NULL,
                         capturada_en TEXT NOT NULL,
                         vista_en TEXT NOT NULL,
                         
                         CONSTRAINT exid_fuente UNIQUE (fuente, external_id)
                     )
                     """)
    conexion.execute("""
                    CREATE TABLE IF NOT EXISTS runs_ingesta(
                    id INTEGER PRIMARY KEY,
                    termino TEXT NOT NULL,
                    ejecutado_en TEXT NOT NULL,
                    encontradas INTEGER NOT NULL,
                    nuevas INTEGER NOT NULL,
                    completa INTEGER NOT NULL
                    )
    """)
    
def guardar_vacante(conexion, vacante):
    atributos = vacante["attributes"]
    ahora = datetime.now(timezone.utc).isoformat()

    publicada_en = None
    if atributos["published_at"] is not None:
        publicada_en = datetime.fromtimestamp(
            atributos["published_at"], timezone.utc
        ).isoformat()

    valores = (
        "getonboard",
        vacante["id"],
        atributos["title"],
        vacante["links"]["public_url"],
        publicada_en,
        atributos["min_salary"],
        atributos["max_salary"],
        json.dumps(vacante, ensure_ascii=False),
        ahora,
        ahora,
    )

    conexion.execute("""
        INSERT INTO vacantes (
            fuente, external_id, titulo, url, publicada_en,
            salario_min, salario_max, vacant_raw, capturada_en, vista_en
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT (fuente, external_id) DO UPDATE SET
            titulo = excluded.titulo,
            url = excluded.url,
            publicada_en = excluded.publicada_en,
            salario_min = excluded.salario_min,
            salario_max = excluded.salario_max,
            vacant_raw = excluded.vacant_raw,
            vista_en = excluded.vista_en
    """, valores)

def registrar_run(conexion, termino, encontradas, nuevas, completa):
    ahora = datetime.now(timezone.utc).isoformat()

    conexion.execute("""
        INSERT INTO runs_ingesta (termino, ejecutado_en, encontradas, nuevas, completa)
        VALUES (?, ?, ?, ?, ?)
    """, (termino, ahora, encontradas, nuevas, completa))    
    
def contar_vacantes(conexion):
    return conexion.execute("SELECT COUNT(*) FROM vacantes").fetchone()[0]

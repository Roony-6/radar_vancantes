import json
import sqlite3
from datetime import datetime, timezone
from config import RUTA_DB

import hashlib

def conectar():
    conexion = sqlite3.connect(RUTA_DB)
    return conexion

def crear_tablas(conexion):
    
    #creamos tabla vacantes 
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
    #creamos tabla de registro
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
    #creamos tabla de vacantes estructuradas (extraidas por llm)
    conexion.execute("""
                     CREATE TABLE IF NOT EXISTS vacantes_extraidas (
                     id INTEGER PRIMARY KEY,
                     vacante_id INTEGER NOT NULL REFERENCES vacantes(id),
                     hash_texto TEXT NOT NULL,        -- huella 
                     prompt_version TEXT NOT NULL,
                     modelo TEXT NOT NULL,
                     estado TEXT NOT NULL CHECK (estado IN ('OK', 'ERROR')),
                     error TEXT,
                     resultado_json TEXT,             -- respuesta validada
                     tokens_entrada INTEGER,
                     tokens_salida INTEGER,
                     latencia_ms INTEGER,
                     extraido_en TEXT NOT NULL,
                     UNIQUE (vacante_id, hash_texto, prompt_version, modelo)
                     );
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
                        vista_en = excluded.vista_en""",
                    
                    valores)

def registrar_run(conexion, termino, encontradas, nuevas, completa):
    ahora = datetime.now(timezone.utc).isoformat()

    conexion.execute("""
        INSERT INTO runs_ingesta (termino, ejecutado_en, encontradas, nuevas, completa)
        VALUES (?, ?, ?, ?, ?)
    """, (termino, ahora, encontradas, nuevas, completa))    
    
def contar_vacantes(conexion):
    return conexion.execute("SELECT COUNT(*) FROM vacantes").fetchone()[0]

def ya_extraida(conexion, vacante_id, hash_texto, prompt_version, modelo):
    fila = conexion.execute("""
        SELECT 1 FROM vacantes_extraidas
        WHERE vacante_id = ? AND hash_texto = ?
          AND prompt_version = ? AND modelo = ?
          AND estado = 'OK'
    """, (vacante_id, hash_texto, prompt_version, modelo)).fetchone()
    return fila is not None

def guardar_extraccion(conexion, vacante_id, hash_texto, prompt_version, modelo,
                       estado, resultado_json=None, error=None,
                       tokens_entrada=None, tokens_salida=None, latencia_ms=None):
    ahora = datetime.now(timezone.utc).isoformat()

    conexion.execute("""
        INSERT INTO vacantes_extraidas (
            vacante_id, hash_texto, prompt_version, modelo, estado,
            resultado_json, error, tokens_entrada, tokens_salida,
            latencia_ms, extraido_en
        )
        VALUES (?,?,?,?,?,?,?,?,?,?,?)
        ON CONFLICT (vacante_id, hash_texto, prompt_version, modelo) DO UPDATE SET
            estado = excluded.estado,
            resultado_json = excluded.resultado_json,
            error = excluded.error,
            tokens_entrada = excluded.tokens_entrada,
            tokens_salida = excluded.tokens_salida,
            latencia_ms = excluded.latencia_ms,
            extraido_en = excluded.extraido_en
    """, (vacante_id,hash_texto, prompt_version, modelo,estado,resultado_json,error,tokens_entrada,tokens_salida,latencia_ms,ahora))
    
if __name__ == "__main__":
    con = conectar()
    crear_tablas(con)
    clave = (33, "abc", "prueba", "ninguno")

    print(ya_extraida(con, *clave))
    guardar_extraccion(con, *clave, estado="ERROR", error="503")
    print(ya_extraida(con, *clave))
    guardar_extraccion(con, *clave, estado="OK", resultado_json="{}")
    print(ya_extraida(con, *clave))

    con.rollback()
    con.close()
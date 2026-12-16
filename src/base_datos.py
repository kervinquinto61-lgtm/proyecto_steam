import os
import sqlite3


def guardar_en_sqlite(df, ruta_db="output/steam.db"):
    os.makedirs(os.path.dirname(ruta_db), exist_ok=True)
    conn = sqlite3.connect(ruta_db)
    cur = conn.cursor()

    # Activar llaves en SQLite
    cur.execute("PRAGMA foreign_keys = ON;")

    cur.execute("""
        CREATE TABLE IF NOT EXISTS generos (
            id_genero INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL UNIQUE
        );
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS juegos (
            id_juego INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL UNIQUE,
            id_genero INTEGER NOT NULL,
            precio_usd REAL NOT NULL CHECK (precio_usd > 0),
            descuento_pct REAL DEFAULT 0,
            precio_final REAL NOT NULL,
            resenas_pct REAL NOT NULL,
            horas_promedio REAL NOT NULL CHECK (horas_promedio > 0),
            indice_rentabilidad REAL NOT NULL,
            FOREIGN KEY (id_genero) REFERENCES generos(id_genero)
        );
    """)

    for _, fila in df.iterrows():
        cur.execute("INSERT OR IGNORE INTO generos (nombre) VALUES (?);", (fila["genero"],))
        cur.execute("SELECT id_genero FROM generos WHERE nombre = ?;", (fila["genero"],))
        id_genero = cur.fetchone()[0]

        cur.execute("""
            INSERT OR REPLACE INTO juegos (
                titulo, id_genero, precio_usd, descuento_pct,
                precio_final, resenas_pct, horas_promedio, indice_rentabilidad
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?);
        """, (
            fila["titulo"],
            id_genero,
            float(fila["precio_usd"]),
            float(fila["descuento_pct"]),
            float(fila["precio_final"]),
            float(fila["resenas_positivas_pct"]),
            float(fila["horas_promedio"]),
            float(fila["indice_rentabilidad"]),
        ))

    conn.commit()
    conn.close()
    return ruta_db


def consultar_resumen_sql(ruta_db="output/steam.db"):
    conn = sqlite3.connect(ruta_db)
    cur = conn.cursor()

    # Consulta con JOIN 
    cur.execute("""
        SELECT g.nombre, COUNT(j.id_juego) AS total, ROUND(AVG(j.precio_final), 2) AS promedio_usd
        FROM juegos j
        INNER JOIN generos g ON j.id_genero = g.id_genero
        GROUP BY g.nombre
        ORDER BY total DESC;
    """)
    resultados = cur.fetchall()
    conn.close()
    return resultados
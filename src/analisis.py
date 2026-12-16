import pandas as pd
import numpy as np
from typing import Dict


def cargar_y_limpiar(ruta_csv: str) -> pd.DataFrame:
    """Carga el CSV con pandas, elimina duplicados, nulos y valores inválidos,
    y genera nuevas métricas usando operaciones vectorizadas con numpy."""
    df = pd.read_csv(ruta_csv)
    df = df.drop_duplicates(subset=["titulo"])
    df = df.dropna()

    df = df[(df["precio_usd"] > 0) & (df["horas_promedio"] > 0)].copy()

    df["precio_final"] = np.round(df["precio_usd"] * (1 - df["descuento_pct"] / 100), 2)
    df["indice_rentabilidad"] = np.round(
        (df["horas_promedio"] * (df["resenas_positivas_pct"] / 100)) / df["precio_final"],
        2
    )

    return df.reset_index(drop=True)


def resumen_por_genero(df: pd.DataFrame) -> pd.DataFrame:
    """Agrupa estadísticas descriptivas clave por género de videojuego."""
    return df.groupby("genero").agg(
        cantidad_juegos=("titulo", "count"),
        precio_promedio_usd=("precio_final", "mean"),
        resenas_promedio_pct=("resenas_positivas_pct", "mean"),
        rentabilidad_promedio=("indice_rentabilidad", "mean")
    ).round(2)


def estadisticas_globales(df: pd.DataFrame) -> Dict[str, float]:
    """Calcula métricas estadísticas generales usando NumPy."""
    precios = df["precio_final"].to_numpy()
    rentabilidades = df["indice_rentabilidad"].to_numpy()

    return {
        "precio_medio": round(float(np.mean(precios)), 2),
        "precio_mediana": round(float(np.median(precios)), 2),
        "desviacion_precio": round(float(np.std(precios)), 2),
        "rentabilidad_maxima": round(float(np.max(rentabilidades)), 2),
        "rentabilidad_promedio": round(float(np.mean(rentabilidades)), 2),
    }

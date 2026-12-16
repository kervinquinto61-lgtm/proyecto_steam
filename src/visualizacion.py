import os
from datetime import datetime
import matplotlib.pyplot as plt
import pandas as pd


def _obtener_fechas():
    ahora = datetime.now()
    fecha_archivo = ahora.strftime("%Y-%m-%d_%H-%M-%S")
    fecha_visible = ahora.strftime("%d/%m/%Y %H:%M")
    return fecha_archivo, fecha_visible


def graficar_rentabilidad(df: pd.DataFrame, carpeta_salida: str = "output") -> None:
    """Genera un gráfico de barras horizontales con el ranking de rentabilidad y fecha."""
    os.makedirs(carpeta_salida, exist_ok=True)
    fecha_archivo, fecha_visible = _obtener_fechas()
    ruta_salida = os.path.join(carpeta_salida, f"rentabilidad_steam_{fecha_archivo}.png")

    df_ord = df.sort_values(by="indice_rentabilidad", ascending=True)

    plt.figure(figsize=(10, 6))
    plt.barh(df_ord["titulo"], df_ord["indice_rentabilidad"], color="#1b2838", edgecolor="#66c0f4")
    plt.xlabel("Índice de Rentabilidad (Horas ponderadas por USD)")
    plt.title(f"Relación Calidad-Precio en el Catálogo de Steam\n(Generado el {fecha_visible})")
    plt.grid(axis="x", linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig(ruta_salida, dpi=150)
    plt.close()
    print(f"Gráfico de rentabilidad guardado en: {ruta_salida}")


def graficar_precio_vs_resenas(df: pd.DataFrame, carpeta_salida: str = "output") -> None:
    """Genera un gráfico de dispersión comparando precio final vs porcentaje de reseñas con fecha."""
    os.makedirs(carpeta_salida, exist_ok=True)
    fecha_archivo, fecha_visible = _obtener_fechas()
    ruta_salida = os.path.join(carpeta_salida, f"precio_vs_resenas_{fecha_archivo}.png")

    plt.figure(figsize=(9, 5))
    for genero, grupo in df.groupby("genero"):
        plt.scatter(
            grupo["precio_final"],
            grupo["resenas_positivas_pct"],
            label=genero,
            s=80,
            alpha=0.85
        )

    plt.xlabel("Precio Final (USD)")
    plt.ylabel("Reseñas Positivas (%)")
    plt.title(f"Precio Final vs. Calificación de Usuarios por Género\n(Generado el {fecha_visible})")
    plt.legend(title="Género")
    plt.grid(True, linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig(ruta_salida, dpi=150)
    plt.close()
    print(f"Gráfico de dispersión guardado en: {ruta_salida}")
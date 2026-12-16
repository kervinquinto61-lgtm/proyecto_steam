import os
from data.generar_csv import crear_dataset
from src.analisis import cargar_y_limpiar, resumen_por_genero, estadisticas_globales
from src.modelos import Juego, CatalogoSteam
from src.base_datos import guardar_en_sqlite, consultar_resumen_sql
from src.funcional import (
    filtrar_joyas_ocultas,
    costo_total_catalogo,
    ordenar_por_rentabilidad
)
from src.visualizacion import graficar_rentabilidad, graficar_precio_vs_resenas


def main():
    ruta_csv = "data/steam_games.csv"
    if not os.path.exists(ruta_csv):
        crear_dataset(ruta_csv)

    # Análisis y limpieza de datos (Pandas + NumPy)
    df = cargar_y_limpiar(ruta_csv)
    print("=" * 60)
    print("RESUMEN ESTADÍSTICO POR GÉNERO (PANDAS)")
    print("=" * 60)
    print(resumen_por_genero(df))

    print("\n" + "=" * 60)
    print("ESTADÍSTICAS GLOBALES (NUMPY)")
    print("=" * 60)
    for clave, valor in estadisticas_globales(df).items():
        print(f" * {clave.replace('_', ' ').capitalize()}: {valor}")

    # Integración Multiparadigma: POO (objetos Juego y CatalogoSteam)
    lista_juegos = [
        Juego(
            r["titulo"],
            r["genero"],
            r["precio_usd"],
            r["descuento_pct"],
            r["resenas_positivas_pct"],
            r["horas_promedio"]
        )
        for _, r in df.iterrows()
    ]
    catalogo = CatalogoSteam(lista_juegos)

    # Paradigma Funcional (filter, map, reduce, funciones puras)
    joyas = filtrar_joyas_ocultas(catalogo.juegos, precio_max=15.0, min_resenas=95.0)
    top_3 = ordenar_por_rentabilidad(catalogo.juegos)[:3]

    print("\n" + "=" * 60)
    print(f"JOYAS OCULTAS (<= $15 USD y >= 95% reseñas) [{len(joyas)} encontrados]")
    print("=" * 60)
    for juego in joyas:
        print(f" * {juego}")

    print(f"\nCosto total de comprar todas las joyas ocultas: ${costo_total_catalogo(joyas):.2f} USD")

    print("\n" + "=" * 60)
    print("TOP 3 JUEGOS MÁS RENTABLES")
    print("=" * 60)
    for i, juego in enumerate(top_3, start=1):
        print(f" {i}. {juego}")

    # Carga y consulta en base de datos relacional (SQLite)
    ruta_db = guardar_en_sqlite(df)
    print("\n" + "=" * 60)
    print(f"RESUMEN DESDE BASE DE DATOS SQLITE ({ruta_db})")
    print("=" * 60)
    for genero, total, prom in consultar_resumen_sql(ruta_db):
        print(f" * {genero}: {total} juegos | Promedio: ${prom}")

    print("\n" + "=" * 60)
    print("GENERANDO GRÁFICOS...")
    print("=" * 60)
    graficar_rentabilidad(df)
    graficar_precio_vs_resenas(df)


if __name__ == "__main__":
    main()
import os
import unittest
from src.modelos import Juego
from src.funcional import (
    filtrar_joyas_ocultas,
    obtener_precios_finales,
    costo_total_catalogo,
    ordenar_por_rentabilidad,
)
from src.analisis import cargar_y_limpiar


class TestProyectoSteam(unittest.TestCase):
    def setUp(self):
        self.juegos = [
            Juego("Left 4 Dead 2", "Accion", 9.99, 90, 97, 48),
            Juego("Terraria", "Indie", 9.99, 50, 97, 120),
            Juego("Elden Ring", "RPG", 59.99, 30, 92, 110),
        ]

    def test_precio_final(self):
        j = Juego("Hollow Knight", "Indie", 15.0, 50, 97, 42)
        self.assertEqual(j.precio_final(), 7.50)

    def test_filtrar_joyas_ocultas(self):
        joyas = filtrar_joyas_ocultas(self.juegos, precio_max=15.0, min_resenas=95.0)
        titulos = [j.titulo for j in joyas]
        self.assertEqual(titulos, ["Left 4 Dead 2", "Terraria"])

    def test_obtener_precios_finales(self):
        precios = obtener_precios_finales(self.juegos)
        self.assertEqual(precios, [1.0, 5.0, 41.99])

    def test_costo_total_catalogo(self):
        total = costo_total_catalogo(self.juegos)
        self.assertEqual(total, 47.99)

    def test_ordenar_por_rentabilidad(self):
        original = list(self.juegos)
        ordenados = ordenar_por_rentabilidad(self.juegos)
        self.assertEqual(ordenados[0].titulo, "Left 4 Dead 2")
        self.assertEqual(self.juegos, original)

    def test_limpieza_datos_pandas(self):
        ruta_tmp = "data/test_tmp_steam.csv"
        with open(ruta_tmp, "w", encoding="utf-8") as f:
            f.write("titulo,genero,precio_usd,descuento_pct,resenas_positivas_pct,horas_promedio\n")
            f.write("Hollow Knight,Indie,14.99,0,97,42\n")
            f.write("Hollow Knight,Indie,14.99,0,97,42\n")
            f.write("Juego Gratis,Accion,0.0,0,80,10\n")
            f.write("Dato Incompleto,,19.99,0,,15\n")
        try:
            df = cargar_y_limpiar(ruta_tmp)
            self.assertEqual(len(df), 1)
            self.assertFalse(df.isnull().any().any())
            self.assertTrue((df["precio_usd"] > 0).all())
        finally:
            if os.path.exists(ruta_tmp):
                os.remove(ruta_tmp)


if __name__ == "__main__":
    unittest.main()
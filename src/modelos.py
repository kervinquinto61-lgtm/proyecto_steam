from typing import List


class Juego:

    def __init__(
        self,
        titulo: str,
        genero: str,
        precio: float,
        descuento: float,
        resenas: float,
        horas: float
    ):
        self.titulo = titulo
        self.genero = genero
        self.precio = float(precio)
        self.descuento = float(descuento)
        self.resenas = float(resenas)
        self.horas = float(horas)

    def precio_final(self) -> float:
        "Calcula precio final aplicando el descuento."
        return round(self.precio * (1 - self.descuento / 100), 2)

    def indice_rentabilidad(self) -> float:
        "Calcula horas ponderadas por calificación positiva por cada dólar gastado."
        pf = self.precio_final()
        if pf <= 0:
            return 0.0
        return round((self.horas * (self.resenas / 100)) / pf, 2)

    def __repr__(self) -> str:
        return (
            f"Juego('{self.titulo}' | {self.genero} | "
            f"${self.precio_final():.2f} | {self.resenas:.0f}% pos | "
            f"Rent: {self.indice_rentabilidad():.2f})"
        )


class CatalogoSteam:
    "Administra una colección de objetos Juego."

    def __init__(self, juegos: List[Juego]):
        self.juegos = juegos

    def total_juegos(self) -> int:
        return len(self.juegos)

    def obtener_por_genero(self, genero: str) -> List[Juego]:
        return [j for j in self.juegos if j.genero.lower() == genero.lower()]

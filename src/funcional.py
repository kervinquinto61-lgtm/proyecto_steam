from functools import reduce
from typing import List, Callable
from src.modelos import Juego


def filtrar_juegos(juegos: List[Juego], criterio: Callable[[Juego], bool]) -> List[Juego]:
    "Función de orden superior que filtra juegos según un predicado."
    return list(filter(criterio, juegos))


def filtrar_joyas_ocultas(
    juegos: List[Juego],
    precio_max: float = 15.0,
    min_resenas: float = 95.0
) -> List[Juego]:
    "Filtra juegos económicos con calificación sobresaliente usando filter y lambda."
    return filtrar_juegos(
        juegos,
        lambda j: j.precio_final() <= precio_max and j.resenas >= min_resenas
    )


def obtener_precios_finales(juegos: List[Juego]) -> List[float]:
    "Transforma una lista de objetos Juego en una lista de precios finales con map."
    return list(map(lambda j: j.precio_final(), juegos))


def costo_total_catalogo(juegos: List[Juego]) -> float:
    "Calcula el costo total de una lista de juegos usando reduce."
    precios = obtener_precios_finales(juegos)
    return round(reduce(lambda acc, p: acc + p, precios, 0.0), 2)


def ordenar_por_rentabilidad(juegos: List[Juego], descendente: bool = True) -> List[Juego]:
    """Devuelve una nueva lista ordenada por índice de rentabilidad (función pura)."""
    return sorted(juegos, key=lambda j: j.indice_rentabilidad(), reverse=descendente)

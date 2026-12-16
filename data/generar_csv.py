import os
import pandas as pd


def crear_dataset(ruta_csv="data/steam_games.csv"):
    os.makedirs(os.path.dirname(ruta_csv), exist_ok=True)
    datos = {
        "titulo": [
            "Hollow Knight", "Celeste", "Elden Ring", "Cyberpunk 2077",
            "Stardew Valley", "Hades", "Left 4 Dead 2", "Terraria",
            "Red Dead Redemption 2", "Vampire Survivors", "The Witcher 3",
            "Balatro", "DOOM Eternal", "Portal 2", "God of War",
            "Sekiro: Shadows Die Twice", "Cuphead", "Subnautica"
        ],
        "genero": [
            "Indie", "Indie", "RPG", "RPG",
            "Indie", "Roguelike", "Accion", "Indie",
            "Accion", "Roguelike", "RPG",
            "Roguelike", "Accion", "Puzzle", "Accion",
            "Accion", "Indie", "Indie"
        ],
        "precio_usd": [
            14.99, 19.99, 59.99, 59.99,
            14.99, 24.99, 9.99, 9.99,
            59.99, 4.99, 39.99,
            14.99, 39.99, 9.99, 49.99,
            59.99, 19.99, 29.99
        ],
        "descuento_pct": [0] * 18,
        "resenas_positivas_pct": [
            97, 97, 92, 83,
            98, 98, 97, 97,
            91, 98, 96,
            97, 91, 98, 96,
            95, 96, 96
        ],
        "horas_promedio": [
            42, 18, 110, 65,
            95, 55, 48, 120,
            85, 35, 105,
            40, 28, 16, 32,
            45, 20, 35
        ]
    }
    df = pd.DataFrame(datos)
    df.to_csv(ruta_csv, index=False)
    return ruta_csv


if __name__ == "__main__":
    crear_dataset()
    print("Dataset base generado en data/steam_games.csv")
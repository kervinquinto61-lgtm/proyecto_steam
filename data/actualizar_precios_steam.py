import json
import time
import urllib.request
import pandas as pd

# AppIDs oficiales de Steam
APP_IDS = {
    "Hollow Knight": 367520,
    "Celeste": 504230,
    "Elden Ring": 1245620,
    "Cyberpunk 2077": 1091500,
    "Stardew Valley": 413150,
    "Hades": 1145360,
    "Left 4 Dead 2": 550,
    "Terraria": 105600,
    "Red Dead Redemption 2": 1174180,
    "Vampire Survivors": 1794680,
    "The Witcher 3": 292030,
    "Balatro": 2379780,
    "DOOM Eternal": 782330,
    "Portal 2": 620,
    "God of War": 1593500,
    "Sekiro: Shadows Die Twice": 814380,
    "Cuphead": 268910,
    "Subnautica": 264710,
}


def consultar_precio_steam(appid: int, pais: str):
    "Consulta precio base, precio final y descuento desde la API pública de Steam."
    url = f"https://store.steampowered.com/api/appdetails?appids={appid}&cc={pais}&filters=price_overview"
    try:
        with urllib.request.urlopen(url, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        info = data.get(str(appid), {})
        if info.get("success") and "price_overview" in info.get("data", {}):
            p = info["data"]["price_overview"]
            return (
                round(p["initial"] / 100, 2),
                round(p["final"] / 100, 2),
                p["discount_percent"],
            )
    except Exception as e:
        print(f"  [Aviso] No se pudo consultar AppID {appid} ({pais}): {e}")
    return None, None, None


def actualizar_csv(ruta_csv: str = "data/steam_games.csv"):
    df = pd.read_csv(ruta_csv)

    if "precio_pen" not in df.columns:
        df["precio_pen"] = None
    if "precio_final_pen" not in df.columns:
        df["precio_final_pen"] = None

    print("Consultando precios reales en Steam (USD y PEN)...\n")

    for titulo, appid in APP_IDS.items():
        usd_base, usd_final, desc_us = consultar_precio_steam(appid, "us")
        pen_base, pen_final, _ = consultar_precio_steam(appid, "pe")

        mask = df["titulo"] == titulo
        if usd_base is not None:
            df.loc[mask, "precio_usd"] = usd_base
            df.loc[mask, "descuento_pct"] = desc_us
        if pen_base is not None:
            df.loc[mask, "precio_pen"] = pen_base
            df.loc[mask, "precio_final_pen"] = pen_final

        print(
            f" * {titulo:<22} | USD: ${usd_final or '-'} (desc {desc_us or 0}%) "
            f"| PEN: S/ {pen_final or '-'}"
        )
        time.sleep(0.3)  # Pausa para que steam diga que si

    df.to_csv(ruta_csv, index=False)
    print(f"\nCSV actualizado con precios reales en: {ruta_csv}")


if __name__ == "__main__":
    actualizar_csv()
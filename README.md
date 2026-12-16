# Proyecto Final: Análisis de Relación Calidad-Precio en Steam

Proyecto multiparadigma (POO + Programación Funcional) con análisis de datos (`pandas`, `numpy`), visualización (`matplotlib`) y pruebas unitarias (`unittest`).

## Cómo ejecutar

1. Abre "Proyecto_Steam" en **VS Code** (`Archivo > Abrir carpeta...`).
2. Abre la terminal integrada (`Ctrl + ñ` o `Terminal > Nueva terminal`).
3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Ejecuta el programa principal:
   ```bash
   python main.py
   ```
5. Ejecuta las pruebas unitarias:
   ```bash
   python -m unittest discover -s tests -v
   ```
"Nota: en Windows, si "python" o "pip" no funcionan, usar "py" y "py -m pip." (Y para precios de steam reales: "py data/actualizar_precios_steam.py)."
"Nota extra": Contar con internet para precios de steam.
"Nota 2": py data/generar_csv.py reinicia el dataset base
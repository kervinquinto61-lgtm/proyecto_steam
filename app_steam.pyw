import os
import sys
import sqlite3
import threading
import subprocess
import tkinter as tk
from tkinter import ttk

# Asegura que siempre encuentre data/, src/ y output/ aunque se abra desde el Escritorio
os.chdir(os.path.dirname(os.path.abspath(__file__)))


class AppSteamETL:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor ETL & Base de Datos - Steam")
        self.root.geometry("820x480")
        self.root.minsize(720, 420)
        self.root.configure(bg="#18181b")

        self.ocupado = False
        self._configurar_estilos()
        self._construir_interfaz()

    def _configurar_estilos(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background="#27272a",
            foreground="#f4f4f5",
            fieldbackground="#27272a",
            rowheight=26,
            font=("Segoe UI", 9),
            borderwidth=0,
        )
        style.configure(
            "Treeview.Heading",
            background="#3f3f46",
            foreground="#ffffff",
            font=("Segoe UI", 9, "bold"),
            relief="flat",
        )
        style.map("Treeview", background=[("selected", "#2563eb")])

    def _construir_interfaz(self):
        # Barra superior
        header = tk.Frame(self.root, bg="#27272a", height=48)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Pipeline ETL & SQLite - Steam",
            bg="#27272a",
            fg="#f4f4f5",
            font=("Segoe UI", 11, "bold"),
        ).pack(side="left", padx=16)

        self.lbl_estado = tk.Label(
            header,
            text="● Listo",
            bg="#27272a",
            fg="#4ade80",
            font=("Segoe UI", 9, "bold"),
        )
        self.lbl_estado.pack(side="right", padx=16)

        # Contenedor principal
        cuerpo = tk.Frame(self.root, bg="#18181b")
        cuerpo.pack(fill="both", expand=True, padx=14, pady=14)

        # Panel izquierdo: Botones de accion
        sidebar = tk.Frame(cuerpo, bg="#18181b", width=220)
        sidebar.pack(side="left", fill="y", padx=(0, 14))
        sidebar.pack_propagate(False)

        botones = [
            ("1. Actualizar Precios (API)", "#2563eb", self.accion_actualizar_api),
            ("2. Ejecutar ETL -> SQLite", "#16a34a", self.accion_ejecutar_etl),
            ("3. Ver Tabla SQL (JOIN)", "#0891b2", self.accion_ver_sql),
            ("4. Pruebas Calidad (QA)", "#4f46e5", self.accion_correr_tests),
            ("5. Abrir Carpeta Output", "#3f3f46", self.accion_abrir_output),
        ]

        for texto, color, comando in botones:
            btn = tk.Button(
                sidebar,
                text=texto,
                bg=color,
                fg="#ffffff",
                activebackground="#52525b",
                activeforeground="#ffffff",
                font=("Segoe UI", 9, "bold"),
                relief="flat",
                cursor="hand2",
                anchor="w",
                padx=12,
                pady=9,
                command=comando,
            )
            btn.pack(fill="x", pady=4)

        # Panel derecho: Visor dinamico (Consola o Tabla SQL)
        self.visor = tk.Frame(cuerpo, bg="#27272a")
        self.visor.pack(side="right", fill="both", expand=True)

        # Vista 1: Consola de ejecucion
        self.frame_consola = tk.Frame(self.visor, bg="#27272a")
        self.txt_salida = tk.Text(
            self.frame_consola,
            bg="#09090b",
            fg="#e4e4e7",
            font=("Consolas", 9),
            relief="flat",
            padx=10,
            pady=10,
            state="disabled",
        )
        self.txt_salida.pack(fill="both", expand=True)

        # Vista 2: Tabla relacional SQLite
        self.frame_tabla = tk.Frame(self.visor, bg="#27272a")
        columnas = ("id", "titulo", "genero", "precio", "resenas", "horas", "rent")
        self.tabla = ttk.Treeview(self.frame_tabla, columns=columnas, show="headings")

        encabezados = [
            ("id", "ID", 40),
            ("titulo", "Título", 175),
            ("genero", "Género (FK)", 90),
            ("precio", "Final USD", 75),
            ("resenas", "Reseñas %", 75),
            ("horas", "Horas", 60),
            ("rent", "Índice", 65),
        ]
        for col, titulo, ancho in encabezados:
            self.tabla.heading(col, text=titulo)
            self.tabla.column(col, width=ancho, anchor="center" if col != "titulo" else "w")

        scroll = ttk.Scrollbar(self.frame_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scroll.set)
        self.tabla.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        self._mostrar_consola()
        self._escribir("Selecciona una acción en el panel izquierdo para comenzar.\n")

    def _mostrar_consola(self):
        self.frame_tabla.pack_forget()
        self.frame_consola.pack(fill="both", expand=True)

    def _mostrar_tabla(self):
        self.frame_consola.pack_forget()
        self.frame_tabla.pack(fill="both", expand=True)

    def _escribir(self, texto, limpiar=False):
        self.txt_salida.configure(state="normal")
        if limpiar:
            self.txt_salida.delete("1.0", tk.END)
        self.txt_salida.insert(tk.END, texto)
        self.txt_salida.see(tk.END)
        self.txt_salida.configure(state="disabled")

    def _set_estado(self, texto, color):
        self.lbl_estado.configure(text=texto, fg=color)

    def _correr_en_hilo(self, args_python, nombre_tarea):
        if self.ocupado:
            return
        self.ocupado = True
        self._mostrar_consola()
        self._set_estado(f"● Ejecutando: {nombre_tarea}...", "#facc15")
        self._escribir(f">>> Iniciando {nombre_tarea}...\n\n", limpiar=True)

        def tarea():
            env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
            proceso = subprocess.Popen(
                [sys.executable] + args_python,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace",
                env=env,
            )
            for linea in proceso.stdout:
                self.root.after(0, self._escribir, linea)
            proceso.wait()

            ok = proceso.returncode == 0
            msg = f"● Completado: {nombre_tarea}" if ok else f"● Error en {nombre_tarea}"
            col = "#4ade80" if ok else "#f87171"
            self.root.after(0, self._set_estado, msg, col)
            self.ocupado = False

        threading.Thread(target=tarea, daemon=True).start()

    # Acciones de los botones
    def accion_actualizar_api(self):
        self._correr_en_hilo(["data/actualizar_precios_steam.py"], "Actualización API Steam")

    def accion_ejecutar_etl(self):
        self._correr_en_hilo(["main.py"], "ETL y Carga SQLite")

    def accion_correr_tests(self):
        self._correr_en_hilo(["-m", "unittest", "discover", "-s", "tests", "-v"], "Pruebas QA")

    def accion_ver_sql(self):
        ruta_db = "output/steam.db"
        if not os.path.exists(ruta_db):
            self._mostrar_consola()
            self._escribir("Aún no existe output/steam.db. Ejecuta primero el paso 2.\n", limpiar=True)
            return

        for item in self.tabla.get_children():
            self.tabla.delete(item)

        conn = sqlite3.connect(ruta_db)
        cur = conn.cursor()
        cur.execute("""
            SELECT j.id_juego, j.titulo, g.nombre,
                   ROUND(j.precio_final, 2), j.resenas_pct, j.horas_promedio, j.indice_rentabilidad
            FROM juegos j
            INNER JOIN generos g ON j.id_genero = g.id_genero
            ORDER BY j.indice_rentabilidad DESC;
        """)
        filas = cur.fetchall()
        conn.close()

        for fila in filas:
            self.tabla.insert("", tk.END, values=fila)

        self._mostrar_tabla()
        self._set_estado(f"● SQLite: {len(filas)} registros (INNER JOIN)", "#38bdf8")

    def accion_abrir_output(self):
        os.makedirs("output", exist_ok=True)
        os.startfile(os.path.abspath("output"))


if __name__ == "__main__":
    root = tk.Tk()
    AppSteamETL(root)
    root.mainloop()
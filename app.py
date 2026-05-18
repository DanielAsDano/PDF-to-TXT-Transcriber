import os
import time
import json
import platform
import threading
import tkinter as tk

from tkinter import (
    ttk,
    filedialog,
    messagebox,
    scrolledtext,
)

# ============================================================
# IMPORTACIONES OPCIONALES
# ============================================================

try:
    from pypdf import PdfReader
    PDF_OK = True
except ImportError:
    PDF_OK = False

try:
    from docx import Document
    DOCX_OK = True
except ImportError:
    DOCX_OK = False


# ============================================================
# EXTRACTORES
# ============================================================

def extraer_pdf(ruta):

    if not PDF_OK:
        return "[ERROR] pypdf no instalado. Ejecuta: pip install pypdf\n"

    try:
        reader = PdfReader(ruta)

        partes = []

        for pagina in reader.pages:

            texto = pagina.extract_text()

            if texto:
                partes.append(texto)

        contenido = "\n".join(partes)

        return contenido if contenido else "[PDF sin texto extraible]\n"

    except Exception as e:
        return f"[Error leyendo PDF: {e}]\n"


def extraer_docx(ruta):

    if not DOCX_OK:
        return "[ERROR] python-docx no instalado. Ejecuta: pip install python-docx\n"

    try:
        doc = Document(ruta)

        lineas = []

        for p in doc.paragraphs:

            if p.text.strip():
                lineas.append(p.text)

        return "\n".join(lineas)

    except Exception as e:
        return f"[Error leyendo DOCX: {e}]\n"


def extraer_md(ruta):

    try:
        with open(ruta, "r", encoding="utf-8", errors="replace") as f:
            return f.read()

    except Exception as e:
        return f"[Error leyendo MD: {e}]\n"


EXTRACTORES = {
    ".pdf": extraer_pdf,
    ".docx": extraer_docx,
    ".md": extraer_md,
}


# ============================================================
# UTILIDADES
# ============================================================

def obtener_archivos(carpeta, incluir_subcarpetas):

    extensiones = tuple(EXTRACTORES.keys())

    archivos = []

    if incluir_subcarpetas:

        for raiz, _, nombres in os.walk(carpeta):

            for nombre in nombres:

                ruta = os.path.join(raiz, nombre)

                if nombre.lower().startswith("texto_unificado"):
                    continue

                if nombre.lower().endswith(extensiones):
                    archivos.append(ruta)

    else:

        for nombre in os.listdir(carpeta):

            ruta = os.path.join(carpeta, nombre)

            if nombre.lower().startswith("texto_unificado"):
                continue

            if (
                os.path.isfile(ruta)
                and nombre.lower().endswith(extensiones)
            ):
                archivos.append(ruta)

    archivos.sort(key=lambda x: os.path.getmtime(x))

    return archivos


# ============================================================
# APP
# ============================================================

class ExtractorApp:

    COLOR_BG = "#1e1e2e"
    COLOR_TEXTO = "#cdd6f4"
    COLOR_ACENTO = "#7c6af7"

    def __init__(self, root):

        self.root = root

        self.root.title("Document Text Extractor")
        self.root.geometry("980x760")
        self.root.configure(bg=self.COLOR_BG)

        self.cancelar = False

        self.stats = {
            "archivos": 0,
            "palabras": 0,
            "caracteres": 0,
            "bytes": 0,
        }

        self.formato_salida = tk.StringVar(value="txt")

        self._crear_ui()

        self._verificar_dependencias()

    # ========================================================
    # UI
    # ========================================================

    def _crear_ui(self):

        tk.Label(
            self.root,
            text="Document Text Extractor",
            font=("Segoe UI", 20, "bold"),
            bg=self.COLOR_BG,
            fg=self.COLOR_ACENTO,
        ).pack(pady=12)

        sistema = platform.system()

        tk.Label(
            self.root,
            text=f"Sistema detectado: {sistema}",
            font=("Segoe UI", 9),
            bg=self.COLOR_BG,
            fg=self.COLOR_TEXTO,
        ).pack()

        frame = tk.Frame(self.root, bg=self.COLOR_BG)
        frame.pack(fill="x", padx=20, pady=12)

        self.ruta_var = tk.StringVar()

        self.entry = tk.Entry(
            frame,
            textvariable=self.ruta_var,
            font=("Consolas", 10),
            bg="#11111b",
            fg=self.COLOR_TEXTO,
            insertbackground="white",
        )

        self.entry.pack(side="left", fill="x", expand=True)

        tk.Button(
            frame,
            text="Examinar",
            command=self._examinar,
            bg=self.COLOR_ACENTO,
            fg="white",
        ).pack(side="left", padx=8)

        # ====================================================
        # FORMATOS
        # ====================================================

        formatos = tk.Frame(self.root, bg=self.COLOR_BG)
        formatos.pack(fill="x", padx=20, pady=10)

        tk.Label(
            formatos,
            text="Formato de salida:",
            bg=self.COLOR_BG,
            fg=self.COLOR_TEXTO,
        ).pack(side="left")

        for fmt in ["txt", "md", "json", "docx"]:

            tk.Radiobutton(
                formatos,
                text=fmt.upper(),
                value=fmt,
                variable=self.formato_salida,
                bg=self.COLOR_BG,
                fg=self.COLOR_TEXTO,
                selectcolor="#11111b",
            ).pack(side="left", padx=6)

        # ====================================================
        # BOTONES
        # ====================================================

        botones = tk.Frame(self.root, bg=self.COLOR_BG)
        botones.pack(fill="x", padx=20, pady=10)

        tk.Button(
            botones,
            text="Extraer carpeta",
            command=lambda: self._iniciar(False),
            bg=self.COLOR_ACENTO,
            fg="white",
            padx=12,
            pady=8,
        ).pack(side="left")

        tk.Button(
            botones,
            text="Extraer subcarpetas",
            command=lambda: self._iniciar(True),
            bg="#e08a2e",
            fg="white",
            padx=12,
            pady=8,
        ).pack(side="left", padx=8)

        tk.Button(
            botones,
            text="Cancelar",
            command=self._cancelar,
            bg="#c0392b",
            fg="white",
            padx=12,
            pady=8,
        ).pack(side="left", padx=8)

        tk.Button(
            botones,
            text="Limpiar",
            command=self.limpiar_todo,
            bg="#555",
            fg="white",
            padx=12,
            pady=8,
        ).pack(side="left", padx=8)

        tk.Button(
            botones,
            text="Salir",
            command=self.root.destroy,
            bg="#333",
            fg="white",
            padx=12,
            pady=8,
        ).pack(side="right")

        # ====================================================
        # BARRA PROGRESO
        # ====================================================

        self.progress = ttk.Progressbar(
            self.root,
            orient="horizontal",
            mode="determinate",
        )

        self.progress.pack(fill="x", padx=20, pady=10)

        # ====================================================
        # PREVIEW
        # ====================================================

        tk.Label(
            self.root,
            text="Vista previa",
            bg=self.COLOR_BG,
            fg=self.COLOR_TEXTO,
        ).pack(anchor="w", padx=20)

        self.preview = scrolledtext.ScrolledText(
            self.root,
            height=12,
            bg="#11111b",
            fg=self.COLOR_TEXTO,
            font=("Consolas", 9),
        )

        self.preview.pack(fill="both", expand=True, padx=20)

        # ====================================================
        # LOG
        # ====================================================

        tk.Label(
            self.root,
            text="Log",
            bg=self.COLOR_BG,
            fg=self.COLOR_TEXTO,
        ).pack(anchor="w", padx=20, pady=(10, 0))

        self.log = scrolledtext.ScrolledText(
            self.root,
            height=10,
            bg="#11111b",
            fg=self.COLOR_TEXTO,
            font=("Consolas", 9),
        )

        self.log.pack(fill="both", expand=True, padx=20, pady=(0, 20))

    # ========================================================
    # LIMPIAR
    # ========================================================

    def limpiar_todo(self):

        self.log.delete("1.0", "end")

        self.preview.delete("1.0", "end")

        self.progress["value"] = 0

    # ========================================================
    # HELPERS
    # ========================================================

    def _verificar_dependencias(self):

        self._log("=== DEPENDENCIAS ===")

        self._log(f"pypdf: {'OK' if PDF_OK else 'FALTA'}")
        self._log(f"python-docx: {'OK' if DOCX_OK else 'FALTA'}")

        self._log("")

    def _log(self, texto):

        self.log.insert("end", texto + "\n")
        self.log.see("end")

    def _preview(self, texto):

        self.preview.delete("1.0", "end")

        self.preview.insert("1.0", texto[:10000])

    def _examinar(self):

        carpeta = filedialog.askdirectory()

        if carpeta:
            self.ruta_var.set(carpeta)

    def _cancelar(self):

        self.cancelar = True

        self._log("Cancelacion solicitada...")

    # ========================================================
    # INICIO
    # ========================================================

    def _iniciar(self, subcarpetas):

        carpeta = self.ruta_var.get().strip()

        if not carpeta:

            messagebox.showwarning(
                "Aviso",
                "Selecciona una carpeta",
            )

            return

        if not os.path.isdir(carpeta):

            messagebox.showerror(
                "Error",
                "La carpeta no existe",
            )

            return

        self.cancelar = False

        hilo = threading.Thread(
            target=self._extraer,
            args=(carpeta, subcarpetas),
            daemon=True,
        )

        hilo.start()

    # ========================================================
    # EXTRACCION
    # ========================================================

    def _extraer(self, carpeta, subcarpetas):

        inicio = time.time()

        self.stats = {
            "archivos": 0,
            "palabras": 0,
            "caracteres": 0,
            "bytes": 0,
        }

        archivos = obtener_archivos(carpeta, subcarpetas)

        if not archivos:

            self._log("No se encontraron archivos")

            return

        total = len(archivos)

        self.progress["maximum"] = total

        datos_json = []

        contenido_global = []

        for idx, ruta in enumerate(archivos, 1):

            if self.cancelar:

                self._log("Proceso cancelado")

                return

            nombre = os.path.basename(ruta)

            ext = os.path.splitext(ruta)[1].lower()

            self._log(f"[{idx}/{total}] {nombre}")

            self.progress["value"] = idx

            self.root.update_idletasks()

            self.stats["bytes"] += os.path.getsize(ruta)

            try:

                texto = EXTRACTORES[ext](ruta)

            except Exception as e:

                texto = f"[ERROR] {e}"

            self.stats["archivos"] += 1
            self.stats["caracteres"] += len(texto)
            self.stats["palabras"] += len(texto.split())

            contenido_global.append(
                f"\n{'='*60}\n"
                f"ARCHIVO: {nombre}\n"
                f"{'='*60}\n\n"
                f"{texto}\n"
            )

            datos_json.append({
                "archivo": nombre,
                "ruta": ruta,
                "texto": texto,
            })

            self._preview(texto)

        # ====================================================
        # EXPORTACION
        # ====================================================

        formato = self.formato_salida.get()

        salida_base = os.path.join(carpeta, "texto_unificado")

        if formato == "txt":

            salida = salida_base + ".txt"

            with open(salida, "w", encoding="utf-8") as f:
                f.write("\n".join(contenido_global))

        elif formato == "md":

            salida = salida_base + ".md"

            with open(salida, "w", encoding="utf-8") as f:
                f.write("\n".join(contenido_global))

        elif formato == "json":

            salida = salida_base + ".json"

            with open(salida, "w", encoding="utf-8") as f:

                json.dump(
                    datos_json,
                    f,
                    ensure_ascii=False,
                    indent=4,
                )

        elif formato == "docx":

            salida = salida_base + ".docx"

            doc = Document()

            for bloque in contenido_global:
                doc.add_paragraph(bloque)

            doc.save(salida)

        duracion = round(time.time() - inicio, 2)

        self._log("")
        self._log("=== RESUMEN ===")

        self._log(f"Archivos procesados : {self.stats['archivos']}")
        self._log(f"Palabras            : {self.stats['palabras']}")
        self._log(f"Caracteres          : {self.stats['caracteres']}")
        self._log(f"Tamaño total        : {round(self.stats['bytes']/1024/1024, 2)} MB")
        self._log(f"Tiempo total        : {duracion} segundos")

        self._log("")
        self._log("Archivo guardado:")
        self._log(salida)

        messagebox.showinfo(
            "Finalizado",
            f"Extraccion completada\n\nArchivo:\n{salida}"
        )


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = ExtractorApp(root)

    root.mainloop()
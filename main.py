import os
import time
from pypdf import PdfReader

# Configurar la ruta de tu carpeta (la 'r' al principio es clave en Windows)
ruta_carpeta = r"RUTA DE LA CARPETA DE LOS PDFS"
archivo_salida = os.path.join(ruta_carpeta, "pdfs_transcritos.txt")

if not os.path.exists(ruta_carpeta):
    print(f"Error: La ruta '{ruta_carpeta}' no existe. Revisa si tiene alguna falta de ortografía.")
    exit()

# Obtener los PDFs
archivos_pdf = [f for f in os.listdir(ruta_carpeta) if f.endswith(".pdf")]

# Ordenar por fecha de modificación
archivos_pdf.sort(key=lambda x: os.path.getmtime(os.path.join(ruta_carpeta, x)))

print("=== ORDEN CRONOLÓGICO DE PROCESAMIENTO ===")
for idx, archivo in enumerate(archivos_pdf, 1):
    ruta_completa = os.path.join(ruta_carpeta, archivo)
    fecha_legible = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(os.path.getmtime(ruta_completa)))
    print(f"[{idx}] {archivo} - Modificado el: {fecha_legible}")
print("=========================================\n")

print("Iniciando la extracción de texto...")

# Leer y unificar el contenido
with open(archivo_salida, "w", encoding="utf-8") as f_out:
    for archivo in archivos_pdf:
        ruta_completa = os.path.join(ruta_carpeta, archivo)
        print(f"Procesando: {archivo}...")
        f_out.write(f"\n\n--- INICIO DEL ARCHIVO: {archivo} ---\n\n")
        
        try:
            reader = PdfReader(ruta_completa)
            for pagina in reader.pages:
                texto = pagina.extract_text()
                if texto:
                    f_out.write(texto + "\n")
        except Exception as e:
            f_out.write(f"[Error leyendo este archivo: {e}]\n")
            print(f"Error en {archivo}: {e}")
            
        f_out.write(f"\n\n--- FIN DEL ARCHIVO: {archivo} ---\n\n")

print(f"\n¡Listo! Todo el texto ha sido unificado con éxito.")
print(f"Encuentra tu archivo aquí: '{archivo_salida}'")
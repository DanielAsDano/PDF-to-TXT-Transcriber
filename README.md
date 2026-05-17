# PDF to TXT Transcriber

Una herramienta de línea de comandos que extrae y unifica el texto de múltiples archivos PDF en un solo archivo `.txt`, ordenados cronológicamente por fecha de modificación.

## Problemática que resuelve

Cuando necesitas analizar varios PDFs con un modelo de inteligencia artificial (ChatGPT, Claude, Gemini, etc.), adjuntarlos como archivos tiene limitaciones importantes:

- **Consumo excesivo de tokens:** Los modelos procesan PDFs de forma ineficiente, elevando el costo y reduciendo el espacio disponible para el contexto útil.
- **Pérdida de contexto:** Al subir múltiples archivos separados, el modelo los trata de forma aislada, dificultando el análisis conjunto.
- **Formatos no compatibles:** Algunas plataformas no aceptan PDFs directamente o los interpretan con errores.

Este script resuelve eso extrayendo todo el texto de tus PDFs y consolidándolo en un único `.txt` limpio y listo para pegarse en cualquier modelo, ahorrando tokens y obteniendo respuestas más precisas.

## Requisitos

- Python 3.7 o superior
- La librería [`pypdf`](https://pypi.org/project/pypdf/)

## Configuración del entorno

**1. Clona el repositorio**

```bash
git clone https://github.com/tu-usuario/tu-repo.git
cd tu-repo
```

**2. (Opcional pero recomendado) Crea un entorno virtual**

```bash
python -m venv venv

# En Windows:
venv\Scripts\activate

# En macOS/Linux:
source venv/bin/activate
```

**3. Instala las dependencias**

```bash
pip install pypdf
```

## Uso

1. Abre el archivo `main.py` y reemplaza la variable `ruta_carpeta` con la ruta de la carpeta que contiene tus PDFs:

```python
ruta_carpeta = r"C:\Users\TuUsuario\Documents\MisPDFs"
```

2. Ejecuta el script:

```bash
python main.py
```

3. El archivo de salida `pdfs_transcritos.txt` se generará automáticamente dentro de la misma carpeta que indicaste.

## Estructura de salida

El `.txt` generado incluye separadores claros por archivo para facilitar la lectura:

```
--- INICIO DEL ARCHIVO: documento1.pdf ---

(contenido extraído...)

--- FIN DEL ARCHIVO: documento1.pdf ---


--- INICIO DEL ARCHIVO: documento2.pdf ---

(contenido extraído...)

--- FIN DEL ARCHIVO: documento2.pdf ---
```

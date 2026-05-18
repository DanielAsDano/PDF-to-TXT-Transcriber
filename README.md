# Document Text Extractor

Aplicación de escritorio desarrollada en Python para extraer y unificar texto desde múltiples documentos en un único archivo consolidado.

Compatible con:

- PDF
- DOCX
- Markdown (.md)

La aplicación incluye:

- Interfaz gráfica
- Soporte para subcarpetas
- Vista previa del contenido
- Barra de progreso
- Exportación en múltiples formatos
- Estadísticas de procesamiento

---

# Problemática que resuelve

Cuando se trabaja con grandes cantidades de documentos para análisis, investigación o uso con modelos de inteligencia artificial como ChatGPT, Claude o Gemini, aparecen varios problemas comunes:

- Los documentos están distribuidos en múltiples archivos separados.
- Los modelos procesan archivos individuales de forma menos eficiente.
- Existe pérdida de contexto entre documentos.
- Algunos formatos generan errores de interpretación.

Esta aplicación resuelve el problema extrayendo el contenido de múltiples documentos y consolidándolo en un único archivo estructurado y fácil de procesar.

Esto permite:

- Mejor análisis documental
- Menor consumo de tokens en modelos IA
- Mayor contexto compartido
- Preparación de datasets textuales
- Indexación documental
- Procesamiento masivo de información

---

# Características

## Extracción de documentos

- PDFs con texto embebido
- Documentos DOCX
- Archivos Markdown

## Modos de procesamiento

- Carpeta actual
- Carpeta + subcarpetas

## Exportación

Formatos disponibles:

- TXT
- Markdown
- JSON
- DOCX

## Interfaz gráfica

- Selector de carpetas
- Vista previa de contenido
- Log en tiempo real
- Barra de progreso
- Cancelación de proceso
- Limpieza de sesión

## Estadísticas automáticas

La aplicación muestra:

- Archivos procesados
- Cantidad de palabras
- Cantidad de caracteres
- Tamaño total procesado
- Tiempo total de extracción

---

# Requisitos

- Python 3.9 o superior

---

# Dependencias

```bash
pip install pypdf python-docx
```

---

# Configuración del entorno

## 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/tu-repo.git

cd tu-repo
```

---

## 2. Crear entorno virtual

### Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

## 3. Instalar dependencias

```bash
pip install pypdf python-docx
```

---

# Uso

Ejecutar la aplicación:

```bash
python transcritorDePDFS.py
```

---

# Crear ejecutable (.exe)

Instalar PyInstaller:

```bash
pip install pyinstaller
```

Compilar:

```bash
pyinstaller --windowed --onedir --name DocumentTextExtractor bootstrap.py
```

El ejecutable se generará dentro de:

```text
dist/DocumentTextExtractor/
```

---

# Flujo de trabajo

1. Seleccionar carpeta de documentos
2. Elegir modo de extracción
3. Seleccionar formato de salida
4. Ejecutar extracción
5. Revisar vista previa y estadísticas
6. Abrir archivo generado

---

# Estructura de salida

```text
============================================================
ARCHIVO: documento1.pdf
============================================================

(contenido extraído)


============================================================
ARCHIVO: documento2.docx
============================================================

(contenido extraído)
```

---

# Casos de uso

- Preparación de datasets para IA
- Consolidación documental
- Indexación de conocimiento
- Procesamiento masivo de archivos
- Investigación académica
- Migración documental
- Análisis textual
- Sistemas RAG
- Búsqueda semántica

---

# Arquitectura

```python
EXTRACTORES = {
    ".pdf": extraer_pdf,
    ".docx": extraer_docx,
    ".md": extraer_md,
}
```

Esto permite extender fácilmente el sistema para nuevos formatos:

- XLSX
- PPTX
- HTML
- CSV
- EPUB
- TXT

---

# Tecnologías utilizadas

- Python
- Tkinter
- pypdf
- python-docx

---

# Licencia

MIT
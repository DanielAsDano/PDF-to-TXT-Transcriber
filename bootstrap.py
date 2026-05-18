import subprocess
import sys
import importlib


DEPENDENCIAS = {
    "pypdf": "pypdf",
    "docx": "python-docx",
}


def instalar(paquete):

    subprocess.check_call([
        sys.executable,
        "-m",
        "pip",
        "install",
        paquete
    ])


for modulo, paquete in DEPENDENCIAS.items():

    try:
        importlib.import_module(modulo)

    except ImportError:

        print(f"Instalando: {paquete}")

        instalar(paquete)


import app
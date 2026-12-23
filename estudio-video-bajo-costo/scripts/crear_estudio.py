#!/usr/bin/env python3
"""Crea solo la estructura original de un estudio. Sin red ni sobrescrituras."""
import argparse
from pathlib import Path

FOLDERS = ("herramientas", "referencias", "guiones", "assets", "proyectos",
           "renders", "reservorio", "registros", "plantillas")
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--destino", type=Path, required=True)
    parser.add_argument("--crear", action="store_true", help="Aplicar plan (por defecto: solo mostrar)")
    args = parser.parse_args()
    dest = args.destino.expanduser().resolve()
    if dest.exists() and not dest.is_dir():
        parser.error("El destino es un archivo; selecciona otra carpeta.")
    for child in FOLDERS:
        target = dest / child
        if target.is_symlink() or target.resolve().parent != dest:
            parser.error(f"Ruta redirigida fuera del destino: {target}")
        if target.exists() and not target.is_dir():
            parser.error(f"No se reemplazará el archivo {target}")
    print("Destino:", dest)
    for child in FOLDERS:
        print("conservar" if (dest / child).is_dir() else "crear", child)
    if not args.crear:
        print("No se hicieron cambios. Usa --crear para aplicar.")
        return
    for child in FOLDERS:
        (dest / child).mkdir(parents=True, exist_ok=True)
    print("Estructura creada. No se instalaron programas.")
if __name__ == "__main__":
    main()

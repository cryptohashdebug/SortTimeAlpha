#!/usr/bin/env python3
'''
Herramienta para ordenar los ficheros alfabeticamente y actualizar las marcas de tiempo
'''

import os
import time
import argparse

def procesar_carpeta(path, recursivo=False):
    # Obtener lista de ficheros en la carpeta
    archivos = [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]
    archivos.sort()

    tiempo_base = time.time()
    for i, archivo in enumerate(archivos):
        nuevo_tiempo = tiempo_base + i
        ruta = os.path.join(path, archivo)
        os.utime(ruta, (nuevo_tiempo, nuevo_tiempo))
        print(f"Actualizado: {ruta}")

    # Si recursivo, procesar subcarpetas
    if recursivo:
        for item in os.listdir(path):
            ruta_item = os.path.join(path, item)
            if os.path.isdir(ruta_item):
                procesar_carpeta(ruta_item, recursivo=True)

def main():
    parser = argparse.ArgumentParser(description="Ordena ficheros alfabéticamente y actualiza fechas.")
    parser.add_argument("-r", "--recursive", action="store_true", help="Procesar recursivamente subcarpetas")
    args = parser.parse_args()

    procesar_carpeta(".", recursivo=args.recursive)

if __name__ == "__main__":
    main()

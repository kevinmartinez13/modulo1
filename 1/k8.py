from pathlib import Path
import csv
import json
from datetime import datetime


directorio = Path("mis_datos")
directorio.mkdir(exist_ok=True)


archivo_txt = directorio / "ejemplo.txt"
contenido_txt = "Hola, este es un archivo de texto.\nSegunda línea de ejemplo."
archivo_txt.write_text(contenido_txt)

try:
    texto_leido = archivo_txt.read_text()
    print("Contenido del archivo de texto:")
    print(texto_leido)
except FileNotFoundError:
    print("El archivo de texto no existe.")


archivo_csv = directorio / "datos.csv"
campos = ["Nombre", "Edad", "Ciudad"]
datos = [
    {"Nombre": "Ana", "Edad": 28, "Ciudad": "Madrid"},
    {"Nombre": "Carlos", "Edad": 30, "Ciudad": "Barcelona"},
    {"Nombre": "Lucía", "Edad": 25, "Ciudad": "Sevilla"}
]

with open(archivo_csv, mode="w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=campos)
    writer.writeheader()
    writer.writerows(datos)

with open(archivo_csv, mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    print("\nContenido del archivo CSV:")
    for fila in reader:
        print(fila)


archivo_json = directorio / "datos.json"
datos_json = {
    "empresa": "TechCorp",
    "empleados": [
        {"nombre": "Ana", "puesto": "Desarrolladora"},
        {"nombre": "Carlos", "puesto": "Diseñador"}
    ]
}

with open(archivo_json, "w", encoding="utf-8") as f:
    json.dump(datos_json, f, indent=4, ensure_ascii=False)

with open(archivo_json, "r", encoding="utf-8") as f:
    contenido_json = json.load(f)
    print("\nContenido del archivo JSON:")
    print(contenido_json)


print("\nArchivos en 'mis_datos':")
for archivo in directorio.glob("*.*"):
    print(f"- {archivo.name} | Tamaño: {archivo.stat().st_size} bytes | Modificado: {datetime.fromtimestamp(archivo.stat().st_mtime)}")

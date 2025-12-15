from pathlib import Path

def escribir_texto(nombre_archivo, contenido):
    path = Path(nombre_archivo)
    path.write_text(contenido, encoding="utf-8")

def leer_texto(nombre_archivo):
    path = Path(nombre_archivo)
    if not path.exists():
        raise FileNotFoundError(f"El archivo '{nombre_archivo}' no existe.")
    return path.read_text(encoding="utf-8")

# Importaciones desde paquete utilidades
from utilidades import sumar, restar, multiplicar, dividir
from utilidades import escribir_texto, leer_texto
from utilidades import es_numero, es_entero

def main():
    print("=== DEMO DE MÓDULOS Y PAQUETES ===\n")

    # Uso de funciones matemáticas
    print("Sumar 5 + 3 =", sumar(5, 3))
    print("Restar 10 - 4 =", restar(10, 4))
    print("Multiplicar 6 * 7 =", multiplicar(6, 7))
    try:
        print("Dividir 10 / 0 =", dividir(10, 0))
    except ValueError as e:
        print("Error:", e)

    # Validaciones
    print("¿'123.45' es número?", es_numero("123.45"))
    print("¿'abc' es entero?", es_entero("abc"))

    # Manejo de archivos
    archivo = "demo.txt"
    contenido = "Este es un ejemplo usando módulos y paquetes."
    escribir_texto(archivo, contenido)
    texto_leido = leer_texto(archivo)
    print("Contenido del archivo:", texto_leido)

if __name__ == "__main__":
    main()

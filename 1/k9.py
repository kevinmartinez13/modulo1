from pathlib import Path


class MiError(Exception):
    pass

def calculadora_segura():
    print("\n=== CALCULADORA SEGURA ===")
    try:
        a = float(input("Ingresa el primer número: "))
        b = float(input("Ingresa el segundo número: "))
        operacion = input("Operación (+, -, *, /): ").strip()
        if operacion == "+":
            resultado = a + b
        elif operacion == "-":
            resultado = a - b
        elif operacion == "*":
            resultado = a * b
        elif operacion == "/":
            if b == 0:
                raise ZeroDivisionError("No se puede dividir entre cero.")
            resultado = a / b
        else:
            raise ValueError("Operación no válida.")
    except ValueError as e:
        print(f"Error de valor: {e}")
        return None
    except ZeroDivisionError as e:
        print(f"Error matemático: {e}")
        return None
    except Exception as e:
        print(f"Error inesperado: {e}")
        return None
    else:
        print(f"Resultado: {resultado}")
        return resultado
    finally:
        print("Operación calculadora finalizada.\n")

def leer_archivo_seguro():
    print("\n=== LECTOR DE ARCHIVOS ===")
    archivo = input("Ingresa el nombre del archivo a leer: ").strip()
    path = Path(archivo)
    try:
        if not path.exists():
            raise FileNotFoundError(f"El archivo '{archivo}' no existe.")
        if not path.is_file():
            raise MiError(f"'{archivo}' no es un archivo válido.")
        contenido = path.read_text()
    except FileNotFoundError as e:
        print(f"Error: {e}")
    except MiError as e:
        print(f"Error personalizado: {e}")
    except PermissionError:
        print(f"No tienes permisos para acceder al archivo '{archivo}'.")
    except Exception as e:
        print(f"Error inesperado: {e}")
    else:
        print("Contenido del archivo:")
        print(contenido)
    finally:
        print("Proceso de lectura finalizado.\n")

def menu_principal():
    while True:
        try:
            print("=== MENÚ PRINCIPAL ===")
            print("1. Calculadora segura")
            print("2. Leer archivo")
            print("3. Salir")
            opcion = input("Elige una opción (1-3): ").strip()
            if opcion == "1":
                calculadora_segura()
            elif opcion == "2":
                leer_archivo_seguro()
            elif opcion == "3":
                print("Saliendo del programa...")
                break
            else:
                print("Opción no válida. Intenta de nuevo.")
        except KeyboardInterrupt:
            print("\nPrograma interrumpido por el usuario (Ctrl+C). Saliendo...")
            break

if __name__ == "__main__":
    menu_principal()

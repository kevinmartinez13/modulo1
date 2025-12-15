def saludar():
    print("¡Hola! Bienvenido al programa")
    print("Espero que tengas un buen día")

def saludar_persona(nombre, apellido=""):
    if apellido:
        mensaje = f"¡Hola {nombre} {apellido}!"
    else:
        mensaje = f"¡Hola {nombre}!"
    return mensaje

def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    if imc < 18.5:
        categoria = "Bajo peso"
    elif imc < 25:
        categoria = "Peso normal"
    elif imc < 30:
        categoria = "Sobrepeso"
    else:
        categoria = "Obesidad"
    return round(imc, 2), categoria

def procesar_numeros(numeros):
    if not numeros:
        return None
    suma = sum(numeros)
    promedio = suma / len(numeros)
    maximo = max(numeros)
    minimo = min(numeros)
    estadisticas = {
        "suma": suma,
        "promedio": round(promedio, 2),
        "maximo": maximo,
        "minimo": minimo,
        "cantidad": len(numeros)
    }
    return estadisticas

def sumar_todos(*numeros):
    total = 0
    for numero in numeros:
        total += numero
    return total

def crear_perfil(**datos):
    perfil = {
        "nombre": datos.get("nombre", "Sin nombre"),
        "edad": datos.get("edad", 0),
        "ciudad": datos.get("ciudad", "No especificada"),
        "profesion": datos.get("profesion", "No especificada")
    }
    for clave, valor in datos.items():
        if clave not in perfil:
            perfil[clave] = valor
    return perfil

def menu_calculadora():
    print("=== CALCULADORA PERSONAL ===")
    print("1. Calcular IMC")
    print("2. Procesar lista de números")
    print("3. Sumar números")
    opcion = input("Elige una opción (1-3): ")
    if opcion == "1":
        peso = float(input("Peso (kg): "))
        altura = float(input("Altura (m): "))
        imc, categoria = calcular_imc(peso, altura)
        print(f"Tu IMC es {imc} - {categoria}")
    elif opcion == "2":
        numeros_str = input("Ingresa números separados por comas: ")
        numeros = [float(x.strip()) for x in numeros_str.split(",")]
        stats = procesar_numeros(numeros)
        if stats:
            print("Estadísticas:")
            for clave, valor in stats.items():
                print(f" {clave.title()}: {valor}")
    elif opcion == "3":
        numeros_str = input("Ingresa números separados por espacios: ")
        numeros = [float(x) for x in numeros_str.split()]
        resultado = sumar_todos(*numeros)
        print(f"La suma total es: {resultado}")

if __name__ == "__main__":
    saludar()
    mensaje = saludar_persona("Ana", "García")
    print(mensaje)
    mi_imc, mi_categoria = calcular_imc(70, 1.75)
    print(f"IMC: {mi_imc} - {mi_categoria}")
    mis_numeros = [10, 25, 30, 15, 40]
    estadisticas = procesar_numeros(mis_numeros)
    print(f"Estadísticas: {estadisticas}")
    mi_perfil = crear_perfil(
        nombre="Carlos",
        edad=30,
        ciudad="Madrid",
        hobby="Programación"
    )
    print(f"Perfil: {mi_perfil}")
    menu_calculadora()

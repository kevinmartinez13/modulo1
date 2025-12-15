print("=== PROGRAMA INTERACTIVO ===")
print("Por favor, ingresa tu información:")

nombre = input("¿Cuál es tu nombre? ")
apellido = input("¿Cuál es tu apellido? ")
edad = int(input("¿Cuántos años tienes? "))
altura = float(input("¿Cuál es tu altura en metros? (ej: 1.75) "))
peso = float(input("¿Cuál es tu peso en kg? "))
ciudad = input("¿En qué ciudad vives? ").strip().title()

imc = peso / (altura ** 2)
año_actual = 2024
año_nacimiento = año_actual - edad

print("\n" + "="*40)
print("RESUMEN DE TU INFORMACIÓN:")
print("="*40)
print(f"Nombre completo: {nombre} {apellido}")
print(f"Edad: {edad} años")
print(f"Año de nacimiento aproximado: {año_nacimiento}")
print(f"Ciudad: {ciudad}")
print(f"Altura: {altura} metros")
print(f"Peso: {peso} kg")
print(f"Tu IMC es: {round(imc, 2)}")

if imc < 18.5:
    categoria_imc = "Bajo peso"
elif imc < 25:
    categoria_imc = "Peso normal"
elif imc < 30:
    categoria_imc = "Sobrepeso"
else:
    categoria_imc = "Obesidad"

print(f"Categoría IMC: {categoria_imc}")

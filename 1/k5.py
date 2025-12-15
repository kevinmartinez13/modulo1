print("=== ITERACIÓN SOBRE LISTAS ===")
frutas = ["manzana", "banana", "naranja", "uva", "kiwi"]
for fruta in frutas:
    print(f"Me gusta la {fruta}")
    print(f"La {fruta} tiene {len(fruta)} letras")
    print("-" * 20)

print("\n=== USANDO RANGE() ===")
print("Tabla del 5:")
for i in range(1, 11):
    resultado = 5 * i
    print(f"5 x {i} = {resultado}")

print("\n=== NÚMEROS PARES DEL 0 AL 20 ===")
for numero in range(0, 21, 2):
    print(numero, end=" ")
print()

print("\n=== ENUMERATE: ÍNDICE Y VALOR ===")
colores = ["rojo", "verde", "azul", "amarillo"]
for indice, color in enumerate(colores, start=1):
    print(f"{indice}. Color: {color}")

print("\n=== PROCESAMIENTO DE NÚMEROS ===")
numeros = [12, 7, 23, 45, 8, 34, 19]
suma_total = 0
numeros_pares = []
numeros_impares = []

for numero in numeros:
    suma_total += numero
    if numero % 2 == 0:
        numeros_pares.append(numero)
        tipo = "par"
    else:
        numeros_impares.append(numero)
        tipo = "impar"
    print(f"{numero} es {tipo}")

print(f"\nResumen:")
print(f"Suma total: {suma_total}")
print(f"Promedio: {suma_total / len(numeros):.2f}")
print(f"Números pares: {numeros_pares}")
print(f"Números impares: {numeros_impares}")

print("\n=== BUCLES ANIDADOS ===")
print("Tabla de multiplicar (1-5):")
for i in range(1, 6):
    for j in range(1, 6):
        producto = i * j
        print(f"{producto:2d}", end=" ")
    print()

frutas = ["manzana", "banana", "naranja"]
numeros = [10, 25, 3, 47, 12]
lista_vacia = []
lista_mixta = ["Python", 2024, True, 3.14]

print("=== GESTIÓN DE LISTAS ===")
print(f"Frutas: {frutas}")
print(f"Cantidad de frutas: {len(frutas)}")
print(f"Primera fruta: {frutas[0]}")
print(f"Última fruta: {frutas[-1]}")

frutas.append("uva")
frutas.insert(1, "pera")
frutas.extend(["kiwi", "mango"])
print(f"Después de agregar: {frutas}")

frutas[0] = "manzana verde"
print(f"Después de modificar: {frutas}")

fruta_eliminada = frutas.pop()
frutas.remove("pera")
del frutas[1]
print(f"Fruta eliminada: {fruta_eliminada}")
print(f"Lista final: {frutas}")

numeros_ordenados = sorted(numeros)
numeros.sort()
numeros.reverse()
print(f"Números originales ordenados: {numeros_ordenados}")
print(f"Números modificados: {numeros}")

if "manzana verde" in frutas:
    posicion = frutas.index("manzana verde")
    print(f"'manzana verde' está en la posición {posicion}")

frutas.append("uva")
cantidad_uvas = frutas.count("uva")
print(f"Cantidad de 'uva': {cantidad_uvas}")

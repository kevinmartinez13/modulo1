print("GESTIÓN DE LISTA DE TAREAS")
print("=" * 30)

tareas = ["Estudiar Python", "Hacer ejercicio", "Comprar víveres"]

print("Tareas iniciales:")
for i, tarea in enumerate(tareas):
    print(f"{i+1}. {tarea}")

print("\n" + "-" * 30)

nueva_tarea = "Llamar al médico"
tareas.append(nueva_tarea)
print(f"Agregada: '{nueva_tarea}'")

tareas.insert(1, "Revisar emails")
print("Insertada 'Revisar emails' en posición 2")

print("\nTareas actualizadas:")
for i, tarea in enumerate(tareas):
    print(f"{i+1}. {tarea}")

print("\n" + "-" * 30)

tarea_completada = tareas.pop(0)
print(f"Completada: '{tarea_completada}'")

tareas[1] = "Hacer ejercicio en el parque"
print("Modificada tarea de ejercicio")

buscar = "Comprar víveres"
if buscar in tareas:
    posicion = tareas.index(buscar)
    print(f"'{buscar}' encontrada en posición {posicion + 1}")
else:
    print(f"'{buscar}' no encontrada")

print("\nTareas pendientes:")
for i, tarea in enumerate(tareas):
    print(f"{i+1}. {tarea}")

print(f"\nTotal de tareas pendientes: {len(tareas)}")

numeros = [5, 2, 8, 1, 9, 3]
print(f"\nLista de números: {numeros}")
print(f"Número mayor: {max(numeros)}")
print(f"Número menor: {min(numeros)}")
print(f"Suma total: {sum(numeros)}")

numeros.sort()
print(f"Lista ordenada: {numeros}")

numeros.sort(reverse=True)
print(f"Lista en orden descendente: {numeros}")

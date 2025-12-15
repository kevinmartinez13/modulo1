print("=== CREACIÓN DE DICCIONARIOS ===")

persona = {
    "nombre": "Ana García",
    "edad": 28,
    "ciudad": "Madrid",
    "profesion": "Ingeniera",
    "activo": True
}

configuracion = {}
producto = dict(nombre="Laptop", precio=899.99, stock=15)

print(f"Persona: {persona}")
print(f"Producto: {producto}")

print(f"\n=== ACCESO A VALORES ===")
print(f"Nombre: {persona['nombre']}")
print(f"Edad: {persona['edad']}")
telefono = persona.get("telefono", "No disponible")
print(f"Teléfono: {telefono}")

print(f"\n=== MODIFICAR DICCIONARIO ===")
persona["telefono"] = "+34 123 456 789"
persona["edad"] = 29
persona["hobbies"] = ["lectura", "natación", "fotografía"]
print(f"Persona actualizada: {persona}")

print(f"\n=== ELIMINAR ELEMENTOS ===")
profesion_eliminada = persona.pop("profesion")
del persona["activo"]
print(f"Profesión eliminada: {profesion_eliminada}")
print(f"Persona después de eliminar: {persona}")

print(f"\n=== ITERACIÓN SOBRE DICCIONARIOS ===")
print("Solo claves:")
for clave in persona.keys():
    print(f"- {clave}")

print("\nSolo valores:")
for valor in persona.values():
    print(f"- {valor}")

print("\nClaves y valores:")
for clave, valor in persona.items():
    print(f"{clave}: {valor}")

print(f"\n=== DICCIONARIOS ANIDADOS ===")
empresa = {
    "nombre": "TechCorp",
    "empleados": {
        "ana": {"puesto": "Desarrolladora", "salario": 45000},
        "carlos": {"puesto": "Diseñador", "salario": 40000},
        "lucia": {"puesto": "Gerente", "salario": 55000}
    },
    "ubicacion": {
        "pais": "España",
        "ciudad": "Barcelona",
        "direccion": "Calle Tech 123"
    }
}

print(f"Empresa: {empresa['nombre']}")
print(f"Salario de Ana: {empresa['empleados']['ana']['salario']}")
print(f"Ciudad: {empresa['ubicacion']['ciudad']}")

print(f"\n=== PROCESAMIENTO DE EMPLEADOS ===")
total_salarios = 0
for nombre, datos in empresa["empleados"].items():
    puesto = datos["puesto"]
    salario = datos["salario"]
    total_salarios += salario
    print(f"{nombre.title()}: {puesto} - {salario}")

promedio_salario = total_salarios / len(empresa["empleados"])
print(f"\nSalario promedio: {promedio_salario:.2f}")

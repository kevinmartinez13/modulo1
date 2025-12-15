from datetime import datetime, date, timedelta
import time

ahora = datetime.now()
print(f"Ahora: {ahora}")
hoy = date.today()
print(f"Hoy: {hoy}")

print(f"Español: {ahora.strftime('%d/%m/%Y')}")
print(f"ISO: {ahora.strftime('%Y-%m-%d')}")
print(f"Hora: {ahora.strftime('%H:%M:%S')}")

def calcular_edad(fecha_nacimiento):
    hoy = date.today()
    edad = hoy.year - fecha_nacimiento.year
    if (hoy.month, hoy.day) < (fecha_nacimiento.month, fecha_nacimiento.day):
        edad -= 1
    return edad

nacimiento = date(1990, 5, 15)
edad = calcular_edad(nacimiento)
print(f"Edad: {edad} años")

recordatorios = []

def agregar_recordatorio(mensaje, dias):
    fecha = datetime.now() + timedelta(days=dias)
    recordatorio = {"mensaje": mensaje, "fecha": fecha}
    recordatorios.append(recordatorio)
    print(f"Recordatorio agregado: '{mensaje}' para {fecha.strftime('%d/%m/%Y %H:%M:%S')}")

agregar_recordatorio("Reunión importante", 1)
agregar_recordatorio("Pagar facturas", 3)

print("\n--- LISTA DE RECORDATORIOS ---")
for r in recordatorios:
    print(f"{r['mensaje']} - Fecha: {r['fecha'].strftime('%d/%m/%Y %H:%M:%S')}")

def medir_tiempo(funcion):
    def wrapper():
        inicio = time.time()
        resultado = funcion()
        fin = time.time()
        tiempo = fin - inicio
        print(f"Tardó {tiempo:.4f} segundos")
        return resultado
    return wrapper

@medir_tiempo
def operacion_lenta():
    total = sum(range(1000000))
    return total

resultado = operacion_lenta()
print(f"Resultado operación lenta: {resultado}")

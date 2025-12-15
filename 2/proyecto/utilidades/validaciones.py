def es_numero(valor):
    try:
        float(valor)
        return True
    except ValueError:
        return False

def es_entero(valor):
    try:
        int(valor)
        return True
    except ValueError:
        return False

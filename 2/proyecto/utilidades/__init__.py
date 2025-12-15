# Definir API pública del paquete
from .matematicas import sumar, restar, multiplicar, dividir
from .archivos import escribir_texto, leer_texto
from .validaciones import es_numero, es_entero

__all__ = ['sumar', 'restar', 'multiplicar', 'dividir',
           'escribir_texto', 'leer_texto', 'es_numero', 'es_entero']

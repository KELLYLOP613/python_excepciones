#Ejemplo 19: Capturando la excepción Exception y mostrando su tipo y descripción
try:
    resultado = int("abc") / 0
except Exception as e:
    print(f"Se produjo un error: {type(e).__name__}")
    print(f"Descripción: {e}")
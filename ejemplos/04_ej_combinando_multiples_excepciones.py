#Ejemplo 4: Combinando múltiples excepciones
try:
    archivo = open("datos.txt", "r")
    valor = int(archivo.readline().strip())
    resultado = 100 / valor
except (FileNotFoundError, ValueError, ZeroDivisionError) as e:
    print(f"Ocurrió un error: {type(e).__name__}")
    print(f"Descripción: {e}")
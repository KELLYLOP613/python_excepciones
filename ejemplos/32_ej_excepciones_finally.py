#Ejemplo 32: Uso de finally para ejecutar código independientemente de si ocurre una excepción
try:
    1 / 0
except ZeroDivisionError:
    print("Capturada división por cero")
finally:
    # int("abc")  # descomentar reemplazaría la excepción original
    print("Bloque finally ejecutado")
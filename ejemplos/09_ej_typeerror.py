#Ejemplo 9: Capturando la excepción TypeError
try:
    resultado = "42" + 10
except TypeError:
    print("No se pueden sumar tipos diferentes")
#Ejemplo 16: Capturando la excepción NameError
try:
    print(variable_no_definida)
except NameError:
    print("La variable no está definida")
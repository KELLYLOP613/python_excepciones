#Ejemplo 10: Capturando la excepción ValueError
try:
    numero = int("abc")
except ValueError:
    print("La cadena no representa un número válido")
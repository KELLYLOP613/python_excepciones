#Ejemplo 6: Buenas prácticas en el manejo de excepciones
try:
    archivo = open("datos.txt", "r")
except FileNotFoundError:
    print("El archivo 'datos.txt' no existe")

try:
    contenido = archivo.read()
    numeros = [int(x) for x in contenido.split()]
except ValueError:
    print("El archivo contiene datos que no son números")
    archivo.close()

try:
    resultado = sum(numeros) / len(numeros)
    print(f"El promedio es: {resultado}")
except ZeroDivisionError:
    print("El archivo está vacío, no se puede calcular el promedio")

archivo.close()
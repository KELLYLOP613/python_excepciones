#Ejemplo 5: Uso práctico de excepciones
def obtener_edad():
    while True:
        try:
            edad = int(input("¿Cuál es tu edad? "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            return edad
        except ValueError:
            print("Por favor, introduce un número entero.")

edad_usuario = obtener_edad()
print(f"Tu edad es: {edad_usuario}")
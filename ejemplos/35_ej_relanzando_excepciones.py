#Ejemplo 35: Relanzando excepciones después de registrarlas
def procesar_archivo(ruta):
    try:
        with open(ruta, "r") as archivo:
            return archivo.read()
    except FileNotFoundError as e:
        print(f"Registrando error: {e}")
        raise  # Relanza la última excepción


try:
    procesar_archivo("config.txt")
except FileNotFoundError:
    print("El proceso principal detectó que el archivo no existe.")
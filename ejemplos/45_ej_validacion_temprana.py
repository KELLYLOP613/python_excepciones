#Ejemplo 45: Validar los datos de entrada lo antes posible para evitar errores posteriores y mejorar la robustez del código.
def procesar_datos(datos):
    if datos is None:
        raise ValueError("Los datos no pueden ser None")
    if not isinstance(datos, list):
        raise TypeError("Los datos deben ser una lista")
    if len(datos) == 0:
        raise ValueError("La lista de datos no puede estar vacía")

    resultado = []
    for item in datos:
        pass  # procesamiento principal
    return resultado
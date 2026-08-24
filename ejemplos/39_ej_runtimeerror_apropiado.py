#Ejemplo 39: Uso de RuntimeError apropiado
def conectar_a_servidor():
    if not hay_conexion_internet():
        raise RuntimeError("No hay conexión a Internet")
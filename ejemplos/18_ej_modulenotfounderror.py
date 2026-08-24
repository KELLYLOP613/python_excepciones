#Ejemplo 18: Capturando la excepción ModuleNotFoundError
try:
    import modulo_que_no_existe
except ModuleNotFoundError:
    print("El módulo no existe")
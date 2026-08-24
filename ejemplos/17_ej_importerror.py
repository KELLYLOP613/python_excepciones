#Ejemplo 17: Capturando la excepción ImportError
try:
    import biblioteca_inexistente
except ImportError:
    print("No se pudo importar el módulo")
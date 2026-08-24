#Ejemplo 44: Usar excepciones específicas en lugar de genéricas para proporcionar información más detallada sobre el error y facilitar la depuración.
import os

# Demasiado genérico
if not os.path.exists(ruta):
    raise Exception("Problema con el archivo")

# Mejor
if not os.path.exists(ruta):
    raise FileNotFoundError(f"No se encontró el archivo: {ruta}")
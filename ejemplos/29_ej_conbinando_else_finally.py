#Ejemplo 29: Este ejemplo combina el uso de else y finally en una estructura try-except para manejar la apertura y lectura de un archivo. Si el archivo no existe, se crea uno nuevo. Si se lee correctamente, se muestra su contenido. Finalmente, se asegura de cerrar el archivo sin importar si ocurrió un error o no.
try:
    archivo = open("datos.txt", "r")
    contenido = archivo.read()
except FileNotFoundError:
    print("El archivo no existe, se creará uno nuevo.")
    archivo = open("datos.txt", "w")
    archivo.write("Archivo creado automáticamente")
else:
    print(f"Contenido leído: {contenido}")
    # Este código solo se ejecuta si no hubo excepciones
finally:
    print("Operación de archivo completada.")
    archivo.close() # El archivo se cierra siempre, se haya abierto para leer o escribir
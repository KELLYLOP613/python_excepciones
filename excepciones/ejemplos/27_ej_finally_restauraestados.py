# Ejemplo 27: Este ejemplo muestra cómo usar un bloque finally para restaurar el estado del sistema después de intentar realizar una actualización. Independientemente de si la actualización tiene éxito o falla, el sistema volverá a su modo original.
modo_original = sistema.obtener_modo()
try:
    sistema.cambiar_modo("mantenimiento")
    realizar_actualizacion()
except ActualizacionError:
    print("La actualización falló")
finally:
    sistema.cambiar_modo(modo_original) #restaurar el modo original del sistema
#Ejemplo 43: Crear mensajes de error claros y específicos para que los usuarios puedan entender fácilmente qué salió mal y cómo solucionarlo.
# Poco útil
raise ValueError("Fecha inválida")

# Mejor
raise ValueError("La fecha '2023-13-45' no es válida. El formato debe ser YYYY-MM-DD")
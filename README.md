# Python · Manejo de Excepciones

Repositorio correspondiente al desarrollo de las evidencias de aprendizaje de la **GA1-220501096-01-AA1-EV05 – Python Intermedio: Manejo de Excepciones**, desarrollada como parte del curso **Python Avanzado** del programa **Tecnólogo en Análisis y Desarrollo de Software (ADSO)** del **SENA**.

## Descripción del proyecto

Este repositorio contiene la implementación práctica de los conceptos estudiados en el material de formación sobre **manejo de excepciones en Python**, replicando los ejemplos del recurso didáctico y desarrollando el reto propuesto por el instructor.

Cada sección incluye:

- Un archivo `.py` por cada **ejemplo** replicado del material, cubriendo `try-except`, tipos de excepciones específicas, `else`/`finally`, `raise` y excepciones personalizadas.
- Un proyecto para el **Reto de manejo de excepciones**: la función `dividir_numeros()`.

## Estructura del proyecto

```text
excepciones/
│── ejemplos/
│   ├── 01_ej_try_except.py
│   ├── 02_ej_excepciones_especificas.py
│   ├── 03_ej_info_excepcion.py
│   ├── 04_ej_combinando_multiples_excepciones.py
│   ├── 05_ej_uso_practico.py
│   ├── 06_ej_buenas_practicas.py
│   ├── 07_ej_zerodivisionerror.py
│   ├── 08_ej_overflowerror.py
│   ├── 09_ej_typeerror.py
│   ├── 10_ej_valueerror.py
│   ├── 11_ej_indexerror.py
│   ├── 12_ej_keyerror.py
│   ├── 13_ej_filenotfounderror.py
│   ├── 14_ej_permissionerror.py
│   ├── 15_ej_attributeerror.py
│   ├── 16_ej_nameerror.py
│   ├── 17_ej_importerror.py
│   ├── 18_ej_modulenotfounderror.py
│   ├── 19_ej_jerarquia_excepciones.py
│   ├── 20_ej_identificando_tipo_excepcion.py
│   ├── 21_ej_request.py
│   ├── 22_ej_else.py
│   ├── 23_ej_else_practico_lecturarchivo.py
│   ├── 24_ej_else_practico_api.py
│   ├── 25_ej_finally.py
│   ├── 26_ej_finally_conexion.py
│   ├── 27_ej_finally_restauraestados.py
│   ├── 28_ej_finally_registrafinalizacion.py
│   ├── 29_ej_conbinando_else_finally.py
│   ├── 30_ej_orden_ejecucion.py
│   ├── 31_ej_return.py
│   ├── 32_ej_excepciones_finally.py
│   ├── 33_ej_raise.py
│   ├── 34_ej_validacion_parametros.py
│   ├── 35_ej_relanzando_excepciones.py
│   ├── 36_ej_precondiciones_nocumplidas.py
│   ├── 37_ej_valueerror_apropiado.py
│   ├── 38_ej_typeerror_apropiado.py
│   ├── 39_ej_runtimeerror_apropiado.py
│   ├── 40_ej_relanzando_excepciones.py
│   ├── 41_ej_relanzar_from_e.py
│   ├── 42_ej_excepcion_personalizada.py
│   ├── 43_ej_mensajes_claros.py
│   ├── 44_ej_excepciones_especificas.py
│   ├── 45_ej_validacion_temprana.py
│   ├── 46_ej_documentacion_excepciones.py
│   └── 47_ej_validacion_entrada.py
│
│── reto/
│   └── dividir_numeros.py
│
│── images/
│   └── reto_dividir_numeros.png
│
│── README.md
```

## Temas aprendidos

### Módulo 1 · Try-except

Fundamentos del manejo de excepciones mediante la estructura `try-except`. Se replicaron ejemplos sobre captura genérica de errores, captura de excepciones específicas, acceso a la información del error con `as`, combinación de múltiples excepciones en una tupla y buenas prácticas para mantener los bloques `try` pequeños y específicos.

### Módulo 2 · Tipos comunes de excepciones

Identificación y manejo de las excepciones predefinidas más frecuentes en Python: `ZeroDivisionError`, `OverflowError`, `TypeError`, `ValueError`, `IndexError`, `KeyError`, `FileNotFoundError`, `PermissionError`, `AttributeError`, `NameError`, `ImportError` y `ModuleNotFoundError`. También se estudió la jerarquía de excepciones (`Exception`/`BaseException`) y el manejo de excepciones de bibliotecas externas como `requests`.

### Módulo 3 · Else y finally

Uso de las cláusulas `else` (código que se ejecuta solo si no hubo excepción) y `finally` (código que se ejecuta siempre, para liberar recursos, restaurar estados o registrar la finalización de un proceso). Se replicaron ejemplos sobre el orden de ejecución de estas cláusulas y su comportamiento junto con sentencias `return`.

### Módulo 4 · Lanzar excepciones (raise)

Lanzamiento de excepciones propias con `raise`, validación de parámetros y precondiciones, relanzamiento de excepciones (`raise` solo y `raise ... from e`), y creación de **excepciones personalizadas** heredando de `Exception`. Se aplicaron buenas prácticas como mensajes de error claros, uso de excepciones específicas, validación temprana y documentación de excepciones en los docstrings.

### Reto · Función `dividir_numeros()`

Desarrollo de una función que solicita al usuario dos números, los convierte a enteros y realiza la división entre ellos, manejando correctamente `ValueError` y `ZeroDivisionError` con mensajes personalizados, y mostrando siempre el mensaje `"Operación finalizada"` mediante un bloque `finally`.

## Evidencia de proyectos desarrollados

- **Ejemplos de manejo de excepciones:** réplica de los 47 ejemplos del material, organizados en `try-except`, tipos de excepciones, `else`/`finally` y `raise` (`ejemplos/`).
- **Reto de excepciones:** desarrollo de la función `dividir_numeros()` con manejo de `ValueError`, `ZeroDivisionError` y bloque `finally` (`reto/dividir_numeros.py`).

Todos los programas fueron probados y se ejecutan correctamente con Python 3.

## Cómo ejecutar el proyecto

```bash
cd excepciones

# Ejemplos de manejo de excepciones
python3 ejemplos/01_ej_try_except.py

# Reto: dividir_numeros
python3 reto/dividir_numeros.py
```

**Requisitos:** **Python 3.8 o superior** (no requiere librerías externas, salvo el ejemplo `21_ej_request.py`, que usa la librería `requests`).

## Capturas de ejecución

### Reto - dividir_numeros()

![Ejecución dividir_numeros](images/reto_dividir_numeros.png)

## Reflexión personal del aprendizaje

Este proyecto me permitió comprender la importancia del manejo de excepciones para escribir programas robustos, capaces de responder de forma controlada ante errores de entrada del usuario, de conversión de datos o de acceso a archivos, en lugar de detenerse abruptamente.

Al replicar los ejemplos del material fortalecí conceptos como la diferencia entre `except`, `else` y `finally`, el orden en que se ejecutan estas cláusulas, y la utilidad de capturar excepciones específicas en lugar de un bloque genérico.

También aprendí a **lanzar excepciones propias** con `raise`, a relanzarlas manteniendo el contexto original con `from e`, y a crear **excepciones personalizadas** heredando de `Exception`, lo cual resulta clave al desarrollar funciones o módulos que otras personas van a utilizar.

Finalmente, el desarrollo de la función `dividir_numeros()` me permitió aplicar todo lo aprendido en un caso concreto: validar la entrada del usuario, manejar errores específicos con mensajes claros y garantizar, mediante `finally`, que el programa siempre informe que la operación ha finalizado.

## Ambiente de desarrollo

- Python 3
- Visual Studio Code
- Git y GitHub

---

# Autor

**Kelly Johana Lopera Chica**

Aprendiz del programa **Tecnólogo en Análisis y Desarrollo de Software (ADSO)**

**Servicio Nacional de Aprendizaje (SENA)**
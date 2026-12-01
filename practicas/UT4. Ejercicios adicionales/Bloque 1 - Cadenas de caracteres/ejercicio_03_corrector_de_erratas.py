"""Ejercicio 3: Corrector de erratas.

Nivel: Básico.

Enunciado: Como las cadenas son inmutables, corregir una errata obliga a construir una
cadena nueva a partir de trozos de la original. Escribe tres funciones que devuelvan el
texto corregido, usando únicamente slicing y concatenación:

- cambiar_caracter(texto, posicion, nuevo), que sustituya el carácter de esa posición
  por otro;

- quitar_caracter(texto, posicion), que elimine el carácter de esa posición;

- e intercambiar_letras(texto, posicion), que intercambie el carácter de esa posición
  con el siguiente. Si la posición no es válida, la función debe devolver el texto sin
  cambios.

Corrige con ellas las erratas "Hela" → "Hola", "Holla" → "Hola" y "pyhton" → "python", y
comprueba que las variables originales conservan su valor.
"""


def cambiar_caracter(texto: str, posicion: int, nuevo: str) -> str:
    return texto[:posicion] + nuevo + texto[posicion+1:]


def quitar_caracter(texto: str, posicion: int) -> str:
    return texto[:posicion] + texto[posicion+1:]


def intercambiar_letras(texto: str, posicion: int) -> str:
    if posicion < 0 or posicion + 1 >= len(texto):
        return texto

    antes = texto[:posicion]
    primera = texto[posicion:posicion + 1]
    segunda = texto[posicion + 1:posicion + 2]
    despues = texto[posicion + 2:]
    return antes + segunda + primera + despues


original_cambio = "Hela"
original_eliminacion = "Holla"
original_intercambio = "pyhton"

print("Corregido:", cambiar_caracter(original_cambio, 1, "o"), "| Original:", original_cambio)
print("Corregido:", quitar_caracter(original_eliminacion, 2), "| Original:", original_eliminacion)
print("Corregido:", intercambiar_letras(original_intercambio, 2), "| Original:", original_intercambio)

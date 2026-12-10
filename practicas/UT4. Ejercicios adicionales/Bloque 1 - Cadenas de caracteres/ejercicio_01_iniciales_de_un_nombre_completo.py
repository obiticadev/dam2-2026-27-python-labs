"""Ejercicio 1: Iniciales de un nombre completo.

Nivel: Básico.

Enunciado: Escribe una función obtener_iniciales(nombre_completo) que reciba un nombre
completo, como "ana maría pérez gómez", y devuelva sus iniciales en mayúsculas, cada una
seguida de un punto ("A.M.P.G."). La función debe funcionar aunque haya espacios
sobrantes al principio, al final o entre las palabras. Utiliza .split(), la indexación
(palabra[0]) y el operador +.
"""


def obtener_iniciales(nombre_completo: str):
    lista = nombre_completo.split()
    salida = ""
    for palabra in lista:
        salida += palabra[0].upper() + "."

    return salida


print(obtener_iniciales("Esto es un ejemplo de enunciado"))

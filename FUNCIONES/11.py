"""
Ejercicio 2: Contar vocales en una lista de palabras
Descripción:
Escribe una función que reciba una lista de palabras y devuelva un diccionario con el conteo total de cada vocal (a, e, i, o, u) en todas las palabras. Usa bucles for anidados.
"""
lista_palabras = ["hola", "mundo", "python"]

def contar_vocales(lista_palabras): # Función para contar vocales en la lista de palabras
    vocales = 'aeiou' # Define las vocales a contar
    conteo = {v: 0 for v in vocales} # Inicializa el diccionario de conteo
    
    for palabra in lista_palabras: # Recorre cada palabra en la lista
        for letra in palabra.lower():
            if letra in conteo: # Si la letra es una vocal, incrementa su conteo
                conteo[letra] += 1 # Incrementa el conteo de la vocal encontrada        
    return conteo # Devuelve el diccionario con el conteo de vocales

resultado = contar_vocales(lista_palabras) 
print(resultado)
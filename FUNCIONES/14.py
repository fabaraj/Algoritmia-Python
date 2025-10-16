"""
Ejercicio 5: Juego de adivinación con historial
Descripción:
Crea una función que simule un juego donde el usuario debe adivinar un número secreto (entre 1 y 100). Guarda cada intento en una lista. Al final, muestra cuántos intentos tomó y la lista de intentos. Usa while para el ciclo del juego y for para mostrar el historial.
"""
def buscar_y_reemplazar(lista_frases, palabra_buscar, palabra_reemplazo):
   
    # Lista para almacenar las frases resultantes
    nueva_lista_frases = []

    # Bucle EXTERNO: Itera sobre cada frase en la lista de entrada
    for frase in lista_frases:
        # Dividir la frase en palabras (el separador por defecto es el espacio)
        palabras_en_frase = frase.split(" ")
        
        # Lista temporal para construir la frase modificada
        nueva_frase_palabras = []
        
        # Bucle INTERNO: Itera sobre cada palabra de la frase actual
        for palabra in palabras_en_frase:
            # Condicional: Comprueba si la palabra actual coincide con la palabra que buscamos
            if palabra == palabra_buscar:
                # Si coincide, agregamos la palabra de reemplazo
                nueva_frase_palabras.append(palabra_reemplazo)
            else:
                # Si no coincide, agregamos la palabra original
                nueva_frase_palabras.append(palabra)
        
        # Unir la lista de palabras modificadas de nuevo en una sola frase con espacios
        frase_modificada = " ".join(nueva_frase_palabras)
        
        # Agregar la frase final a la lista de resultados
        nueva_lista_frases.append(frase_modificada)
        
    return nueva_lista_frases

# --- PRUEBA DEL CÓDIGO ---

frases = ["Hola mundo", "Python es genial", "Hola a todos"]
palabra_buscar = "Hola"
palabra_reemplazo = "Adiós"

# Llama a la función para obtener el resultado
nuevas = buscar_y_reemplazar(frases, palabra_buscar, palabra_reemplazo)

print(f"Lista original: {frases}")
print(f"Buscando: '{palabra_buscar}', Reemplazando con: '{palabra_reemplazo}'")
print(f"Lista modificada: {nuevas}") 
# Salida: ['Adiós mundo', 'Python es genial', 'Adiós a todos']
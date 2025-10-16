"""
Ejercicio 4: Buscar y reemplazar en una lista de frases
Descripción:
Escribe una función que reciba una lista de frases, una palabra a buscar y una palabra de reemplazo. Devuelve una nueva lista con las frases modificadas. Usa bucles for y condicionales dentro.
"""
def buscar_y_reemplazar(lista_frases, palabra_buscar, palabra_reemplazo):

    nueva_lista_frases = []

    # Bucle EXTERNO: Itera sobre cada frase
    for frase in lista_frases:
        # 1. Dividir la frase en palabras individuales (usando el espacio como separador)
        palabras_en_frase = frase.split(" ")
        
        nueva_frase_palabras = []
        
        # Bucle INTERNO: Itera sobre cada palabra en la frase actual
        for palabra in palabras_en_frase:
            # 2. Condicional: Comprueba si la palabra actual es la que buscamos
            if palabra == palabra_buscar:
                # Si coincide, agrega la palabra de reemplazo a la lista
                nueva_frase_palabras.append(palabra_reemplazo)
            else:
                # Si NO coincide, agrega la palabra original
                nueva_frase_palabras.append(palabra)
        
        # 3. Unir la lista de palabras modificadas de nuevo en una sola frase
        frase_modificada = " ".join(nueva_frase_palabras)
        
        # 4. Agregar la frase resultante a la lista final
        nueva_lista_frases.append(frase_modificada)
        
    return nueva_lista_frases

# --- PRUEBA DEL CÓDIGO ---

frases = ["Hola mundo", "Python es genial", "Hola a todos"]

# La función busca "Hola" y lo reemplaza por "Adiós"
nuevas = buscar_y_reemplazar(frases, "Hola", "Adiós")

print(f"Lista original: {frases}")
print(f"Lista modificada: {nuevas}") 
# Salida: ['Adiós mundo', 'Python es genial', 'Adiós a todos']

# Prueba con otro ejemplo
frases_2 = ["La casa azul", "La casa es grande", "Casa es un nombre"]
resultado_2 = buscar_y_reemplazar(frases_2, "casa", "hogar")

print(f"\nLista modificada (con sensibilidad): {resultado_2}") 
# Salida: ['La casa azul', 'La hogar es grande', 'Casa es un nombre']
# NOTA: La sensibilidad a mayúsculas/minúsculas sigue activa: "Casa" (mayúscula) no se reemplazó.
# EJERCICIO 1: Promedio de Peso por Categoría de Edad (50 Personas)

# Inicializar contadores de personas
cont_ninos = 0
cont_jovenes = 0
cont_adultos = 0
cont_viejos = 0

# Inicializar acumuladores de peso
suma_peso_ninos = 0.0
suma_peso_jovenes = 0.0
suma_peso_adultos = 0.0
suma_peso_viejos = 0.0

# Bucle FOR para las 50 personas
for i in range(1, 51):
    print(f"\n--- Persona {i} de 50 ---")
    
    # Entrada de datos
    edad = int(input("Ingrese la edad: "))
    peso = float(input("Ingrese el peso: "))

    # Clasificación y acumulación de datos (Estructuras condicionales)
    if edad >= 0 and edad <= 12:
        cont_ninos = cont_ninos + 1
        suma_peso_ninos = suma_peso_ninos + peso
    elif edad >= 13 and edad <= 29:
        cont_jovenes = cont_jovenes + 1
        suma_peso_jovenes = suma_peso_jovenes + peso
    elif edad >= 30 and edad <= 59:
        cont_adultos = cont_adultos + 1
        suma_peso_adultos = suma_peso_adultos + peso
    elif edad >= 60:
        cont_viejos = cont_viejos + 1
        suma_peso_viejos = suma_peso_viejos + peso

# --- CÁLCULO Y MOSTRAR RESULTADOS ---
print("\n" + "="*40)
print("             RESULTADOS FINALES")
print("="*40)

# Categorías para el reporte final
categorias = [
    ("Niños (0-12)", cont_ninos, suma_peso_ninos),
    ("Jóvenes (13-29)", cont_jovenes, suma_peso_jovenes),
    ("Adultos (30-59)", cont_adultos, suma_peso_adultos),
    ("Viejos (60+)", cont_viejos, suma_peso_viejos)
]

for nombre, contador, suma_peso in categorias:
    print(f"\n--- Categoría: {nombre} ---")
    print(f"Cantidad de personas: {contador}")
    
    # Condicional para calcular el promedio o mostrar el mensaje especial
    if contador > 0:
        promedio_peso = suma_peso / contador
        print(f"Promedio de peso: {promedio_peso:.2f} kg")
    else:
        print(f"¡ATENCIÓN! Mensaje Especial: No se registraron personas en la categoría de {nombre.split()[0]}.")
# EJERCICIO 3: Zoólogo (Porcentaje por Categoría de Edad Animal)

# Inicializar contadores
cont_cat_a = 0
cont_cat_b = 0
cont_cat_c = 0
muestras = 0

# 1. Determinar el animal y el tamaño de la muestra
print("Seleccione el animal a estudiar:")
animal = input("Ingrese (E)lefante, (J)irafa, o (C)himpancé: ").upper()

# Estructura condicional para asignar el tamaño de la muestra
if animal == 'E':
    muestras = 20
    print(f"Se tomarán {muestras} muestras de Elefantes.")
elif animal == 'J':
    muestras = 15
    print(f"Se tomarán {muestras} muestras de Jirafas.")
elif animal == 'C':
    muestras = 40
    print(f"Se tomarán {muestras} muestras de Chimpancés.")
else:
    print("Animal no reconocido. Las muestras se establecen en 0.")
    
# 2. Bucle FOR para procesar las muestras
if muestras > 0:
    for i in range(1, muestras + 1):
        print(f"\n--- Muestra {i} de {muestras} ---")
        
        # Entrada de Edad (Asumimos entradas válidas)
        edad = int(input("Ingrese la edad del animal (años): "))
        
        # 3. Clasificación por categoría (Condicionales anidados)
        if edad >= 0 and edad <= 1:
            cont_cat_a = cont_cat_a + 1
        elif edad > 1 and edad < 3:
            cont_cat_b = cont_cat_b + 1
        elif edad >= 3:
            cont_cat_c = cont_cat_c + 1

    # 4. Calcular y mostrar porcentajes
    
    # Calcular Porcentajes
    porc_a = (cont_cat_a / muestras) * 100
    porc_b = (cont_cat_b / muestras) * 100
    porc_c = (cont_cat_c / muestras) * 100

    print("\n" + "="*40)
    print("         REPORTE DE PORCENTAJES")
    print("="*40)
    print(f"Total de Muestras analizadas: {muestras}")
    print(f"\nCategoría A (0-1 año): {cont_cat_a} animales. Porcentaje: {porc_a:.2f}%")
    print(f"Categoría B (>1 y <3 años): {cont_cat_b} animales. Porcentaje: {porc_b:.2f}%")
    print(f"Categoría C (3 años o más): {cont_cat_c} animales. Porcentaje: {porc_c:.2f}%")
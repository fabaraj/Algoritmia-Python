peso_max_kg=5,0

while peso_kg <= 0:
        peso = input("Ingrese el peso del paquete en kilogramos (kg): ")
        peso_kg = float(peso)
        if peso_kg <= 0:
            print("El peso debe ser un valor positivo. Inténtelo de nuevo.")

if peso_kg > peso_max_kg:
    print("Paquete rechazado")
    print(f"El paquete supera el peso máximo permitido de {peso_max_kg} kg.")
else:
    zona = -1
    print("Zonas de Destino:")
    print("  1 - América del Norte ($11.00/gramo)")
    print("  2 - América Central ($10.00/gramo)")
    print("  3 - América del Sur ($12.00/gramo)")
    print("  4 - Europa ($24.00/gramo)")
    print("  5 - Asia ($27.00/gramo)")

    while not (1 <= zona <= 5):
        zona = input("Ingrese el número de la zona de destino (1 a 5): ")
        zona = int(zona)
        if not (1 <= zona <= 5):
            print(" Zona no válida. Por favor, ingrese un número del 1 al 5.")
            print("Entrada no válida. Por favor, ingrese el número de zona.")
            zona = -1

    costo_por_gramo = 0.0
    nombre_zona = ""

    if zona == 1:
        costo_por_gramo = 11.00
        nombre_zona = "América del Norte"
    elif zona == 2:
        costo_por_gramo = 10.00
        nombre_zona = "América Central"
    elif zona == 3:
        costo_por_gramo = 12.00
        nombre_zona = "América del Sur"
    elif zona == 4:
        costo_por_gramo = 24.00
        nombre_zona = "Europa"
    elif zona == 5:
        costo_por_gramo = 27.00
        nombre_zona = "Asia"

    peso_gramos = peso_kg * 1000

    cobro_total = peso_gramos * costo_por_gramo

    print(f"Peso del paquete: {peso_kg:.2f} kg ({peso_gramos:.0f} gramos)")
    print(f"Zona de destino: {zona} - {nombre_zona}")
    print(f"Costo por gramo: ${costo_por_gramo:.2f}")
    print(f"El cobro total es: ${cobro_total:.2f}")
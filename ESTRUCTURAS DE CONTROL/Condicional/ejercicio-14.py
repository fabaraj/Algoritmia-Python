"""
Enunciado: La política de la compañía telefónica “Claro” es: los primeros cinco minutos cuestan $100 c/u, los siguientes tres, $80 c/u, los siguientes dos minutos, $70 c/u, y a partir del décimo minuto, $50 c/u. Además, se carga un impuesto de 3% si es domingo, y si es día hábil, 15% en turno matutino y 10% en vespertino. Realice un algoritmo para determinar cuánto debe pagar por una llamada.
"""
minutos = int(input("Ingrese la duración de la llamada en minutos: "))
dia = input("Ingrese el día de la semana (Lunes, Domingo, etc.): ").strip().lower()

turno = ""
if dia != "domingo":
    turno = input("Ingrese el turno (Matutino o Vespertino): ").strip().lower()

costo_minutos = 0
impuesto = 0.0

if minutos <= 0:
    print("Error: Los minutos deben ser positivos.")
    exit()

if minutos <= 5:
    costo_minutos = minutos * 100
elif minutos <= 8:
    costo_fijo = 5 * 100
    minutos_excedentes = minutos - 5
    costo_minutos = costo_fijo + (minutos_excedentes * 80)
elif minutos <= 10:
    costo_fijo = 740
    minutos_excedentes = minutos - 8
    costo_minutos = costo_fijo + (minutos_excedentes * 70)
else:
    costo_fijo = 880
    minutos_excedentes = minutos - 10
    costo_minutos = costo_fijo + (minutos_excedentes * 50)

if dia == "domingo":
    impuesto = 0.03
else:
    if turno == "matutino":
        impuesto = 0.15
    elif turno == "vespertino":
        impuesto = 0.10
    else:
        print("Advertencia: Turno no reconocido. Se aplicará impuesto matutino (15%).")
        impuesto = 0.15

monto_impuesto = costo_minutos * impuesto
costo_total = costo_minutos + monto_impuesto

print("\n--- Recibo de Llamada ---")
print(f"Duración: {minutos} minutos")
print(f"Día/Turno: {dia.capitalize()} / {turno.capitalize()}")
print(f"Costo por minutos: ${costo_minutos:,.2f}")
print(f"Impuesto aplicado: {impuesto*100:.0f}%")
print(f"Monto del impuesto: ${monto_impuesto:,.2f}")
print(f"Costo total a pagar: ${costo_total:,.2f}")
"""
Enunciado: Una frutería ofrece manzanas con descuento según la siguiente tabla: 0-2 kg: 0%, 2.01-5 kg: 10%, 5.01-10 kg: 15%, 10.01 en adelante: 20%. Determinar cuánto pagará una persona que compre manzanas.
"""
precio_manzanas = 20000

cantidad_kg = float(input("Ingrese la cantidad de kilogramos de manzanas a comprar: "))

descuento_porcentaje = 0.0

if cantidad_kg <= 2:
    descuento_porcentaje = 0.00
elif cantidad_kg <= 5:
    descuento_porcentaje = 0.10
elif cantidad_kg <= 10:
    descuento_porcentaje = 0.15
else:
    descuento_porcentaje = 0.20

monto_bruto = cantidad_kg * precio_manzanas
descuento_monto = monto_bruto * descuento_porcentaje
monto_final = monto_bruto - descuento_monto

print("Factura de Manzanas")
print(f"Kilogramos comprados: {cantidad_kg:.2f} kg")
print(f"Monto Bruto: ${monto_bruto:,.2f}")
print(f"Descuento aplicado: {descuento_porcentaje * 100:.0f}%")
print(f"Monto final a pagar: ${monto_final:,.2f}")
"""
Enunciado: En un supermercado se hace una promoción: si el número escogido al azar es menor que 74 el descuento es del 15%, si es mayor o igual a 74 el descuento es del 20%. Obtener cuánto dinero se le descuenta.
"""
import random

numero_limite = 74
descuento_menor = 0.15  # 15%
descuento_mayor = 0.20  # 20%

monto_compra = float(input("Ingrese el monto total de la compra: "))
numero_azar = random.randint(1, 100)

if numero_azar < numero_limite:
    descuento_porcentaje = descuento_menor
else:
    descuento_porcentaje = descuento_mayor

dinero_descontado = monto_compra * descuento_porcentaje
monto_final = monto_compra - dinero_descontado

print("\n--- Resultado de la Promoción ---")
print(f"Número de la suerte escogido: {numero_azar}")
print(f"Monto Bruto de la compra: ${monto_compra:,.2f}")
print(f"Descuento aplicado: {descuento_porcentaje * 100:.0f}%")
print(f"Dinero descontado: ${dinero_descontado:,.2f}")
print(f"Monto final a pagar: ${monto_final:,.2f}")
"""
14.	Un productor de leche lleva el registro de lo que produce en litros, pero cuando entrega, le pagan en galones. Realice un programa que ayude al productor a saber cuánto recibirá por la entrega de su producción de un día, sabiendo que 1 galón = 3.785 litros. (Se asume que el precio por galón es un dato fijo o también ingresado por el usuario).
"""
galon = 3.785
precio_por_galon = 1.800

produccion_litros = float(input("Ingrese la producción del día en litros: "))
precio_por_galon = float(input("Ingrese el precio actual que le pagan por galón: "))

galon = produccion_litros / galon
pago_total = galon * precio_por_galon

print(f"Galones entregados: {galon}: ")
print(f"El productor recibirá: {pago_total}: ")


# Mostrar la conversión con formato para 3 decimales
print(f"Producción en Litros: {produccion_litros:.2f} L")
print(f"Equivalente en Galones: {galon} galones")
print(f"Precio por Galón: ${precio_por_galon}")
print(f"El pago total a recibir es: ${pago_total: }")
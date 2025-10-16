"""
28. El dueño de una tienda compra un artículo a un precio determinado. Obtener el precio en
que lo debe vender para obtener una ganancia del 30%.
"""
precio_articulo = float(input("Ingrse el precio del artículo: "))

ganancia = precio_articulo * 0.30
precio_venta = precio_articulo + ganancia

print(f"El precio de venta para obtener un 30% de ganancia debe ser: ${precio_venta:.2f} pesos")
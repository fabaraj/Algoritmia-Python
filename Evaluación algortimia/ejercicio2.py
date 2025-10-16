descuento=0.15
descuento2=0.08
valor_traje=float(input("Ingresar el valor del traje: "))
if valor_traje > 250000:
    descuento=valor_traje*descuento
    precio_final=valor_traje-descuento
else:
    descuento=valor_traje*descuento2
    precio_final=valor_traje-descuento2
print(f"El valor del traje es de: ${valor_traje},\nEl descuento es de: ${descuento}\nEl precio final es de: ${precio_final}").2f}")
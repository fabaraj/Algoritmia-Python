"""
Enunciado: Lea dos números X y Y e imprima ambos números si por lo menos uno de ellos es positivo.
"""
x = float(input("Ingrese un número para X: "))
y = float(input("Ingrese un número para Y: "))
if x > 0 or y > 0:
    print("\n¡Condición cumplida! Al menos uno de los números es positivo.")
    print(f"Número X: {x}")
    print(f"Número Y: {y}")
else:
    print("\nCondición NO cumplida.")
    print(f"Ambos números (X={x} y Y={y}) son negativos o cero.")
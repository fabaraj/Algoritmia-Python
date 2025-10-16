"""
Ejercicio 07.
Categoría: Compuesto
Enunciado: Para un salario bruto hasta de $1.300.000 no hay retención. Para un salario bruto de $1.300.001 a $3.000.000 el porcentaje de retención es de 5%. Para un salario bruto mayor a $3.000.000 el porcentaje de retención es del 8%. Imprimir el nombre del empleado, el salario bruto, el valor de la retención y el salario neto.
"""
salario_limte_1 = 1300000
salario_limite_2 = 3000000
retencion_2 = 0.05
retencion_3 = 0.08

nombre_empleado = input("Ingrese el nombre del empleado: ")
salario_bruto = float(input("Ingrese el salario bruto: "))

porcentaje_retencion = 0.0

if salario_bruto <= salario_limte_1:
    porcentaje_retencion = 0.0
elif salario_bruto <= salario_limite_2:
    porcentaje_retencion = retencion_2
else:
    porcentaje_retencion = retencion_3

valor_retencion = salario_bruto * porcentaje_retencion
salario_neto = salario_bruto - valor_retencion

print("\nRecibo de Nómina")
print(f"Nombre del empleado: {nombre_empleado}")
print(f"Salario Bruto: ${salario_bruto:,.2f}")
print(f"Porcentaje de Retención: {porcentaje_retencion * 100:.0f}%")
print(f"Valor de la Retención: ${valor_retencion:,.2f}")
print(f"Salario Neto a Pagar: ${salario_neto:,.2f}")
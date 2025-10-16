"""
37. Una juguetería tiene mucho éxito en dos de sus productos: payasos y muñecas. Suele
hacer ventas por internet y la empresa de logística les cobra por peso de cada paquete.
Deben calcular el peso de los payasos y muñecas que saldrán en cada paquete a demanda.
Cada payaso pesa 112 g y cada muñeca 75 g. Escribir un programa que lea el número de
payasos y muñecas vendidos en el último pedido y calcule el peso total del paquete que
será enviado.
"""
peso_payaso = 112
peso_muñeca = 75
numero_payasos = int(input("Ingrese el número de payasos vendidos: "))
numero_muñecas = int(input("Ingrese el número de muñecas vendidas: "))
peso_total = (numero_payasos * peso_payaso) + (numero_muñecas * peso_muñeca)
print("El peso total del paquete es de:", peso_total, "gramos")
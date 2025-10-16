"""
5. Escribir un programa que solicite al usuario dos números y los almacene en dos variables. En otra variable, almacenar el resultado de la suma de esos dos números y luego mostrar ese resultado en pantalla. A continuación, el programa debe solicitar al usuario que ingrese un tercer número, el cual se debe almacenar en una nueva variable. Por último, mostrar en pantalla el resultado de la multiplicación de este nuevo número por el resultado de la suma anterior.
"""
num1 = float(input("Ingrese un numero: "))
num2 = float(input("Ingrese un numero: "))
suma = num1 + num2
print(f"El resultado de la suma es: {suma}")

num3 = float(input("Ingrese un numero: "))
producto = suma * num3
print(producto)

print(f"El resultado de sumar {num1} y {num2} es {suma} y multiplicado por {num3} da como resultado: {producto}")
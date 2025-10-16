# 6. Mostrar el resultado de la división y el módulo (resto) de dos números ingresados por el usuario.
num1 = float(input("Ingresar un numero: "))
num2 = float(input("Ingresar un numero: "))
division = (num1/num2)
modulo = num1 % num2

print(f"Entre {num1} dividido en {num2} es igual a: {division} y el resto es: {modulo}")
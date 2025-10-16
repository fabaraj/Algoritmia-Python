
producto1 = input("Ingresar el nombre del producto 1: ")
cant_prod_1 = int(input(f"Ingrese cantidad de {producto1}: "))
precio_1 = int(input(f"Ingrese el precio del {producto1}: "))

producto_2 = input("Ingresar el nombre del producto 2: ")
cant_prod_2 = int(input(f"Ingrese cantidad de {producto_2}: "))
precio_2 = int(input(f"Ingrese el precio del {producto_2}: "))

producto_3 = input("Ingresar el nombre del producto 3: ")
cant_prod_3 = int(input(f"Ingrese cantidad de {producto_3}: "))
precio_3 = int(input(f"Ingrese el precio del {producto_3}: "))

subtotal = (precio_1*cant_prod_1) + (precio_2*cant_prod_2) + (precio_3*cant_prod_3)
iva = subtotal * 0.08

print(f"Tu compra es de ${subtotal+iva} pesos colombianos")


"""

#print("El area del triangulo de base: {} y altura: {} es de area: {}".format(base, altura, area))
#print("El area del triangulos de base: %s y altura: %s es de area: %s" %(base, altura, area))


"""
#Algoritmo Nombre de usuario
#Entrada
nombre = input("Nombre de usuario: ")
n = int(input("Ingresa un numero: "))
#Proceso
resultado = (nombre + "\n") * n
#Salida
print(resultado)




#Algoritmo que suma 1 hasta n
#------------------------------------
#Entrada
n = int(input("ingrese un numero n: "))
#Proceso
operacion = (n*(n+1)/2)
#Salida
print("La suma de 1 hasta {} es {}".format(n, operacion))


#Algoritmo para sumar dos numeros
#Datos de entrada
numero_1 = int(input("Ingrese el numero 1: "))
numero_2 = int(input("Ingrese el numero 2: "))
#Proceso
resultado = numero_1 + numero_2
#Salida
print("La suma de {} + {} = {}".format(numero_1, numero_2, resultado))
"""
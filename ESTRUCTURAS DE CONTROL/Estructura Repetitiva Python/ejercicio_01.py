"""
Calcular la suma de todos los n numeros enteros ingressados , la suma de los pares y la suma de los impares.
"""

cantidad = int(input("Ingrese la cantidad de numeros: "))
suma=0
par=0
impar=0

for i in range(0,cantidad+1):
    numero = int(input("Digite un numero: "))
    suma=suma+numero
    if numero % 2 == 0:
        par=par+numero
    else:
        impar=impar+numero
print(f"La suma total es: {suma}")
print(f"La suma de los numeros pares es: {par}")
print(f"La suma de los numeros impares es: {impar}")
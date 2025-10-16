#Función que recibe y retorna
import os
def suma (valor1,valor2):
    resultado=valor1+valor2
    return resultado
valor1=int(input("Ingrese el primer valor: "))
valor2=int(input("Ingrese el segundo valor: "))
respuesta=suma(valor1,valor2)
print(respuesta)

#Resta
def resta (valor1,valor2):
    resultado=valor1-valor2
    return resultado
valor1=int(input("Ingrese el primer valor: "))
valor2=int(input("Ingrese el segundo valor: "))
respuesta=resta(valor1,valor2)
print(respuesta)

#Multiplicación
def multiplicacion (valor1,valor2):
    resultado=valor1*valor2
    return resultado

def division (n1,n2):
    if valor2!=0:
        resultado=valor1/valor2
        return resultado
    else:
        print("Division no se puede hacer")

while True:
    os.system("cls")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("Salir")
    opcion=int(input("Digite la opción: "))
    
    match (opcion):
        case 1:
            valor1=int(input("Ingrese el primer valor: "))
            valor2=int(input("Ingrese el segundo valor: "))
            print(suma(valor1,valor2))
        case 2:
            valor1=int(input("Ingrese el primer valor: "))
            valor2=int(input("Ingrese el segundo valor: "))
            print(resta(valor1,valor2))
        case 3:
            valor1=int(input("Ingrese el primer valor: "))
            valor2=int(input("Ingrese el segundo valor: "))
            print(multiplicacion(valor1,valor2))
        case 4:
            valor1=int(input("Ingrese el primer valor: "))
            valor2=int(input("Ingrese el segundo valor: "))
            print(division(valor1,valor2))
        case 5:
            break
        case _:
            print("opcion inválida")
    input("Presione cualquier tecla...")

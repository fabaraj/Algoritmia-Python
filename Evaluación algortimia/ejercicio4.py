menores=0
mayores=0
iguales=0
cant=int(input("Cuantos numeros desea evaluar: "))
for i in range(1,cant+1):
    num=int(input(f"Digite el numero {i} : "))
    if num<0:
        menores+=1
    elif num==0:
        iguales+=1
    else:
        mayores+=1
          
print(f"Cantidad de numeros menores de 0: {menores}")
print(f"Cantidad de numeros iguales de 0: {iguales}")   
print(f"Cantidad de numeros mayor de 0: {mayores}")
print(f"Total de numeros ingresados: {cant}")
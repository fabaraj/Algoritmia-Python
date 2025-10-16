"""
16.	Escribir un programa que pida al usuario su peso (en kg) y estatura (en metros), calcule el índice de masa corporal (IMC = peso / estatura²), lo almacene en una variable y muestre por pantalla la frase "Tu índice de masa corporal es: <IMC>", donde <IMC> es el valor calculado.
"""
#Solicitar al usuario peso y altura para calcular su masa corporal
peso = float(input("Ingresa su peso: "))
estatura = float(input("Ingresa su estatura: "))
imc = (peso/estatura)
print(f"Tu índice de masa corporal es: {imc}.")
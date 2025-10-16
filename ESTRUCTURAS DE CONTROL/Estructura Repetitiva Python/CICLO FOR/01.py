saldo=0  #acumulador
visitas=0 #contador
for i in range(0,10): #ingreso al banco
    visitas=visitas+1
    plata=float(input("Ingrese el valor a invertir en su cuenta: $ "))
    saldo=saldo+plata
    print(f"La visista {visitas} al banco se consigno ${plata} y su nuevo saldo es de ${saldo}")
    print(f"Total visitas: {visitas}")
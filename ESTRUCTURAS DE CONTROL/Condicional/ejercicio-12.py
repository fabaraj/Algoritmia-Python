capital = float(input("Ingrese el monto del capital a invertir: "))
tasa_anual = float(input("Ingrese la tasa de interés anual: "))


intereses = capital * tasa_anual

print(f"Intereses generados: ${intereses:,.2f}")

if intereses > 7000:
    capital_final = capital + intereses
    print("Los intereses exceden $7,000 y serán reinvertidos.")
    print(f"El monto final en la cuenta es: ${capital_final:,.2f}")
else:
    capital_final = capital
    print("Los intereses no exceden $7,000 y no serán reinvertidos.")
    print(f"El monto final en la cuenta (sin reinversión) es: ${capital_final:,.2f}")
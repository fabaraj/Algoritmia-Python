#dia = input("Ingrese un día de la semana: ").title()
dia = "viernes"
match dia:
    case "lunes":
        print("Inicio de la semana")
    case "viernes":
        print("Casi fin de semana")
    case "sábado" | "domingo":  # varios valores con |
        print("Fin de semana")
    case _:
        print("Día laboral normal")
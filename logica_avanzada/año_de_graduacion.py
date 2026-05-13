año_actual = int(input("año actual: "))
año_de_graduacion = int(input("año de graduacion: "))
diferencia = año_de_graduacion - año_actual

if diferencia == 1:
    print("¡casi terminas!")
elif diferencia > 1:
    print(f"faltan {diferencia} años.")
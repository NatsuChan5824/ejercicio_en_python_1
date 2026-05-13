cantidad = int(input("cantidad de articulos: "))
if cantidad > 12:
    print("descuento del 15%")
elif 6 <= cantidad <= 12:
    print("descuento del 5%")
else:
    print("sin descuento")
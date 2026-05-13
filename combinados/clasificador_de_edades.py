edad = int(input("ingresa tu edad: "))
if 0 <= edad <= 12:
    print("niño")
elif 13 <= edad <= 17:
    print("adolescente")
elif 18 <= edad <= 64:
    print("adulto")
else:
    print("adulto mayor")
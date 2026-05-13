numero_secreto = 7
intento = int(input("adivina el numero: "))

if intento == numero_secreto:
    print("¡felicidades! adivinaste.")
elif intento > numero_secreto:
    print("muy alto")
else:
    print("muy bajo")
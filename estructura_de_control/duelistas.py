jugador1 = int(input("nivel jugador 1: "))
jugador2 = int(input("nivel jugador 2: "))
if jugador1 > jugador2:
    print("jugador 1 tiene el nivel mas alto")
elif jugador2 > jugador1:
    print("jagador 2 tiene el nivel mas alto")
else:
    print("ambos son iguales")
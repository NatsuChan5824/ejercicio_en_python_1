saldo = float(input("saldo en cuenta: "))
retiro = float(input("monto a retirar: "))
if retiro <= saldo:
    print(f"operacion exitosa. saldo restante: {saldo - retiro}")
else:
    print("fondos insuficientes")
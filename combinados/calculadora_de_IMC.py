peso = float(input("peso (kg): "))
altura = float(input("altura (m): "))
imc = peso / (altura ** 2)

if imc > 25:
    print(f"tu IMC es {imc:.2f}: tienes sobrepeso")
else:
    print(f"tu IMC es {imc:.2f}: peso normal")
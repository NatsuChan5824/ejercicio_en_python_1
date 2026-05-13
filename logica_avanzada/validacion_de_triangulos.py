a = float(input("lado A: "))
b = float(input("lado B: "))
c = float(input("lado C: "))

if (a + b > c) and (a + c > b) and (b + c > a):
    print("pueden formar un triangulo")
else:
    print("no pueden formar un triangulo")
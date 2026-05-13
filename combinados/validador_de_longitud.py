contra = input("nueva contraceña: ")
if len(contra) >= 10:
    print("contraseña valida")
else:
    faltan = 10 - len(contra)
    print(f"faltan {faltan} caracteres")
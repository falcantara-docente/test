nombres = []

while True: 
    nombre = input("Ingrese el nombre o si desea salir escriba no: ").upper()

    if nombre == "NO":
        print("Saliendo...")
        break
    else:
        nombres.append(nombre)

if len(nombres) == 0:
    print("Sin registros en la lista...")
else:
    print(f'Lista inicial: {nombres}')
    caracteres = len(min(nombres, key=len))
    eliminados = [eliminado for eliminado in nombres if len(eliminado) == caracteres]
    # Convertimos a conjuntos y restamos
    resultado = list(set(nombres) - set(eliminados))
    print(resultado) 
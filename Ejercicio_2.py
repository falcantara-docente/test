nombres = []
apellidos = []

cantidad_registros = int(input("Cantidad: "))

for i in range(cantidad_registros):
    print(f'Ingrese los datos del registro {i+1}')
    nombre = input("Ingrese su nombre: ")
    apellido = input("Ingrese su apellido: ")

    nombres.append(nombre)
    apellidos.append(apellido)

print(nombres)
print(apellidos)

for i in range(cantidad_registros):
    print(f'{nombres[i]} {apellidos[i]}')

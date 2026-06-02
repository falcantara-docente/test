nombres = []

for i in range(3): #0+1, 1+1, 2+3 
    while True:
        nombre = input(f'Ingrese un nombre {i+1}: ')
        if len(nombre) >= 3:
            nombres.append(nombre)        
            break
        else:
            print(f'Debe tener más de 3 letras el nombre.')

longitud_maxima = max(len(nombre) for nombre in nombres)    

ganadores = [nombre for nombre in nombres if len(nombre) == longitud_maxima]

for nombre in ganadores:
    print(f'ganador: {nombre}')
    
print(f'longitud_max {longitud_maxima}')
print(ganadores)
#nombre_mayor = max(nombres, key=len)

#print(f'el nombre mayor es: {nombre_mayor} y tiene {len(nombre_mayor)} letras')

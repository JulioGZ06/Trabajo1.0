'''
Ejercicio #8
Crear un programa que muestre las tablas de multiplicar del 1 al 10

Ejemplo
1 x 1 = 1
1 x 2 = 2
...
1 x 10 = 10

2 x 1 = 2
2 x 2 = 4
...
2 x 10= 20

...
10 x 1 = 10
10 x 2 = 20
...
10 x 10 = 100
'''
class Ejercicio8:
    def generar_tablas(self):
        for numero in range(1, 11):
            print(f"Tabla del {numero}:")
            for i in range(1, 11):
                print(f"{numero} x {i} = {numero * i}")
            print()
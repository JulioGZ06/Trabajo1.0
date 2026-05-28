'''
Ejercicio #7
Crear un programa que pida un número y genere su tabla de multiplicar.

Ejemplo
Número = 3

3 x 1 = 3
3 x 2 = 6
...
3 x 10 = 30
'''
class Ejercicio7:
    def __init__(self, numero=0):
        self.numero = numero
        
    def leer_datos(self):
        self.numero = int(input("Número: "))
        
    def generar_tabla(self):
        for i in range(1, 11):
            print(f"{self.numero} x {i} = {self.numero * i}")
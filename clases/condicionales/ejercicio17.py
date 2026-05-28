'''
Escribir un programa que pida al usuario dos números y muestre por pantalla su división. Si el divisor es cero el programa debe mostrar un error.
'''
from clases.condicionales.ejercicio4 import Ejercicio4
class Ejercicio17:
    def __init__(self, dividendo=0, divisor=0):
        self.dividendo = dividendo
        self.divisor = divisor
        
    def leer_datos(self):
        self.dividendo = int(input("Dividendo: "))
        self.divisor = int(input("Divisor: "))
        
    def calcular_division(self):
        if self.divisor == 0:
            return "Error: El divisor no puede ser cero"
        else:
            return self.dividendo / self.divisor
        
    def imprimir_division(self):
        print(f"Resultado: {self.calcular_division()}")
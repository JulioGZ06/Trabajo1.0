'''
Ejercicio #11
Escribir un programa que pida al usuario un número entero positivo y muestre por pantalla todos los números impares desde 1 hasta ese número separados por comas
'''
class Ejercicio11:
    def __init__(self, numero=0):
        self.numero = numero
        
    def leer_datos(self):
        self.numero = int(input("Número entero positivo: "))
        
    def imprimir_impares(self):
        impares = [str(i) for i in range(1, self.numero + 1) if i % 2 != 0]
        print(", ".join(impares))
'''
Ejercicio #21
Escribir un programa que pida al usuario dos números enteros y muestre por pantalla el valor de entre da un cociente y un resto .
'''
class Ejercicio21:
    def __init__(self, numero1=0, numero2=0):
        self.numero1 = numero1
        self.numero2 = numero2
        
    def leer_datos(self):
        self.numero1 = int(input("Número entero 1: "))
        self.numero2 = int(input("Número entero 2: "))
        
    def imprimir_cociente_resto(self):
        if self.numero2 != 0:
            cociente = self.numero1 // self.numero2
            resto = self.numero1 % self.numero2
            print(f"Cociente: {cociente}, Resto: {resto}")
        else:
            print("Error: No se puede dividir por cero.")
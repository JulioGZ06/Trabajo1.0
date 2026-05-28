'''
Ejercicio #14
Escribir un programa que pida al usuario un número entero y muestre por pantalla si es un número primo o no.
'''
class Ejercicio14:
    def __init__(self, numero=0):
        self.numero = numero
        
    def leer_datos(self):
        self.numero = int(input("Número entero: "))
        
    def es_primo(self):
        if self.numero < 2:
            return False
        for i in range(2, int(self.numero ** 0.5) + 1):
            if self.numero % i == 0:
                return False
        return True
    
    def imprimir_resultado(self):
        if self.es_primo():
            print(f"{self.numero} es un número primo.")
        else:
            print(f"{self.numero} no es un número primo.")
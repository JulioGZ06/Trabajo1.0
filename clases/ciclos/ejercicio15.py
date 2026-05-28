'''
Ejercicio #15
Escribir un programa que pida al usuario una palabra y luego muestre por pantalla una a una las letras de la palabra introducida empezando por la última
'''
class Ejercicio15:
    def __init__(self, palabra=""):
        self.palabra = palabra
        
    def leer_datos(self):
        self.palabra = input("Palabra: ")
        
    def imprimir_letras_invertidas(self):
        for letra in reversed(self.palabra):
            print(letra)
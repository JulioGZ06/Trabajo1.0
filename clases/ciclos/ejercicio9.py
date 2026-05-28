'''
Ejercicio #9
Escribir un programa que pida al usuario una palabra y la muestre por pantalla 10 veces.
'''
class Ejercicio9:
    def __init__(self, palabra=""):
        self.palabra = palabra
        
    def leer_datos(self):
        self.palabra = input("Palabra: ")
        
    def imprimir_palabra(self):
        for _ in range(10):
            print(self.palabra)
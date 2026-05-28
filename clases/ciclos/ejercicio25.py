'''
Ejercicio #25
Escribir un programa que pida al usuario que introduzca una frase en la consola y muestre por pantalla la frase invertida.
'''
class Ejercicio25:
    def __init__(self, frase=""):
        self.frase = frase
        
    def leer_datos(self):
        self.frase = input("Frase: ")
        
    def imprimir_frase_invertida(self):
        frase_invertida = self.frase[::-1]
        print(f"Frase invertida: {frase_invertida}")
'''
Ejercicio #16
Escribir un programa en el que se pregunte al usuario por una frase y una letra, y muestre por pantalla el número de veces que aparece la letra en la frase.
'''
class Ejercicio16:
    def __init__(self, frase="", letra=""):
        self.frase = frase
        self.letra = letra
        
    def leer_datos(self):
        self.frase = input("Frase: ")
        self.letra = input("Letra: ")
        
    def contar_letra(self):
        contador = self.frase.count(self.letra)
        print(f"La letra '{self.letra}' aparece {contador} veces en la frase.")
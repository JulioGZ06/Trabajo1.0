'''
Ejercicio #10
Escribir un programa que pregunte al usuario su edad y muestre por pantalla todos los años que ha cumplido (desde 1 hasta su edad).
'''
class Ejercicio10:
    def __init__(self, edad=0):
        self.edad = edad
        
    def leer_datos(self):
        self.edad = int(input("Edad: "))
        
    def imprimir_edad(self):
        for i in range(1, self.edad + 1):
            print(f"Has cumplido {i} años.")
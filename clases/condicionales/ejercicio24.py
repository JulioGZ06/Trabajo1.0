'''
Ejercicio #24
Escribir un programa para una empresa que tiene salas de juegos para todas las edades y quiere calcular de forma automática el precio que debe cobrar a sus clientes por entrar. El programa debe preguntar al usuario la edad del cliente y mostrar el precio de la entrada. Si el cliente es menor de 4 años puede entrar gratis, si tiene entre 4 y 18 años debe pagar 5€ y si es mayor de 18 años,
'''
class Ejercicio24:
    def __init__(self, edad=0):
        self.edad = edad
        
    def leer_datos(self):
        self.edad = int(input("Edad: "))
        
    def calcular_precio(self):
        if self.edad < 4:
            return "Entrada gratis"
        elif self.edad <= 18:
            return "Precio de la entrada: 5€"
        else:
            return "Precio de la entrada: 10€"
        
    def imprimir_precio(self):
        print(self.calcular_precio())
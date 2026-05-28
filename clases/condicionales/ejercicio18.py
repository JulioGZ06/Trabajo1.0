'''
Los alumnos de un curso se han dividido en dos grupos A y B de acuerdo al sexo y el nombre. El grupo A esta formado por las mujeres con un nombre anterior a la M y los hombres con un nombre posterior a la N y el grupo B por el resto. Escribir un programa que pregunte al usuario su nombre y sexo, y muestre por pantalla el grupo que le corresponde.
'''

class Ejercicio18:
    def __init__(self, nombre="", sexo=""):
        self.nombre = nombre
        self.sexo = sexo
        
    def leer_datos(self):
        self.nombre = input("Nombre: ")
        self.sexo = input("Sexo (M/F): ")
        
    def calcular_grupo(self):
        if (self.sexo == "F" and self.nombre[0].upper() < "M") or (self.sexo == "M" and self.nombre[0].upper() > "N"):
            return "Grupo A"
        else:
            return "Grupo B"
        
    def imprimir_grupo(self):
        print(f"El grupo que le corresponde es: {self.calcular_grupo()}")
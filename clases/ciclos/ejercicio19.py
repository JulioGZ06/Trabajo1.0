'''
Ejercicio #19
Escribir un programa que pregunte el nombre del usuario en la consola y después de que el usuario lo introduzca muestre por pantalla la cadena ¡Hola !, donde es el nombre que el usuario haya introducido.
'''
class Ejercicio19:
    def __init__(self, nombre=""):
        self.nombre = nombre
        
    def leer_datos(self):
        self.nombre = input("Nombre: ")
        
    def imprimir_saludo(self):
        print(f"¡Hola {self.nombre}!")
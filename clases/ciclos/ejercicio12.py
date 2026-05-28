'''
Ejercicio #12
Escribir un programa que pida al usuario un número entero positivo y muestre por pantalla la cuenta atrás desde ese número hasta cero separados por comas.
'''
class Ejercicio12:
    def __init__(self, numero=0):
        self.numero = numero
        
    def leer_datos(self):
        self.numero = int(input("Número entero positivo: "))
        
    def imprimir_cuenta_atras(self):
        cuenta_atras = [str(i) for i in range(self.numero, -1, -1)]
        print(", ".join(cuenta_atras))
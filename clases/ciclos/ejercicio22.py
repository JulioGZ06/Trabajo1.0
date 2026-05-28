'''
Ejercicio #22
Imagina que acabas de abrir una nueva cuenta de ahorros que te ofrece el 4% de interés al año. Estos ahorros debido a intereses, que no se cobran hasta finales de año, se te añaden al balance final de tu cuenta de ahorros. Escribir un programa que comience leyendo la cantidad de dinero depositada en la cuenta de ahorros, introducida por el usuario. Después el programa debe calcular y mostrar por pantalla la cantidad de ahorros tras el primer, segundo y tercer años. Redondear cada cantidad a dos decimales.
'''
class Ejercicio22:
    def __init__(self, deposito_inicial=0):
        self.deposito_inicial = deposito_inicial
        
    def leer_datos(self):
        self.deposito_inicial = float(input("Cantidad depositada en la cuenta de ahorros: "))
        
    def imprimir_ahorros(self):
        deposito = self.deposito_inicial
        for ano in range(1, 4):
            deposito += deposito * 0.04
            print(f"Año {ano}: Ahorros acumulados: {deposito:.2f}")
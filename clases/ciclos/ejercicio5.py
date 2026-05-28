'''
Ejercicio #5
Calcular el valor de la siguiente sumatoria:

∑i=1n1(2i+1)2−−−−−−−√ 

Caso de prueba
n = 5, serie = 0.8782106782
n = 8, serie = 1.080623951
'''
class Ejercicio5:
    def __init__(self, n=0):
        self.n = n
        
    def leer_datos(self):
        self.n = int(input("n = "))
        
    def calcular_serie(self):
        serie = 0
        for i in range(1, self.n + 1):
            serie += 1 / ((2 * i + 1) ** 0.5)
        return serie
    
    def imprimir_serie(self):
        print(f"serie = {self.calcular_serie()}")
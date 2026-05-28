'''
Ejercicio #6
Calcular el valor de la siguiente sumatoria:

13∑k=1n(1e)k 

Caso de prueba
n = 5, serie = 0.19268513
n = 12, serie = 0.19399104
'''
class Ejercicio6:
    def __init__(self, n=0):
        self.n = n
        
    def leer_datos(self):
        self.n = int(input("n = "))
        
    def calcular_serie(self):
        serie = 0
        for k in range(1, self.n + 1):
            serie += (1 / (2.71828 ** k))
        return serie
    
    def imprimir_serie(self):
        print(f"serie = {self.calcular_serie()}")
        
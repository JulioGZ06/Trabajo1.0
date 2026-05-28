'''
Ejercicio #3
Calcular el valor de fx utilizando la siguiente ecuación:

fx=12πσ−−−√e12(x−μσ)2 

Considera que los datos de entrada son:
x 
μ 
σ 

El valor a calcular es:
fx 

Caso de prueba
x=10 
μ=5 
σ=3 

fx=0.9237112200060934
'''
import math
class Ejercicio3:
    def __init__(self, x=0, mu=0, sigma=0):
        self.x = x
        self.mu = mu
        self.sigma = sigma
        
    def leer_datos(self):
        self.x = int(input("x = "))
        self.mu = int(input("μ = "))
        self.sigma = int(input("σ = "))
        
    def calcular_fx(self):
        return (1/(math.sqrt(2*math.pi)*self.sigma))*math.exp(-0.5*((self.x-self.mu)/self.sigma)**2)
    
    def imprimir_fx(self):
        print(f"fx = {self.calcular_fx()}")
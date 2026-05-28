'''
Ejercicio #4
Escriba un programa que pida el radio y las coordenadas del centro de una circunferencia y las coordenadas de un punto y que indique si el punto está sobre la circunferencia, dentro o fuera de ella.

Se recuerda que un punto está fuera, dentro o sobre la circuferencia según sea la relación entre el radio y la distancia entre el punto y el centro de la circunferencia.

Se recuerda que la distancia entre dos puntos A(x1, y1) y B(x2, y2) se calcula mediante la fórmula:

(x1−x2)2+(y1−y2)2−−−−−−−−−−−−−−−−−−√ 

Caso de prueba

x centro: 30
y centro: 40
radio: 50
x punto: 0
y punto: 0

Resultado: El punto está sobre la circunferencia

x centro: 10
y centro: 20
radio: 5.5
x punto: -14.5
y punto: 13

Resultado: El punto está fuera de la circunferencia

x centro: -10
y centro: 6.5
radio: 20
x punto: 5
y punto: 15

Resultado: El punto está dentro de la circunferencia
'''
from clases.basicos.ejercicio2 import Punto
class Ejercicio4:
    def __init__(self, x_centro=0, y_centro=0, radio=0, x_punto=0, y_punto=0):
        self.x_centro = x_centro
        self.y_centro = y_centro
        self.radio = radio
        self.x_punto = x_punto
        self.y_punto = y_punto
        
    def leer_datos(self):
        self.x_centro = int(input("x centro: "))
        self.y_centro = int(input("y centro: "))
        self.radio = int(input("radio: "))
        self.x_punto = int(input("x punto: "))
        self.y_punto = int(input("y punto: "))
        
    def calcular_posicion(self):
        punto1 = Punto(self.x_centro, self.y_centro, self.x_punto, self.y_punto)
        distancia = punto1.calcular_distancia()
        if distancia < self.radio:
            return "El punto está dentro de la circunferencia"
        elif distancia > self.radio:
            return "El punto está fuera de la circunferencia"
        else:
            return "El punto está sobre la circunferencia"
    
    def imprimir_posicion(self):
        print(self.calcular_posicion())
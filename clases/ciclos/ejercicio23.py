'''
Ejercicio #23
Una panadería vende barras de pan a 3.49€ cada una. El pan que no es el día tiene un descuento del 60%. Escribir un programa que comience leyendo el número de barras vendidas que no son del día. Después el programa debe mostrar el precio habitual de una barra de pan, el descuento que se le hace por no ser fresca y el coste final total.
'''
class Ejercicio23:
    def __init__(self, barras_vendidas=0):
        self.barras_vendidas = barras_vendidas
        
    def leer_datos(self):
        self.barras_vendidas = int(input("Número de barras vendidas que no son del día: "))
        
    def imprimir_coste_total(self):
        precio_habitual = 3.49
        descuento = precio_habitual * 0.60
        precio_final = precio_habitual - descuento
        coste_total = precio_final * self.barras_vendidas
        
        print(f"Precio habitual de una barra de pan: {precio_habitual:.2f}€")
        print(f"Descuento por no ser fresca: {descuento:.2f}€")
        print(f"Coste final total: {coste_total:.2f}€")
'''
Ejercicio #13
Escribir un programa que pregunte al usuario una cantidad a invertir, el interés anual y el número de años, y muestre por pantalla el capital obtenido en la inversión cada año que dura la inversión.
Investiga la fórmula para calcular el capital.
'''
class Ejercicio13:
    def __init__(self, capital_inicial=0, interes_anual=0, anos=0):
        self.capital_inicial = capital_inicial
        self.interes_anual = interes_anual
        self.anos = anos
        
    def leer_datos(self):
        self.capital_inicial = float(input("Cantidad a invertir: "))
        self.interes_anual = float(input("Interés anual (%): "))
        self.anos = int(input("Número de años: "))
        
    def calcular_capital(self):
        capital = self.capital_inicial
        for ano in range(1, self.anos + 1):
            capital += capital * (self.interes_anual / 100)
            print(f"Año {ano}: Capital acumulado: {capital:.2f}")
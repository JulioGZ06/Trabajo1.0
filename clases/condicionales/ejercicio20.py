'''
Ejercicio #20
Escribir un programa que pida al usuario su peso (en kg) y estatura (en metros), calcule el índice de masa corporal y lo almacene en una variable, y muestre por pantalla la frase Tu índice de masa corporal es donde es el índice de masa corporal calculado redondeado con dos decimales. Enseguida el programa deberá interpretar el valor del IMC obtenido, de acuerdo a la siguiente tabla:

'''
class Ejercicio20:
    def __init__(self, peso=0, estatura=0):
        self.peso = peso
        self.estatura = estatura
        
    def leer_datos(self):
        self.peso = float(input("Peso (kg): "))
        self.estatura = float(input("Estatura (m): "))
        
    def calcular_imc(self):
        imc = self.peso / (self.estatura ** 2)
        return round(imc, 2)
    
    def interpretar_imc(self):
        imc = self.calcular_imc()
        if imc < 18.5:
            return "Bajo peso"
        elif imc < 25:
            return "Peso normal"
        elif imc < 30:
            return "Sobrepeso"
        else:
            return "Obesidad"
        
    def imprimir_resultado(self):
        print(f"Tu índice de masa corporal es: {self.calcular_imc()}")
        print(f"Interpretación: {self.interpretar_imc()}")
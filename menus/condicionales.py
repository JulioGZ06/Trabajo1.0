from clases.condicionales.ejercicio14 import Ejercicio14
from clases.condicionales.ejercicio18 import Ejercicio18
from clases.condicionales.ejercicio20 import Ejercicio20
from clases.condicionales.ejercicio24 import Ejercicio24
from clases.condicionales.ejercicio4 import Ejercicio4
from clases.condicionales.ejercicio17 import Ejercicio17
class Condicionales(object):
    def __init__(self):
        self.opcion = 0
        
    def mostrar_menu_condicionales(self):
        print("----MENU CONDICIONALES----")
        print("1. Ejercicio 4")
        print("2. Ejercicio 14")
        print("3. Ejercicio 17")
        print("4. Ejercicio 18")
        print("5. Ejercicio 20")
        print("6. Ejercicio 24")
        print("7. Volver al menu principal")
        
    def leer_ejecutar_opcion(self):
        self.opcion = int(input("Seleccione una opcion: "))
        match self.opcion:
            case 1:
                ejercicio = Ejercicio4()
                ejercicio.leer_datos()
                ejercicio.calcular_posicion()
                ejercicio.imprimir_posicion()
            case 2:
                ejercicio = Ejercicio14()
                ejercicio.leer_datos()
                ejercicio.es_primo()
                ejercicio.imprimir_resultado()
            case 3:
                ejercicio = Ejercicio17()
                ejercicio.leer_datos()
                ejercicio.calcular_division()
                ejercicio.imprimir_division()
            case 4:
                ejercicio = Ejercicio18()
                ejercicio.leer_datos()  
                ejercicio.calcular_grupo()
                ejercicio.imprimir_grupo()
            case 5:
                ejercicio = Ejercicio20()
                ejercicio.leer_datos()  
                ejercicio.calcular_imc()
                ejercicio.interpretar_imc()
                ejercicio.imprimir_resultado()
            case 6:
                ejercicio = Ejercicio24()
                ejercicio.leer_datos()
                ejercicio.calcular_precio()
                ejercicio.imprimir_precio()

    def ejecutar(self):
        while self.opcion != 7:
            self.mostrar_menu_condicionales()
            self.leer_ejecutar_opcion()
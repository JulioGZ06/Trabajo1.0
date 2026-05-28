from clases.basicos.ejercicio1 import Recta
from clases.basicos.ejercicio2 import Punto
from clases.basicos.ejercicio3 import Ejercicio3
class Basicos(object):
    def __init__(self):
        self.opcion = 0
        
    def mostrar_menu_basicos(self):
        
        print("----MENU BASICOS----")
        print("1. Pendiente de una recta")
        print("2. Distacia entre dos puntos")
        print("3. Calcular funcion")
        print("4. Volver al menu principal")
        
    def leer_ejecutar_opcion(self):
        self.opcion = int(input("Seleecione una opcion: "))
        match self.opcion:
            case 1:
                figura = Recta(0, 0, 0, 0)
                figura.leer_datos()
                figura.calcular_pendiente()
                figura.imprimir_pendiente()
            case 2:
                figura = Punto(0, 0, 0, 0)
                figura.leer_datos()
                figura.calcular_distancia()
                figura.imprimir_distancia()
            case 3:
                figura = Ejercicio3(0, 0, 0)
                figura.leer_datos()
                figura.calcular_fx()
                figura.imprimir_fx()

    def ejecutar(self):
        while self.opcion != 4:
            self.mostrar_menu_basicos()
            self.leer_ejecutar_opcion()
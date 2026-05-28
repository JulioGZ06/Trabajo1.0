from menus.basicos import Basicos
from menus.ciclos import Ciclos
from menus.condicionales import Condicionales
class Principal(object):
    def __init__(self):
        self.opcion = 0
        
    def mostrar_menu_principal(self):
        print("----MENU PRINCIPAL----")
        print("1. basicos")
        print("2. condicionales")
        print("3. ciclos")
        print("4. salir")
        
    def leer_ejecutar_opcion(self):
        self.opcion = int(input("Seleccione una opcion: "))
        match self.opcion:
            case 1:
                basicos = Basicos()
                basicos.ejecutar()
            case 2:
                condicionales = Condicionales()
                condicionales.ejecutar()
            case 3:
                ciclos = Ciclos()
                ciclos.ejecutar()  

    def ejecutar(self):
        while self.opcion != 4:
            self.mostrar_menu_principal()
            self.leer_ejecutar_opcion()
                
        
    
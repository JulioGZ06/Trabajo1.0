from clases.ciclos.ejercicio11 import Ejercicio11
from clases.ciclos.ejercicio10 import Ejercicio10
from clases.ciclos.ejercicio12 import Ejercicio12
from clases.ciclos.ejercicio13 import Ejercicio13
from clases.ciclos.ejercicio15 import Ejercicio15
from clases.ciclos.ejercicio16 import Ejercicio16
from clases.ciclos.ejercicio19 import Ejercicio19
from clases.ciclos.ejercicio21 import Ejercicio21
from clases.ciclos.ejercicio22 import Ejercicio22
from clases.ciclos.ejercicio23 import Ejercicio23
from clases.ciclos.ejercicio25 import Ejercicio25
from clases.ciclos.ejercicio5 import Ejercicio5
from clases.ciclos.ejercicio6 import Ejercicio6
from clases.ciclos.ejercicio7 import Ejercicio7
from clases.ciclos.ejercicio8 import Ejercicio8
from clases.ciclos.ejercicio9 import Ejercicio9


class Ciclos(object):
    def __init__(self):
        self.opcion=0
        
    def mostrar_menu_ciclos(self):
        
        print("----MENU CICLOS----")
        print("1. Ejercicio 5")
        print("2. Ejercicio 6")
        print("3. Ejercicio 7")
        print("4. Ejercicio 8")
        print("5. Ejercicio 9")
        print("6. Ejercicio 10")
        print("7. Ejercicio 11")
        print("8. Ejercicio 12")
        print("9. Ejercicio 13")
        print("10. Ejercicio 15")
        print("11. Ejercicio 16")
        print("12. Ejercicio 19")
        print("13. Ejercicio 21")
        print("14. Ejercicio 22")
        print("15. Ejercicio 23")
        print("16. Ejercicio 25")
        print("17. Volver al menu principal")
        
    def leer_ejecutar_opcion(self):
        self.opcion = int(input("Seleccione una opcion: "))
        match self.opcion:
            case 1:
                ejercicio = Ejercicio5()
                ejercicio.leer_datos()
                ejercicio.calcular_serie()
                ejercicio.imprimir_serie()
            case 2:
                ejercicio = Ejercicio6()
                ejercicio.leer_datos()
                ejercicio.calcular_serie()
                ejercicio.imprimir_serie()
            case 3:
                ejercicio = Ejercicio7()
                ejercicio.leer_datos()  
                ejercicio.generar_tabla()
            case 4:
                ejercicio = Ejercicio8()
                ejercicio.generar_tablas()
            case 5:
                ejercicio = Ejercicio9()
                ejercicio.leer_datos()
                ejercicio.imprimir_palabra()
            case 6:
                ejercicio = Ejercicio10()
                ejercicio.leer_datos()  
                ejercicio.imprimir_edad()
            case 7:
                ejercicio = Ejercicio11()
                ejercicio.leer_datos()
                ejercicio.imprimir_impares()
            case 8:
                ejercicio = Ejercicio12()
                ejercicio.leer_datos()
                ejercicio.imprimir_cuenta_atras()
            case 9:
                ejercicio = Ejercicio13()
                ejercicio.leer_datos()
                ejercicio.calcular_capital()
            case 10:
                ejercicio = Ejercicio15()
                ejercicio.leer_datos()  
                ejercicio.imprimir_letras_invertidas()
            case 11:
                ejercicio = Ejercicio16()
                ejercicio.leer_datos()  
                ejercicio.contar_letra()
            case 12:
                ejercicio = Ejercicio19()
                ejercicio.leer_datos()  
                ejercicio.imprimir_saludo()
            case 13:
                ejercicio = Ejercicio21()
                ejercicio.leer_datos()  
                ejercicio.imprimir_cociente_resto()
            case 14:
                ejercicio = Ejercicio22()
                ejercicio.leer_datos()
                ejercicio.imprimir_ahorros()    
            case 15:
                ejercicio = Ejercicio23()
                ejercicio.leer_datos()
                ejercicio.imprimir_coste_total()
            case 16:
                ejercicio = Ejercicio25()
                ejercicio.leer_datos()
                ejercicio.imprimir_frase_invertida()
            
    def ejecutar(self):
        while self.opcion != 17:
            self.mostrar_menu_ciclos()
            self.leer_ejecutar_opcion()
                

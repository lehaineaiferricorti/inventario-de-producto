from crud import *
from sql import crear_bbdd
from colorama import Fore, init, Style
from utils import pausa
crear_bbdd()

def menu (): print (f'''
{Fore.CYAN}{Style.BRIGHT}
                ╔════════════════════════════════════════╗
                ║{Fore.WHITE}    SISTEMA DE GESTIÓN DE INVENTARIO{Fore.CYAN}    ║
                ╠════════════════════════════════════════╣
                ║{Fore.YELLOW} 1. Registrar producto{Fore.CYAN}                  ║
                ║{Fore.YELLOW} 2. Visualizar productos{Fore.CYAN}                ║
                ║{Fore.YELLOW} 3. Buscar producto{Fore.CYAN}                     ║
                ║{Fore.YELLOW} 4. Actualizar producto{Fore.CYAN}                 ║
                ║{Fore.YELLOW} 5. Eliminar producto{Fore.CYAN}                   ║
                ║{Fore.YELLOW} 6. Reporte de stock bajo{Fore.CYAN}               ║                                   
                ╠════════════════════════════════════════╣
                ║{Fore.RED} 0. Salir{Fore.CYAN}                               ║
                ╚════════════════════════════════════════╝
                {Style.RESET_ALL}
                
                '''
)
while True:
    menu()
    opcion = input(f"ingreses opcion:\n{Fore.CYAN}>")
    if opcion == "1":
        registrar_producto()
        pausa()
    elif opcion == "2":
        visualizar_bbdd()
        pausa()
    elif opcion == "3":
        producto= buscar_id()
        if producto:
            encabezado()
            mostrar_producto(producto)
            pie()
        pausa()
    elif opcion == "4":
        actualizar()
        pausa()
    elif opcion == "5":
        eliminar()
        pausa()
    elif opcion == "6":
        reporte_stock()
        pausa()
    elif opcion == "0":
        print (Fore.RED +
    "Sayonara 👋" +
    Style.RESET_ALL)
        break
    else: 
        print ("Opcion invalida")
    
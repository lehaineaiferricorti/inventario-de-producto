from colorama import Fore, init, Style

def validacion (dato, obligatorio = True): #validacion texto (Nombre, categoria, descripcion)
    while True:
        texto = input (f"{Fore.YELLOW}Ingresar {dato} : {Style.RESET_ALL}").strip()
        if texto != "" :
            return(texto)
        
        if texto == "" and not obligatorio:
            return (None)
        print (f"{Fore.RED}Este campo no puede estar vacio")

def validacion_n (dato): #Validacion de numeros (cantidad)
    while True:
        dato_n = input (f"{Fore.YELLOW}Ingresar {dato}: {Style.RESET_ALL}").strip()
        if dato_n != "" and dato_n.isdigit():
            return int(dato_n)

        print (f"{Fore.RED}Este campo no puede estar vacio ni contener letras{Style.RESET_ALL}")

def validacion_real(dato):#Validacion de numeros reales (Precio)
    while True:
        real = input (f"{Fore.YELLOW}Ingresar {dato}: {Style.RESET_ALL}").strip()
        real_valid = real.replace (",",".")
        if real_valid != "" and real_valid.count(".") <=1:
            real_valid = real_valid.replace(".","")
            if real_valid.isdigit():
                return(float(real.replace(",",".")))
            
        print (f"{Fore.RED}Este campo solo admite numeros reales")

def confirmar(modificacion):#Confirmacion reutilizable (Modificar, Eliminar)
    while True:
        modificar = input (f"{Fore.YELLOW}{modificacion} [S/N]? {Style.RESET_ALL}").upper()
        if modificar == "S":
            return(True)
            
        elif modificar =="N":
            return (False)
        else:
            print (f"{Fore.RED}Debe introducir [S/N]{Style.RESET_ALL}")
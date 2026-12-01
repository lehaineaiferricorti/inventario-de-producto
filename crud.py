from sql import conectar_bbdd
from validaciones import *
from colorama import init, Fore, Style
from datetime import datetime
from utils import registrar_log

def encabezado():#Imprime encabezado
    print(
        f"{Fore.CYAN}"
        f"╔═════╦══════════════════════╦══════════════════╦════════╦════════════════╦══════════════════╗"
        f"\n║{Style.RESET_ALL}{'ID':<5}{Fore.CYAN}║{Style.RESET_ALL}{'NOMBRE':<22}{Fore.CYAN}║{Style.RESET_ALL}{'DESCRIPCIÓN':<18}{Fore.CYAN}║{Style.RESET_ALL}{'CANT':<8}{Fore.CYAN}║{Style.RESET_ALL}{'PRECIO':<16}{Fore.CYAN}║{Style.RESET_ALL}{'CATEGORIA':<18}{Fore.CYAN}║"
        f"\n╠═════╬══════════════════════╬══════════════════╬════════╬════════════════╬══════════════════╣"
        f"{Style.RESET_ALL}"
    )

def pie():
    print(
        f"{Fore.CYAN}"
        f"╚═════╩══════════════════════╩══════════════════╩════════╩════════════════╩══════════════════╝"
        f"{Style.RESET_ALL}"
    )

def mostrar_producto(producto): #Desempaqueta la tupla y la muestra formateada
    id, nombre, descripcion, cantidad, precio, categoria = producto
    if descripcion is None:
        descripcion =   ""
    if categoria is None:
        categoria = ""
    print(
        f"{Fore.CYAN}"
        f"{Fore.CYAN}║{Style.RESET_ALL}{id:<5}"
        f"{Fore.CYAN}║{Style.RESET_ALL}{nombre[:22]:<22}"
        f"{Fore.CYAN}║{Style.RESET_ALL}{descripcion[:18]:<18}"
        f"{Fore.CYAN}║{Style.RESET_ALL}{cantidad:<8}"
        f"{Fore.CYAN}║{Style.RESET_ALL}{Fore.GREEN}${Style.RESET_ALL}{precio:<15.2f}"
        f"{Fore.CYAN}║{Style.RESET_ALL}{categoria[:18]:<18}{Fore.CYAN}║"
        f"{Style.RESET_ALL}"
    )

#CRUD (CREATE)
def registrar_producto():#Registro de productos
    nombre = validacion("Nombre").title()
    descripcion = validacion("Descripcion",obligatorio=False)
    cantidad = validacion_n("Cantidad")
    precio = validacion_real("Precio")
    categoria = validacion ("Categoria", obligatorio=False)
    
    conexion, cursor = conectar_bbdd()
    cursor.execute(
        '''
        INSERT INTO inventario
        (nombre, descripcion, cantidad, precio, categoria)
        VALUES (?,?,?,?,?)
        ''',
        (nombre, descripcion, cantidad, precio, categoria)
        )
    conexion.commit()
    conexion.close()
    # registrar_log("Ingresado",producto)
    print(f"{Fore.GREEN}Producto agregado exitosamente{Style.RESET_ALL}")

def buscar_id (): #Reutlizable de buscar por id
    conexion, cursor = conectar_bbdd()
    busqueda_id = validacion_n ("ID")
    cursor.execute("SELECT *  FROM inventario WHERE ID = ?", 
    (busqueda_id,))
    producto = cursor.fetchone()
    conexion.close()
    if producto is None:
        print (f"{Fore.RED}No existe producto{Style.RESET_ALL}")
    else:
        return (producto)
    
#CRUD (READ)
def visualizar_bbdd():
    conexion, cursor = conectar_bbdd()
    cursor.execute('SELECT * FROM inventario')
    productos = cursor.fetchall()
    conexion.close()
    encabezado()
    for producto in productos:
        mostrar_producto(producto)
    pie()
        
#CRUD (UPDATE)
def actualizar():
    producto = buscar_id()
    
    if producto is not None:
        id, nombre, descripcion, cantidad, precio, categoria = producto

        print (f"{Fore.CYAN}Nombre actual ={nombre}")
        modificar_nombre = confirmar(f"{Fore.YELLOW}Modificar nombre{Style.RESET_ALL}")
        if modificar_nombre:
            nombre = validacion("Nombre").title()
            
        print (f"{Fore.CYAN}Descripcion actual ={descripcion}")
        modificar_descripcion = confirmar(f"{Fore.YELLOW}Modificar descripcion{Style.RESET_ALL}")
        if modificar_descripcion:
            descripcion = validacion("Descripcion",obligatorio=False)
        
        print (f"{Fore.CYAN}Cantidad actual ={cantidad}")
        modificar_cantidad = confirmar(f"{Fore.YELLOW}Modificar cantidad{Style.RESET_ALL}")
        if modificar_cantidad:
            cantidad = validacion_n("Cantidad")
        
        print (f"{Fore.CYAN}Precio actual ={precio}")
        modificar_precio = confirmar(f"{Fore.YELLOW}Modificar precio{Style.RESET_ALL}")
        if modificar_precio:
            precio = validacion_real("Precio")
        
        print (f"{Fore.CYAN}Categoria actual ={categoria}")
        modificar_categoria = confirmar(f"{Fore.YELLOW}Modificar categoria{Style.RESET_ALL}")
        if modificar_categoria:
            categoria = validacion ("Categoria", obligatorio=False)
            
        conexion, cursor = conectar_bbdd()
        cursor.execute(
            ''' 
            UPDATE inventario 
            SET
                nombre = ?,
                descripcion = ?,
                cantidad = ?,
                precio = ?,
                categoria = ?
            WHERE ID = ?
            ''',
            (nombre, descripcion, cantidad, precio, categoria,id)
            )
        conexion.commit()
        conexion.close()
        registrar_log("Actualizado",producto)
        print (f"{Fore.GREEN}Producto actualizado correctamente{Style.RESET_ALL}")
    else:
        print (f"{Fore.RED }Producto no existe{Style.RESET_ALL}")
    

#CRUD (DELETE)
def eliminar ():
    producto = buscar_id()
    if producto is not None:
        encabezado()
        id, nombre, descripcion, cantidad, precio, categoria = producto
        mostrar_producto(producto)
        pie()
        eliminar_producto = confirmar(f"{Fore.YELLOW}Eliminar producto y todos sus datos{Style.RESET_ALL}")
        if eliminar_producto:
            conexion, cursor = conectar_bbdd()
            cursor.execute(
                '''DELETE FROM inventario WHERE ID = ?''',
                (id,)
            
            )
            conexion.commit()
            conexion.close()
            registrar_log("Eliminado", producto)

            print (f"{Fore.YELLOW}Producto eliminado{Style.RESET_ALL}")
        else:
            print (f"{Fore.YELLOW}Eliminacion cancelada{Style.RESET_ALL}")
    

def reporte_stock():
    conexion, cursor = conectar_bbdd()
    limite = validacion_n(f"{Fore.YELLOW}stock que desea reportar{Style.RESET_ALL}")
    cursor.execute('''SELECT * FROM inventario WHERE cantidad <= ?''',
    (limite,)              
    )
    productos = cursor.fetchall()
    conexion.close()
    if productos:
        encabezado()
        for producto in productos:
            mostrar_producto(producto)
        pie()
    else:
        print(f"{Fore.RED}No hay productos con stock reportado{Style.RESET_ALL}")
    return(productos)
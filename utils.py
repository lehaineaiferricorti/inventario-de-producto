from datetime import datetime

archivo_log = open ("logs.txt", "a")
archivo_log.close()

def registrar_log(mensaje, producto):
    id, nombre, descripcion, cantidad, precio, categoria = producto
    if descripcion is None:
        descripcion = ""
    if categoria is None:
        categoria = ""
    with open ("logs.txt","a", encoding="utf-8") as archivo:
        archivo.write (f"""
=============================================================
Fecha y hora : {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}
Articulo {mensaje} por el usuario 
ID: {id} 
Nombre: {nombre}
Descripcion: {descripcion} 
Cantidad: {cantidad} 
Precio: {precio} 
Categoria: {categoria}
=======================================================FIN
"""
)

def pausa():
    input("Presiona enter para continuar")

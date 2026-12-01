import sqlite3
DB= "inventario.db"
def crear_bbdd():#Crea base de datos
    conexion = sqlite3.connect (DB)
    cursor = conexion.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS inventario (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        descripcion TEXT,
        cantidad INTEGER NOT NULL,
        precio REAL NOT NULL,
        categoria TEXT
        )
        ''')
    conexion.commit()
    conexion.close()

def conectar_bbdd(): #Conexion a la base de datos
    conexion = sqlite3.connect (DB)
    cursor = conexion.cursor()
    return(conexion,cursor)
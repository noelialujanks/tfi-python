import sqlite3
from colorama import Fore, init

# Inicializar colorama.
init(autoreset = True)

def conectar():
    """
    Conecta con la base de datos sqlite3 'inventario.db'
    Maneja excepciones en caso de que falle la conexión
    """
    try:
        conexion = sqlite3.connect("inventario.db")
        return conexion
    
    except sqlite3.Error as e:
        print(Fore. RED + f"Error al conectar con la base de datos: {e}")
        return None
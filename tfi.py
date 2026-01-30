import sqlite3
from colorama import Fore, init
from conexion_tfi import conectar
from operaciones_tfi import agregar_producto, mostrar_lista_productos, buscar_producto, mostrar_producto, actualizar_producto, eliminar_producto
from validaciones_tfi import leer_opcion

# Inicializa colorama 
init(autoreset=True)

def crear_tabla():
    """
    Inicializa la base de datos creando la tabla 'productos' si no existe.
    Define las columnas principales, campos obligatorios y la clave primaria.
    """
    conexion = conectar()
    if conexion is None:
        print(Fore.RED + "Operación cancelada debido a fallo en la conexión a la DB.")
        return
    
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT NOT NULL UNIQUE,
            nombre TEXT NOT NULL, 
            precio REAL NOT NULL,
            stock INTEGER NOT NULL,
            categoria TEXT NOT NULL
        )
    """)

    # Guardar y cerrar base de datos
    conexion.commit()
    conexion.close()

# -------------------------------Menú Principal -----------------------------------

def mostrar_menu():
    """
    Muestra en consola el menú principal de opciones para el usuario.
    """
    print(Fore.CYAN + "\n=== Menú de Opciones ===\n")
    print(Fore.CYAN + "1- Agregar Producto")
    print(Fore.CYAN + "2- Mostrar Lista de Productos")
    print(Fore.CYAN + "3- Buscar Producto")
    print(Fore.CYAN + "4- Actualizar Producto")
    print(Fore.CYAN + "5- Eliminar Producto")
    print(Fore.CYAN + "6- Salir")

#----------------------------------Ejecución Menú Principal--------------------------

def ejecutar_programa():
    """
    Función principal que inicia la aplicación, crea la tabla si es necesario, 
    y maneja el bucle principal del menú.
    """
    crear_tabla()

    opcion = None

    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion(6)

        if opcion is None:
            continue
        
        # match/case para ejecutar la función asociada a la opción elegida
        match opcion:
            case 1:
                agregar_producto()
            case 2:
                mostrar_lista_productos()
            case 3:
                # Se asume que buscar_producto devuelve un objeto/tupla que mostrar_producto puede leer
                codigo_buscado = buscar_producto("Ingrese el código del producto a mostrar: ")
                mostrar_producto(codigo_buscado)
            case 4:
                actualizar_producto()
            case 5:
                eliminar_producto()
            case 6:
                print(Fore.CYAN + "Cerrando programa.")
            case _:
                print("Opción de menú NO válida.")

# Punto de entrada estándar de Python
if __name__ == "__main__":
    ejecutar_programa()


    





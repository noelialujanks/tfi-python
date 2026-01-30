import sqlite3
from colorama import Fore, init
from conexion_tfi import conectar

# Inicializar colorama 
init(autoreset = True)


#----------------------------------------------------------------------------------------------


def leer_opcion(rango):
   """ Pide al usuario una opción de menú. Valida que sea un entero
    y que esté dentro del rango válido. 
   """
   
   opcion = input(f"Seleccioná una opción (1-{rango}): ").strip()

   if not opcion.isdigit() or not ( 1 <= int(opcion) <= rango):
      print(f"\nDebes elegir una opción entre el 1 y el {rango}.")
      return None

   return int(opcion)

#-------------------------------------------------------------------------------------------------

def existe_codigo_db(codigo):
    """
    Verifica si un código de producto ya existe en la base de datos.
    Tiene como argumento el código a verificar. 
    """
    conexion = conectar()
    if conexion is None:
        print(Fore.RED + "Operación cancelada debido a fallo en la conexión a la DB.")
        return
    cursor = conexion.cursor()

    #consulta parametrizada
    cursor.execute("SELECT 1 FROM productos WHERE codigo = ?", (codigo,))
    existe = cursor.fetchone() is not None

    conexion.close()

    return existe

# --------------------------------  Validaciones ------------------------------------------------

def pedir_codigo_unico():
    """ Pide un código, verifica que no esté vacío y que no exista
    en la base de datos. 
    """
    while True:
        codigo = input("Ingresá un código único: ").strip()
        if codigo == "":
            print(Fore.RED + "El código no puede estar vacío.")
            continue

        # Llama a la funcipon para verificar unicidad
        if existe_codigo_db(codigo):
            print(Fore.RED + "Ya existe un producto con ese código.")
            continue

        return codigo


#-------------------------------------------------------------------------------------------------

def pedir_nombre():
    """ Pide un nombre y verifica que no esté vacío """
    while True:
        nombre = input("Ingresá el Nombre del Producto: ").strip().capitalize()
        if nombre == "":
            print(Fore.RED + "El nombre no puede estar vacío.")
            continue
        return nombre


#------------------------------------------------------------------------------------------------

def pedir_precio():
    """ Pide un precio, verifica que no esté vacío y valida que sea
    un número positivo.
    """
    while True:
        precio = input("Ingresá el precio del producto: $ ").strip()
        es_positivo = True
        if precio == "":
            print(Fore.RED + "Debes ingresar un precio.")
            continue

        try:
            precio_float = float(precio)
        except ValueError:
            print(Fore.RED + "EL precio debe ser un número (entero o decimal).")
            es_positivo = False
            continue

        if precio_float < 0:
            print(Fore.RED + "EL precio debe ser mayor a $0.")
            es_positivo = False
            continue

        precio = precio_float
        return precio

#-----------------------------------------------------------------------------------------------------

def pedir_stock():
    """ Pide la cantidad de stock, verifica que no esté vacío y valida que sea
    un número positivo.
    """
    while True:
        stock = input("Ingresá cantidad de Stock: ").strip()
        es_positivo = True
        if stock == "":
            print(Fore.RED + "El Stock no puede estar vacío.")
            continue

        elif not stock.isdigit():
            print(Fore.RED + "El stock debe ser un número entero.")
            es_positivo = False
            continue

        elif int(stock) < 0:
            print(Fore.RED + "El Stock no puede ser un número negativo.")
            es_positivo = False
            continue
        stock = int(stock)
        return stock

#--------------------------------------------------------------------------------------------------------

def pedir_categoria():
    """ Pide una categoria y verifica que no esté vacía """
    while True:
        categoria = input("Ingresá la Categoría del Producto: ").strip().capitalize()
        if categoria == "":
            print(Fore.RED + "La categoría no puede estar vacía.")
            continue

        return categoria

import sqlite3
from colorama import Fore, init
from conexion_tfi import conectar
from validaciones_tfi import pedir_categoria, pedir_codigo_unico, pedir_nombre, pedir_precio, pedir_stock, leer_opcion, existe_codigo_db
# Inicializar colorama.
init(autoreset = True)


#----------------------------------------------------------------------------------------------------------------------------------------------------


def agregar_producto():
   """
   Solicita los datos del nuevo producto al usuario, valida que el código sea único
   y lo inserta en la tabla 'productos'.
   """
   print(Fore. CYAN + "\n=== Agregar Producto ===\n")
   # Cada campo pide y valida datos con fuciones de validaciones_tfi.
   codigo = pedir_codigo_unico()
   nombre = pedir_nombre()
   precio = pedir_precio()
   stock = pedir_stock()
   categoria = pedir_categoria()

   conexion = conectar()
   if conexion is None:
        print(Fore.RED + "Operación cancelada debido a fallo en la conexión a la DB.")
        return
   cursor =  conexion.cursor()
   # Inserta datos de forma segura.
   cursor.execute("INSERT INTO productos (codigo, nombre, precio, stock, categoria) VALUES ( ?,?,?,?,?)", (codigo, nombre, precio, stock, categoria))
   
   conexion.commit() #confirma la inserción en la base de datos.
   conexion.close()

   print(Fore.GREEN + "Producto agregado correctamente.")


#----------------------------------------------------------------------------------------------------------------------------------------------------


def mostrar_lista_productos():
   """
   Recupera todos los productos de la base de datos, ordenados por categoría,
   y los imprime en consola.
   """
   print(Fore.CYAN +"\n=== Lista de Productos ===\n")
   conexion = conectar()
   if conexion is None:
        print(Fore.RED + "Operación cancelada debido a fallo en la conexión a la DB.")
        return
   cursor = conexion.cursor()
   # Selecciona todos los campos, ordenando por categoría.
   cursor.execute("SELECT codigo, nombre, precio, stock, categoria FROM productos ORDER BY categoria")
   filas = cursor.fetchall()
   conexion.close()

   if len(filas) == 0:
      print(Fore.RED + "La lista está vacía.")
      return
   # Llama a la función de formato para imprimir la lista.
   mostrar_producto(filas)


#----------------------------------------------------------------------------------------------------------------------------------------------------


def mostrar_producto(producto):
   """
     Imprime un productos (tuplas) con formato de tabla.
   """
   # Imprime los encabezados de la tabla con formato de alineación.
   print(f"{'Código':<8} {'Nombre':<25} {'Precio':<8} {'Stock':<8} {'categoria':<25}")
   print("-" *50)
   
   # Itera sobre cada producto (tupla) de la lista.
   for codigo, nombre, precio, stock, categoria in producto:
      print(f"{codigo:<8} {nombre:<25} $ {precio:<8.2f} {stock:<8}{categoria:<25}")


#-----------------------------------------------------------------------------------------------------------------------------------------------------


def buscar_por_codigo(codigo):
   """
   Busca un producto en la base de datos por su código.
   devuelve una lista de tuplas con los datos del producto.
   """
   conexion = conectar()
   if conexion is None:
        print(Fore.RED + "Operación cancelada debido a fallo en la conexión a la DB.")
        return
   cursor = conexion.cursor()
   # Consulta parametrizada para buscar código.
   cursor.execute("SELECT codigo, nombre, precio, stock, categoria FROM productos WHERE codigo = ?", (codigo,))
   fila = cursor.fetchall()
   conexion.close()
   return fila  


#--------------------------------------------------------------------------------------------------------------------------------------------------------


def buscar_producto(mensaje):
   """
   Pide al usuario un código de producto y valida la existencia en la DB.
   Argumento, mensaje a mostrar al solicitar el código.
   Devuelve el producto encontrado.
   """

   print(Fore.CYAN + "=== Buscar Producto ===\n")
   codigo = ""
   while True:
      codigo = input(mensaje).strip()
      if codigo == "":
         print(Fore.RED + "El código no puede estar vacío.")
         continue
      # Verifica que el código exista en la base de datos.
      if not existe_codigo_db(codigo):
         print(Fore.RED + "No existe el código ingresado.")
         continue
      break

   #Llama a la función para obtener producto buscado.
   producto = buscar_por_codigo(codigo)
   return producto 


#---------------------------------------------------------------------------------------------------------------------------------------------------------


def actualizar_valor_columna(columna, codigo, nuevo_valor):
   """
   Ejecuta el UPDATE de un solo campo (columna) para un producto buscado.
   Argumentos, columna a modificar, codigo de porducto a modificar y nuevo valor a asignar a la columna.
   """
   conexion = conectar()
   if conexion is None:
        print(Fore.RED + "Operación cancelada debido a fallo en la conexión a la DB.")
        return
   cursor = conexion.cursor()
   # Consulta parametrizada para valor y código.
   cursor.execute("UPDATE productos SET "+columna+" = ? WHERE codigo = ?", (nuevo_valor, codigo))
   if cursor.rowcount > 0:
      conexion.commit() # Confirma el cambio.
      print(Fore.GREEN +"Se actualizó correctamnte " +columna)
   else:
      print(Fore.RED + "No se encontró ningún producto con ese código.")

   conexion.close()


#---------------------------------------------------------------------------------------------------------------------------------------------------------


def actualizar_producto():
   """
   Muestra al usuario las opciones de actualización de un producto.
   Solicita la elección del campo a modificar.
   """

   # Pide y busca el producto a actualizar.
   producto = buscar_producto("Ingrese el código del producto a actualizar: ")
   print("Producto a actualizar")
   mostrar_producto(producto)
   codigo = producto[0][0]

   # Imprime en consola las opciones para actualizar
   print(Fore.CYAN + "\n---Opciones de actualización:---\n")
   print("1- Nombre")
   print("2- Precio")
   print("3- Stock")
   print("4- Categoria")
   print("5- Volver al menú")
   opcion_actualizacion = leer_opcion(5)

   # match/case para ejecutar la función asociada a la opción elegida
   match opcion_actualizacion:
      case 1:
         print("Ingresá un nuevo nombre")
         nuevo_nombre = pedir_nombre()
         actualizar_valor_columna("nombre", codigo, nuevo_nombre) 
      case 2:
         print("Ingresá un nuevo precio")
         nuevo_precio = pedir_precio()
         actualizar_valor_columna("precio", codigo, nuevo_precio)
      case 3:
         print("Ingresá un nuevo stock")
         nuevo_stock = pedir_stock()
         actualizar_valor_columna("stock", codigo, nuevo_stock)
      case 4:
         print("Ingresá un nueva categoria")
         nuevo_categoria = pedir_categoria()
         actualizar_valor_columna("categoria", codigo, nuevo_categoria)
      case 5:
         print("Volviendo al Menú.")
         return
      case _:
         print("Opción de menú NO válida.")
         return


#-----------------------------------------------------------------------------------------------------------------------------------------------------------


def eliminar_producto():
   """
   Permite al usuario eliminar un producto por su código. 
   Verifica de existencia y arroja confirmación de seguridad.
   """
   print(Fore.CYAN + "\n=== Eliminar Producto ===\n")

   conexion = conectar()
   if conexion is None:
        print(Fore.RED + "Operación cancelada debido a fallo en la conexión a la DB.")
        return
   cursor = conexion.cursor()
   # Verifica que haya productos para eliminar.
   cursor.execute("SELECT COUNT(*) FROM productos")
   total = cursor.fetchall()[0][0]
   conexion.close()

   if total == 0:
      print(Fore.RED + "No hay productos para eliminar.")
      return

   codigo_a_eliminar = input("Código a Eliminar: ").strip()
   fila = buscar_por_codigo(codigo_a_eliminar)

   if not fila:
      print(Fore.RED + "No existe producto con ese código.")
      return
   
   codigo, nombre, precio, stock, categoria = fila[0]
   print(f"Vas a Eliminar Producto: {nombre} (codigo: {codigo})")
   confirmar = input("Confirmar Eliminar S/N: ").strip().upper()
   if confirmar == "S":
      conexion = conectar()
      if conexion is None:
        print(Fore.RED + "Operación cancelada debido a fallo en la conexión a la DB.")
        return
      cursor =  conexion.cursor()
      # Ejecución DELETE parametrizada, forma segura.
      cursor.execute("DELETE FROM productos WHERE codigo = ?", (codigo_a_eliminar,))
      conexion.commit()
      conexion.close()
      print(Fore.GREEN + "Producto eliminado.")
       
   else:
      print(Fore.RED + "Operación cancelada.")
        
      
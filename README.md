 # Gestor de inventario (TFI Python)

Trabajo final integrador del curso de Python de la Agencia de Habilidades para el Futuro (GCBA).

Aplicación de consola para gestionar el inventario de productos, con una base de datos SQLite (`inventario.db`).

## Funcionalidades

- Registrar nuevos productos
- Ver los productos registrados
- Actualizar un producto por su ID
- Eliminar un producto por su ID
- Buscar un producto por su ID, nombre, categoría
- Reporte de productos con stock igual o inferior a un límite indicado por el usuario

## Base de datos

La tabla `productos` tiene los campos: `id` (clave primaria autoincremental), `nombre`, `descripcion`, `cantidad`, `precio` y `categoria`.

## Tecnologías

Python · SQLite - Colorama

## Cómo ejecutarlo

1. Clonar el repositorio.
2. `pip install colorama`
3. Ejecutar `python [nombre_del_archivo].py` y usar el menú principal.

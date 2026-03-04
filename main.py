import os
from dotenv import load_dotenv
from db_utils import conectar, consulta_SELECT, consulta_INSERT, consulta_DELETE, pintar_tabla, dato_vacio, telefono_valido

# ── Cargar variables del archivo .env ──────────────────────────────────────────
load_dotenv()

HOST     = os.getenv("DB_HOST")
USUARIO  = os.getenv("DB_USER")
CLAVE    = os.getenv("DB_PASSWORD")
BASE     = os.getenv("DB_NAME")


# ── Funciones CRUD ─────────────────────────────────────────────────────────────

def listar_productos(conexion):
    print("\n-- LISTADO DE PRODUCTOS --")
    sql = "SELECT id, nombre, precio, stock, telefono FROM productos"
    resultados = consulta_SELECT(conexion, sql)
    pintar_tabla(resultados)


def buscar_producto(conexion):
    print("\n-- BUSCAR PRODUCTO --")
    id_str = input("Introduce el ID del producto: ").strip()

    if not id_str.isdigit():
        print("El ID debe ser un número.")
        return

    sql = "SELECT id, nombre, precio, stock, telefono FROM productos WHERE id = %s"
    resultados = consulta_SELECT(conexion, sql, (int(id_str),))
    pintar_tabla(resultados)


def añadir_producto(conexion):
    print("\n-- AÑADIR PRODUCTO --")

    nombre = input("Nombre del producto: ").strip()
    if dato_vacio(nombre):
        return

    precio_str = input("Precio (ej: 9.99): ").strip()
    try:
        precio = float(precio_str)
    except ValueError:
        print("Precio no válido.")
        return

    stock_str = input("Stock: ").strip()
    if not stock_str.isdigit():
        print("El stock debe ser un número entero.")
        return
    stock = int(stock_str)

    telefono = input("Teléfono de contacto (opcional, 9 dígitos): ").strip()
    if not telefono_valido(telefono):
        return
    telefono = telefono if telefono else None

    sql = "INSERT INTO productos (nombre, precio, stock, telefono) VALUES (%s, %s, %s, %s)"
    resultado = consulta_INSERT(conexion, sql, (nombre, precio, stock, telefono))

    if resultado:
        print(f"Producto '{nombre}' añadido correctamente.")
    else:
        print("No se pudo añadir el producto.")


def modificar_producto(conexion):
    print("\n-- MODIFICAR PRODUCTO --")

    id_str = input("Introduce el ID del producto a modificar: ").strip()
    if not id_str.isdigit():
        print("El ID debe ser un número.")
        return

    id_producto = int(id_str)

    # Comprobar que existe
    sql_check = "SELECT * FROM productos WHERE id = %s"
    existe = consulta_SELECT(conexion, sql_check, (id_producto,))
    if not existe:
        print(f"No existe ningún producto con ID {id_producto}.")
        return

    print("Producto actual:")
    pintar_tabla(existe)
    print("(Pulsa Enter en un campo para no modificarlo)\n")

    nombre    = input("Nuevo nombre: ").strip()
    precio_str = input("Nuevo precio: ").strip()
    stock_str  = input("Nuevo stock: ").strip()
    telefono   = input("Nuevo teléfono (9 dígitos, opcional): ").strip()

    # Validaciones solo si el usuario escribió algo
    if precio_str:
        try:
            precio = float(precio_str)
        except ValueError:
            print("Precio no válido.")
            return
    else:
        precio = None

    if stock_str:
        if not stock_str.isdigit():
            print("El stock debe ser un número entero.")
            return
        stock = int(stock_str)
    else:
        stock = None

    if telefono and not telefono_valido(telefono):
        return

    # Construir la consulta solo con los campos que el usuario rellenó
    campos = []
    valores = []

    if nombre:
        campos.append("nombre = %s")
        valores.append(nombre)
    if precio is not None:
        campos.append("precio = %s")
        valores.append(precio)
    if stock is not None:
        campos.append("stock = %s")
        valores.append(stock)
    if telefono:
        campos.append("telefono = %s")
        valores.append(telefono)

    if not campos:
        print("No has modificado ningún campo.")
        return

    valores.append(id_producto)
    sql = f"UPDATE productos SET {', '.join(campos)} WHERE id = %s"
    resultado = consulta_INSERT(conexion, sql, tuple(valores))

    if resultado:
        print(f"Producto con ID {id_producto} actualizado correctamente.")
    else:
        print("No se pudo actualizar el producto.")


def eliminar_producto(conexion):
    print("\n-- ELIMINAR PRODUCTO --")

    id_str = input("Introduce el ID del producto a eliminar: ").strip()
    if not id_str.isdigit():
        print("El ID debe ser un número.")
        return

    id_producto = int(id_str)

    sql_check = "SELECT id, nombre FROM productos WHERE id = %s"
    existe = consulta_SELECT(conexion, sql_check, (id_producto,))
    if not existe:
        print(f"No existe ningún producto con ID {id_producto}.")
        return

    nombre_producto = existe[0]["nombre"]
    confirmar = input(f"¿Seguro que quieres eliminar '{nombre_producto}'? (s/n): ").strip().lower()
    if confirmar != "s":
        print("Operación cancelada.")
        return

    sql = "DELETE FROM productos WHERE id = %s"
    resultado = consulta_DELETE(conexion, sql, (id_producto,))

    if resultado:
        print(f"Producto '{nombre_producto}' eliminado correctamente.")
    else:
        print("No se pudo eliminar el producto.")


# ── Menú principal ─────────────────────────────────────────────────────────────

def mostrar_menu():
    print("\n==============================")
    print("      GESTIÓN DE TIENDA")
    print("==============================")
    print(" 1. Listar productos")
    print(" 2. Buscar producto por ID")
    print(" 3. Añadir producto")
    print(" 4. Modificar producto")
    print(" 5. Eliminar producto")
    print("------------------------------")
    print(" 0. Salir")
    print("==============================")


def main():
    conexion = conectar(HOST, USUARIO, CLAVE, BASE)

    if conexion is None:
        print("No se pudo conectar. Revisa el archivo .env.")
        return

    print("Conexión establecida correctamente.")

    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            listar_productos(conexion)
        elif opcion == "2":
            buscar_producto(conexion)
        elif opcion == "3":
            añadir_producto(conexion)
        elif opcion == "4":
            modificar_producto(conexion)
        elif opcion == "5":
            eliminar_producto(conexion)
        elif opcion == "0":
            print("¡Hasta luego!")
            conexion.close()
            break
        else:
            print("Opción no válida. Introduce un número del 0 al 5.")


if __name__ == "__main__":
    main()

import mysql.connector
from mysql.connector.connection import MySQLConnection
from mysql.connector import IntegrityError, InterfaceError, DatabaseError, OperationalError, ProgrammingError

from typing import Dict, List, Optional, Tuple, Any  # usaremos type hints para que VSC no tenga dudas con el tipado


def conectar(servidor: str, usuario: str, clave: str, basededatos: str):
    try:
        conexion = mysql.connector.connect(
            host=servidor,
            user=usuario,
            password=clave,
            database=basededatos
        )
        return conexion
    except InterfaceError:
        print("No se pudo conectar al servidor MySQL.")
        return None
    except DatabaseError:
        print("Error con la base de datos.")
        return None


def consulta_SELECT(conexion: MySQLConnection, consulta: str, datos: Optional[Tuple[Any, ...]] = None):
    try:
        cursor = conexion.cursor(dictionary=True)
        if datos is None:
            cursor.execute(consulta)
        else:
            cursor.execute(consulta, datos)
        resultados = cursor.fetchall()
        cursor.close()
        return resultados
    except ProgrammingError:
        print("Error en la consulta SQL.")
        return []
    except OperationalError:
        print("Error operativo durante la consulta.")
        return []


def consulta_DELETE(conexion: MySQLConnection, consulta: str, datos: Optional[Tuple] = None):
    try:
        cursor = conexion.cursor()
        if datos is None:
            cursor.execute(consulta)
        else:
            cursor.execute(consulta, datos)
        conexion.commit()
        filas_afectadas = cursor.rowcount
        cursor.close()

        if filas_afectadas > 0:
            return list(range(1, filas_afectadas + 1))
        else:
            return []

    except IntegrityError:
        print("Error: No se puede borrar por restricción de clave foránea.")
        return []
    except ProgrammingError:
        print("Error en la consulta SQL.")
        return []
    except OperationalError:
        print("Error operativo durante el DELETE.")
        return []


def consulta_INSERT(conexion: MySQLConnection, consulta: str, datos: Optional[Tuple[Any, ...]] = None):
    try:
        cursor = conexion.cursor()
        if datos is None:
            cursor.execute(consulta)
        else:
            cursor.execute(consulta, datos)

        conexion.commit()
        filas_afectadas = cursor.rowcount
        cursor.close()
        return filas_afectadas

    except IntegrityError:
        conexion.rollback()
        print("Error de integridad (clave duplicada o restricción).")
        return []

    except ProgrammingError as error:
        conexion.rollback()
        print(f"Error en la consulta SQL: {error}")
        return []

    except OperationalError as error:
        conexion.rollback()
        print(f"Error operativo durante INSERT/UPDATE: {error}")
        return []


def pintar_tabla(resultados: List[Dict[str, Any]]):
    if not resultados:
        print("No hay registros para mostrar.")
        return
    lista_titulos = [clave for clave in resultados[0].keys()]
    for titulo in lista_titulos:
        print(f"{titulo} ", end="")
    print()

    for elemento in resultados:
        for valor in elemento.values():
            print(f"{valor} ", end="")
        print()


def NIF_valido(nif: str) -> bool:
    if len(nif) != 9 or not nif[:8].isdigit() or not nif[8].isalpha():
        print("NIF incorrecto. Debe tener 8 números y 1 letra.")
        return False
    elif not letra_correcta(nif):
        print("NIF incorrecto. Los números y las letras no concuerdan.")
        return False
    else:
        return True


def letra_correcta(nif: str) -> bool:
    tabla_letras = "TRWAGMYFPDXBNJZSQVHLCKE"
    letra = nif[-1]
    numeros = nif[:8]
    control = int(numeros) % 23
    letra_correcta = tabla_letras[control]
    return letra_correcta == letra


def dato_vacio(campo: str) -> bool:
    if campo.strip():
        return False
    else:
        print("El campo no puede estar vacío.")
        return True


def telefono_valido(telefono: str) -> bool:
    if telefono == "" or (telefono.isdigit() and len(telefono) == 9):
        return True
    else:
        print("Teléfono incorrecto. Debe tener 9 dígitos o dejarse vacío.")
        return False

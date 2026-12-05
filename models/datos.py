# models/datos.py
# Modelo de datos: tablas y consultas de SQLite para la app de finanzas personales.
# Es el único archivo de la app que usa sqlite3.

import sqlite3
import os

RUTA_BD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datos.db")


def obtener_conexion():
    """Devuelve una conexión a la base de datos SQLite datos.db."""
    conexion = sqlite3.connect(RUTA_BD)
    conexion.row_factory = sqlite3.Row
    return conexion


def inicializar_base_de_datos():
    """Crea la tabla transacciones si no existe."""
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS transacciones (
                id INTEGER PRIMARY KEY,
                fecha TEXT NOT NULL,
                tipo TEXT NOT NULL,
                monto REAL NOT NULL,
                descripcion TEXT NOT NULL,
                categoria TEXT
            )
            """
        )
        conexion.commit()
    finally:
        conexion.close()


def guardar_transaccion(fecha, tipo, monto, descripcion, categoria=None):
    """Guarda una transacción en la base de datos.

    Recibe: fecha (texto), tipo (ingreso/gasto), monto (numero),
    descripcion (texto), categoria (texto o nulo si es ingreso).
    Devuelve el id del registro insertado.
    """
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            """
            INSERT INTO transacciones (fecha, tipo, monto, descripcion, categoria)
            VALUES (?, ?, ?, ?, ?)
            """,
            (fecha, tipo, monto, descripcion, categoria),
        )
        conexion.commit()
        return cursor.lastrowid
    finally:
        conexion.close()


def consultar_transacciones(mes=None, anio=None):
    """Consulta las transacciones guardadas.

    Recibe opcionalmente mes (1-12) y anio (ej. 2026) para filtrar.
    Si no se reciben, devuelve todas las transacciones ordenadas por fecha descendente.
    """
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        if mes is not None and anio is not None:
            cursor.execute(
                """
                SELECT id, fecha, tipo, monto, descripcion, categoria
                FROM transacciones
                WHERE strftime('%m', fecha) = ? AND strftime('%Y', fecha) = ?
                ORDER BY fecha DESC, id DESC
                """,
                (f"{mes:02d}", str(anio)),
            )
        else:
            cursor.execute(
                """
                SELECT id, fecha, tipo, monto, descripcion, categoria
                FROM transacciones
                ORDER BY fecha DESC, id DESC
                """
            )
        return [dict(fila) for fila in cursor.fetchall()]
    finally:
        conexion.close()


# Inicialización automática: al importar el módulo, la tabla se crea si no existe.
inicializar_base_de_datos()

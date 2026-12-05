# models/reglas.py
# Reglas de negocio: validaciones y cálculos.
# No usa sqlite3.

import math
from datetime import datetime


TIPOS_VALIDOS = ("ingreso", "gasto")
CATEGORIAS_GASTO = ("esenciales", "disfrute", "ahorro e inversión", "imprevistos")


def validar_monto(monto):
    """Valida que el monto sea un número finito mayor que cero.

    Recibe el monto tal como llega del formulario (texto).
    Rechaza "nan", "inf" y cualquier valor que no sea un número finito.
    Devuelve una tupla (es_valido, valor, mensaje_error):
      - es_valido: bool, True si el monto es válido.
      - valor: float o None, el monto convertido si es válido.
      - mensaje_error: str o None, mensaje de error si no es válido.
    """
    if monto is None:
        return False, None, "El valor no puede estar vacío."

    texto = str(monto).strip()

    if texto == "":
        return False, None, "El valor no puede estar vacío."

    try:
        valor = float(texto)
    except ValueError:
        return False, None, "El valor debe ser un número."

    if not math.isfinite(valor):
        return False, None, "El valor debe ser un número."

    if valor <= 0:
        return False, None, "El valor debe ser mayor que cero."

    return True, valor, None


def formatear_pesos(valor):
    """Formatea un número como pesos colombianos (texto).

    Punto para miles, coma para decimales y dos decimales.
    Ejemplo: 12000 -> "12.000,00"; 12000000 -> "12.000.000,00".
    Si el valor no es un número válido, devuelve el texto tal cual.
    """
    texto_original = "" if valor is None else str(valor)

    if isinstance(valor, bool):
        return texto_original

    try:
        numero = float(valor)
    except (TypeError, ValueError):
        return texto_original

    if not math.isfinite(numero):
        return texto_original

    if numero == 0:
        numero = 0.0  # evita mostrar "-0,00"

    # Formato en-US "12,000.00" y luego se cambian los separadores.
    texto = f"{numero:,.2f}"
    return texto.replace(",", "#").replace(".", ",").replace("#", ".")


def validar_tipo(tipo):
    """Valida que el tipo sea ingreso o gasto.

    Devuelve una tupla (es_valido, mensaje_error).
    """
    if tipo not in TIPOS_VALIDOS:
        return False, "Debes elegir si es ingreso o gasto."
    return True, None


def validar_fecha(fecha):
    """Valida que la fecha sea obligatoria y tenga formato AAAA-MM-DD.

    Devuelve una tupla (es_valido, mensaje_error).
    """
    texto = (fecha or "").strip()

    if texto == "":
        return False, "La fecha es obligatoria."

    try:
        datetime.strptime(texto, "%Y-%m-%d")
    except ValueError:
        return False, "La fecha no es válida."

    return True, None


def validar_descripcion(descripcion):
    """Valida que la descripción no esté vacía.

    Devuelve una tupla (es_valido, mensaje_error).
    """
    if (descripcion or "").strip() == "":
        return False, "La descripción es obligatoria."
    return True, None


def validar_categoria(tipo, categoria):
    """Aplica la regla de categoría según el tipo.

    - Ingreso: la categoría no aplica, se guarda nula (SPEC sección 6).
    - Gasto: la categoría es obligatoria y debe ser una de CATEGORIAS_GASTO.

    Devuelve una tupla (es_valido, categoria_a_guardar, mensaje_error).
    """
    if tipo == "ingreso":
        return True, None, None

    texto = (categoria or "").strip()

    if texto not in CATEGORIAS_GASTO:
        return False, None, "Debes elegir una categoría válida para el gasto."

    return True, texto, None


def validar_movimiento(fecha, tipo, descripcion, monto, categoria):
    """Valida un movimiento completo y devuelve los datos listos para guardar.

    Recibe los valores tal como llegan del formulario (texto).
    Devuelve una tupla (es_valido, datos, mensaje_error):
      - datos: dict con fecha, tipo, monto (float), descripcion y categoria
        (nula si es ingreso), o None si no es válido.
      - mensaje_error: primer error encontrado, o None.
    """
    es_valido, error = validar_tipo(tipo)
    if not es_valido:
        return False, None, error

    es_valido, error = validar_fecha(fecha)
    if not es_valido:
        return False, None, error

    es_valido, error = validar_descripcion(descripcion)
    if not es_valido:
        return False, None, error

    es_valido, valor, error = validar_monto(monto)
    if not es_valido:
        return False, None, error

    es_valido, categoria_guardada, error = validar_categoria(tipo, categoria)
    if not es_valido:
        return False, None, error

    datos = {
        "fecha": fecha.strip(),
        "tipo": tipo,
        "monto": valor,
        "descripcion": descripcion.strip(),
        "categoria": categoria_guardada,
    }
    return True, datos, None

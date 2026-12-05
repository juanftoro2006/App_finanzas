# models/reglas.py
# Reglas de negocio: validaciones y cálculos.
# No usa sqlite3.


def validar_monto(monto):
    """Valida que el monto sea un número mayor que cero.

    Recibe el monto tal como llega del formulario (texto).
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

    if valor <= 0:
        return False, None, "El valor debe ser mayor que cero."

    return True, valor, None

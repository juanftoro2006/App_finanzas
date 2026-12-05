# controllers/registrar.py
# Controlador del registro de ingresos y gastos.
# No lleva SQL ni reglas de negocio: las validaciones están en models/reglas.py.

from flask import Blueprint, request, render_template, redirect, url_for

from models.datos import guardar_transaccion, consultar_transacciones
from models.reglas import validar_movimiento

registrar_bp = Blueprint("registrar", __name__)


@registrar_bp.route("/registrar", methods=["GET", "POST"])
def registrar_movimiento():
    """GET: muestra el formulario y la lista de movimientos guardados.
    POST: valida el movimiento con las reglas y lo guarda, o muestra el error.
    """
    movimientos = consultar_transacciones()

    if request.method == "POST":
        fecha = request.form.get("fecha", "")
        tipo = request.form.get("tipo", "")
        descripcion = request.form.get("descripcion", "")
        categoria = request.form.get("categoria", "")
        monto_texto = request.form.get("monto", "")

        es_valido, datos, error = validar_movimiento(
            fecha, tipo, descripcion, monto_texto, categoria
        )

        if not es_valido:
            return render_template(
                "registrar.html",
                error=error,
                fecha=fecha,
                tipo=tipo,
                descripcion=descripcion,
                categoria=categoria,
                monto=monto_texto,
                movimientos=movimientos,
            )

        guardar_transaccion(
            datos["fecha"],
            datos["tipo"],
            datos["monto"],
            datos["descripcion"],
            datos["categoria"],
        )
        return redirect(url_for("registrar.registrar_movimiento"))

    return render_template(
        "registrar.html",
        error=None,
        fecha="",
        tipo="",
        descripcion="",
        categoria=None,
        monto="",
        movimientos=movimientos,
    )

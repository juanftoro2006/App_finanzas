# controllers/registrar.py
# Controlador del registro de ingresos y gastos.
# No lleva SQL.

from flask import Blueprint, request, render_template, redirect, url_for

from models.datos import guardar_transaccion, consultar_transacciones
from models.reglas import validar_monto

registrar_bp = Blueprint("registrar", __name__)


@registrar_bp.route("/registrar", methods=["GET", "POST"])
def registrar_movimiento():
    """GET: muestra el formulario y la lista de movimientos guardados.
    POST: valida el monto y guarda el movimiento, o muestra el error.
    """
    movimientos = consultar_transacciones()

    if request.method == "POST":
        fecha = request.form.get("fecha", "").strip()
        tipo = request.form.get("tipo", "").strip()
        descripcion = request.form.get("descripcion", "").strip()
        categoria = request.form.get("categoria", "").strip() or None
        monto_texto = request.form.get("monto", "")

        es_valido, monto, error = validar_monto(monto_texto)

        if not es_valido:
            return render_template(
                "registrar.html",
                error=error,
                fecha=fecha,
                tipo=tipo,
                descripcion=descripcion,
                categoria=categoria,
                movimientos=movimientos,
            )

        guardar_transaccion(fecha, tipo, monto, descripcion, categoria)
        return redirect(url_for("registrar.registrar_movimiento"))

    return render_template(
        "registrar.html",
        error=None,
        fecha="",
        tipo="",
        descripcion="",
        categoria=None,
        movimientos=movimientos,
    )

# app.py
# Punto de entrada de la app Flask.
# Crea la app, registra los controladores e inicializa la base de datos.

import os
from flask import Flask
from models.datos import inicializar_base_de_datos
from controllers.registrar import registrar_bp


def crear_app():
    app = Flask(__name__)
    app.secret_key = os.environ.get("SECRET_KEY", "dev-finanzas-cambiar-en-produccion")
    app.register_blueprint(registrar_bp)
    return app


app = crear_app()

# Inicializar la base de datos al arrancar (crea datos.db y la tabla si no existen).
inicializar_base_de_datos()


if __name__ == "__main__":
    app.run(host="localhost", port=5000, debug=True)

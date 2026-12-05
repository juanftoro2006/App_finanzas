# Bitácora

- T1 completada: se creó models/datos.py con la tabla transacciones y las funciones guardar_transaccion y consultar_transacciones, con inicialización automática al importar.
- T2 completada: backend de la historia 1 — models/reglas.py (validar_monto), controllers/registrar.py (ruta /registrar GET y POST), app.py (Flask, registro de controlador, inicialización de BD, puerto 5000) y requirements.txt (solo flask).
- T3 completada: frontend de la historia 1 — templates/registrar.html (formulario ingreso/gasto, fecha, descripción, valor, categoría y lista de movimientos) y static/estilos.css (apariencia minimalista y responsive).
- Corrección QA historia 1 (backend): models/reglas.py (validar_tipo, validar_fecha, validar_descripcion, validar_categoria con categoría nula para ingresos, validar_movimiento, validar_monto rechaza nan/inf), controllers/registrar.py (llama a validar_movimiento) y app.py (ruta / redirige a /registrar).
- Corrección QA historia 1 (frontend): templates/registrar.html (se quitó el script que ocultaba la categoría y se dejó visible con nota; se quitaron required y min para que el mensaje de error sea de la app con novalidate; el valor se muestra con formato 12,000.00) y static/estilos.css (clase .ayuda).
- Historia 1 (backend, cambios de formulario): controllers/registrar.py (el POST con error pasa monto=valor escrito; el GET pasa monto=vacio), models/reglas.py (formatear_pesos) y app.py (filtro Jinja2 pesos = formatear_pesos).
- Historia 1 (frontend, cambios de formulario): templates/registrar.html (el campo Valor conserva el valor escrito con value="{{ monto or '' }}" y la tabla muestra el monto con el filtro pesos).

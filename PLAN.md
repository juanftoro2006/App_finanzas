# PLAN.md — Control financiero personal (regla 50/30/20)

Fuente de verdad: SPEC.md. Arquitectura MVC según AGENTS.md.

## 1. Archivos

- app.py: crea la app de Flask en la variable `app` y registra los controladores. Arranca en http://localhost:5000.
- controllers/: controladores con las rutas que reciben cada clic (registrar movimiento, resumen mes, colchón). No llevan SQL.
- models/datos.py: modelo de datos. Tablas y consultas de SQLite (transacciones, colchon). Es el único archivo que usa sqlite3. La base se llama datos.db y se crea sola al arrancar si no existe.
- models/reglas.py: modelo de reglas. Cálculos y validaciones del negocio (monto mayor que cero, totales por categoría, porcentajes, semáforos, meses cubiertos del colchón). No usa sqlite3.
- templates/: vistas HTML con Jinja2 (registrar, resumen, colchón). Solo muestran lo que reciben; no calculan.
- static/estilos.css: apariencia. Textos en español y usable en celular.
- requirements.txt: solo `flask`.
- datos.db: base de datos SQLite. Se crea sola al arrancar si no existe.

## 2. Datos

- transacciones
  - Campos: id (entero PK), fecha (fecha), tipo (texto: ingreso/gasto), monto (numero), descripcion (texto), categoria (texto: esenciales / disfrute / ahorro e inversión / imprevistos; nulo si es ingreso).
  - Ejemplo: id=1, fecha=2026-12-05, tipo=gasto, monto=12000, descripcion="Almuerzo", categoria="esenciales".
- colchon
  - Campos: id, monto_disponible (numero), fecha_actualizacion (fecha/hora). Una sola fila porque no hay usuarios.
  - Ejemplo: id=1, monto_disponible=900000, fecha_actualizacion=2026-12-05 08:30:00.

## 3. Tareas (máximo 12)

Historia 1 — Registrar ingresos y gastos
- [x] T1 (datos): models/datos.py — crear tabla transacciones y funciones guardar/consultar movimientos. Ayuda a CA 1.1 y 1.2.
- [x] T2 (backend): controllers/ y app.py — ruta registrar (GET formulario, POST guardar) y validar que el monto sea mayor que cero; si no, mostrar error y no guardar. Ayuda a CA 1.1, 1.2 y 1.3.
- [x] T3 (frontend): templates/ — página de registrar con formulario (ingreso/gasto, fecha, descripción, valor, categoría) y lista de movimientos guardados. Ayuda a CA 1.1.

Historia 2 — Resumen mensual y regla 50/30/20
- [ ] T4 (backend): models/reglas.py — cálculos de ingreso neto, totales por categoría, porcentajes sobre el ingreso neto y semáforo verde/rojo (esenciales > 50 %, disfrute > 30 %, ahorro e inversión < 20 % = rojo). Ayuda a CA 2.1 y 2.2.
- [ ] T5 (backend): controllers/ y app.py — ruta resumen del mes actual; si no hay ingresos, mostrar mensaje de que no hay datos. Ayuda a CA 2.1 y 2.3.
- [ ] T6 (frontend): templates/ — página de resumen con ingreso neto, totales por categoría, porcentajes y semáforos. Ayuda a CA 2.1, 2.2 y 2.3.

Historia 3 — Colchón de emergencia
- [ ] T7 (datos): models/datos.py — crear tabla colchon y funciones guardar/consultar el saldo (una sola fila). Ayuda a CA 3.1 y 3.3.
- [ ] T8 (backend): models/reglas.py — cálculo de meses cubiertos (mínimo 3 meses de esenciales, ideal 6 meses) y semáforo verde si cubre al menos 3 meses, rojo si menos. Ayuda a CA 3.1 y 3.2.
- [ ] T9 (backend): controllers/ y app.py — ruta colchón; si no hay saldo ni gastos esenciales, mostrar cero meses y mensaje de que no hay datos. Ayuda a CA 3.1 y 3.3.
- [ ] T10 (frontend): templates/ — página de colchón con saldo disponible, colchón mínimo, colchón ideal, meses cubiertos y semáforo. Ayuda a CA 3.1, 3.2 y 3.3.

Transversal
- [ ] T11 (backend): app.py y requirements.txt — crear app Flask, inicializar la base al arrancar y que arranque sin errores en http://localhost:5000. Ayuda a definición de terminado.
- [ ] T12 (frontend): static/estilos.css — apariencia usable en celular, textos en español. Ayuda a definición de terminado.

Resumen de tareas: T1-T3 (historia 1), T4-T6 (historia 2), T7-T10 (historia 3), T11-T12 (transversal).

## 4. Decisiones

1. El saldo del colchón se ingresa manualmente por el usuario (no se deriva de "ahorro e inversión"). Motivo: SPEC sección 6 define la tabla colchon con monto_disponible independiente y la sección 8 deja abierta la pregunta; como hay una sola fila y sin usuarios, el usuario edita el saldo disponible directamente.
2. "Imprevistos" NO cuenta como esenciales en la regla 50/30/20. Motivo: SPEC solo menciona "gastos esenciales" para el colchón y no dice que imprevistos sean esenciales; la categoría esenciales se usa tal cual.
3. El resumen se consulta solo del mes actual. Motivo: SPEC 2.1 y 2.3 hablan siempre del mes actual; no entra ver meses pasados (sección ALCANCE).

Detengo y espero la aprobación del equipo humano antes de seguir.
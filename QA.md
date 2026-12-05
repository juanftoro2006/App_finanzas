# QA: Historia 1, criterios 1.1, 1.2 y 1.3

Revisión hecha leyendo el código. No ejecuté la app ni abrí el navegador. Los pasos de clics son para que una persona los compruebe.

## Criterios

**1.1 — CUMPLE (leyendo el código)**
- Evidencia: `templates/registrar.html` líneas 22–57 tienen el formulario con fecha, tipo, descripción, valor, categoría y el botón Guardar. `controllers/registrar.py` líneas 40–41 guardan y redirigen a la misma página. Esa página vuelve a consultar (línea 18) y `templates/registrar.html` líneas 61–90 muestran la tabla con fecha, tipo, descripción, valor y categoría.
- Pasos para comprobarlo:
  1. Ejecutar `python app.py` y abrir http://localhost:5000/registrar. (Ver defecto 3: la raíz da 404.)
  2. Elegir Tipo = Gasto.
  3. Escribir fecha, descripción "Almuerzo", valor 12000 y elegir categoría Disfrute.
  4. Pulsar Guardar.
  5. La página se recarga y la fila aparece en "Movimientos guardados" con Gasto, Disfrute y 12000.0.

**1.2 — NO CUMPLE**
- El tipo sí se guarda bien: `controllers/registrar.py` línea 22 y `models/datos.py` línea 55 guardan "ingreso" o "gasto".
- El fallo está en la categoría de los ingresos. `templates/registrar.html` líneas 47–55 muestran el select de categoría sin opción vacía, así que "Esenciales" queda seleccionada por defecto. Las líneas 98–103 solo ocultan el campo con `display: none` cuando el tipo es ingreso; el select sigue en el formulario y se envía. `controllers/registrar.py` línea 24 pasa ese valor tal cual, y `models/datos.py` línea 55 lo guarda. Resultado: un ingreso queda con categoría "esenciales". La especificación (sección 6) dice que categoría debe ser nula si es ingreso.
- Pasos para comprobarlo:
  1. Abrir http://localhost:5000/registrar.
  2. Elegir Tipo = Ingreso. El campo Categoría desaparece.
  3. Escribir fecha, descripción "Sueldo" y valor 1000000, y pulsar Guardar.
  4. En la tabla, la fila muestra Tipo "ingreso" y Categoría "esenciales". Debería mostrar "—".
  5. Repetir con Tipo = Gasto y categoría "Disfrute": la fila muestra "gasto" y "disfrute", y eso sí es correcto.

**1.3 — CUMPLE (leyendo el código, con una observación)**
- Vacío: `templates/registrar.html` línea 44 tiene `required`, así que el navegador bloquea el envío. Si llega al servidor, `models/reglas.py` líneas 20–21 devuelven "El valor no puede estar vacío.", y `controllers/registrar.py` líneas 29–38 vuelven a mostrar la plantilla sin guardar.
- Cero: `models/reglas.py` líneas 28–29 rechazan valor <= 0 con "El valor debe ser mayor que cero." El HTML acepta 0 porque `min="0"` lo permite. El mensaje de la app aparece, y no hay redirección ni guardado.
- Negativo: `min="0"` hace que el navegador bloquee el envío con su propio mensaje. Si llega al servidor, `reglas.py` línea 28 también lo rechaza.
- Observación: en vacío y negativo el mensaje que ve la persona es el nativo del navegador, no el de la app. El de la app solo aparece si se envía el formulario sin pasar por el navegador.
- Pasos para comprobarlo:
  1. Abrir http://localhost:5000/registrar, elegir tipo, dejar Valor vacío y pulsar Guardar. El navegador pide completar el campo y no guarda.
  2. Escribir 0 y pulsar Guardar. Aparece la alerta roja "El valor debe ser mayor que cero." y la tabla no cambia.
  3. Escribir -5 y pulsar Guardar. El navegador bloquea el envío y no guarda.

## Reglas de AGENTS.md

- **Solo models/datos.py usa sqlite3: CUMPLE.** La búsqueda en los `.py` de la app solo encuentra `sqlite3` en `models/datos.py` (líneas 5, 13, 14). En `models/reglas.py` aparece solo en un comentario.
- **Controladores sin SQL: CUMPLE.** `controllers/registrar.py` no tiene SQL. Solo llama a `guardar_transaccion`, `consultar_transacciones` y `validar_monto`.
- **Controladores sin cálculos de negocio: INCUMPLE PARCIALMENTE.** `controllers/registrar.py` línea 24 hace `or None` y `.strip()`, que es normalización. Pero no aplica la regla "categoría nula si es ingreso" ni valida tipo, fecha o descripción. Esa validación debería estar en `models/reglas.py`.
- **Plantillas sin cálculos: INCUMPLE PARCIALMENTE.** `templates/registrar.html` líneas 98–103 contienen una regla de negocio ("la categoría solo aplica a gastos") en JavaScript dentro de la vista. Lo demás solo muestra datos (`{{ m.categoria or '—' }}` es un texto de respaldo).

## Resumen

- Criterios que cumplen: **2** (1.1 y 1.3, leyendo el código).
- Criterios que no cumplen: **1** (1.2).
- No se pudo comprobar leyendo el código: **0**.

**Defectos, del más grave al menos grave:**

1. **Alta — Ingresos guardados con categoría.** La regla "categoría nula si es ingreso" no existe en el servidor. Un ingreso queda como "esenciales" (`templates/registrar.html` 47–55 y 98–103; `controllers/registrar.py` 24; `models/datos.py` 55). Esto contamina los datos para el resumen 50/30/20 de la historia 2.
2. **Media — Validación del servidor incompleta.** `controllers/registrar.py` guarda tipo, fecha y descripción sin validarlos (líneas 21–23 y 40). Un envío directo puede guardar un registro con tipo vacío o descripción vacía, porque esas reglas solo existen como `required` en el navegador. Incumple la regla de capas de AGENTS.md.
3. **Media — Ruta raíz inexistente.** `app.py` no tiene ruta "/". Al abrir http://localhost:5000 aparece 404, aunque AGENTS.md y la sección 7 de SPEC.md piden abrir esa dirección. Solo funciona /registrar.
4. **Media — Regla de capas en la vista.** La regla "la categoría solo aplica a gastos" vive en JavaScript dentro de `templates/registrar.html` (98–107), no en `models/reglas.py`. Es la causa del defecto 1.
5. **Baja — Valores especiales aceptados por POST directo.** `models/reglas.py` línea 24 acepta "nan" y "inf" con `float()`. "nan" pasa la comprobación de la línea 28 (`nan <= 0` es falso). Según la lectura del código, SQLite guardaría NaN como NULL y el `NOT NULL` de `models/datos.py` fallaría con error 500. Esto no lo ejecuté. El navegador no deja escribir "nan" en un campo `type="number"`, así que solo ocurre con un envío directo.
6. **Baja — Mensaje de error del navegador.** En 1.3, vacío y negativo los muestra el navegador, no la app. Puede ser aceptable, pero la especificación dice "mostrar un mensaje de error" sin precisar quién lo muestra.
7. **Baja — Formato del valor.** La tabla muestra `{{ m.monto }}` sin formato, así que aparece "12000.0". No lo pide ningún criterio.

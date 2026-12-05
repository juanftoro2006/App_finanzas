# SPEC.md — Control financiero personal (regla 50/30/20)

## 1. Problema
Una persona que vive de su sueldo no sabe en qué se le va la plata cada mes ni si está ahorrando lo suficiente, y lo lleva en la cabeza o en notas del celular. No tiene una forma sencilla de ver si cumple la regla 50/30/20 ni cuánto cubre su colchón de emergencia.

## 2. Usuarios
Una sola persona que administra sus finanzas personales, desde su computador (la app también se ve bien en celular).

## 3. Historias de usuario
1. Como persona que vive de su sueldo quiero registrar ingresos y gastos con fecha, descripción, valor y categoría para saber en qué se me va la plata.
2. Como persona que vive de su sueldo quiero ver cómo se reparte mi mes frente a la regla 50/30/20 con un semáforo verde o rojo por categoría para saber si estoy gastando bien.
3. Como persona que vive de su sueldo quiero ver cuántos meses de gastos esenciales cubre mi colchón de emergencia para saber si estoy protegido ante imprevistos.

## 4. Criterios de aceptación

Historia 1 — Registrar ingresos y gastos
1.1 CUANDO el usuario abre la página de registrar, elige ingreso o gasto, completa fecha, descripción, valor y categoría y presiona guardar EL SISTEMA DEBE mostrar el registro guardado en la lista de movimientos.
1.2 CUANDO el usuario guarda un ingreso EL SISTEMA DEBE clasificarlo como ingreso y CUANDO guarda un gasto EL SISTEMA DEBE clasificarlo como gasto con su categoría.
1.3 SI el usuario deja el valor vacío o escribe un valor cero o negativo ENTONCES EL SISTEMA DEBE mostrar un mensaje de error y no guardar el registro.

Historia 2 — Resumen mensual y regla 50/30/20
2.1 CUANDO el usuario abre el resumen del mes actual EL SISTEMA DEBE mostrar el ingreso neto del mes, el total por categoría y el porcentaje de cada uno sobre el ingreso neto.
2.2 CUANDO el porcentaje de esenciales supera el 50 % o el de disfrute supera el 30 % o el de ahorro e inversión está debajo del 20 % EL SISTEMA DEBE mostrar ese semáforo en rojo; si cumple el límite, EL SISTEMA DEBE mostrarlo en verde.
2.3 SI no hay ingresos registrados en el mes ENTONCES EL SISTEMA DEBE mostrar un mensaje indicando que no hay datos para calcular el resumen.

Historia 3 — Colchón de emergencia
3.1 CUANDO el usuario abre la página del colchón EL SISTEMA DEBE mostrar el saldo del colchón, el colchón mínimo (3 meses de esenciales) y el ideal (6 meses de esenciales).
3.2 CUANDO el colchón cubre al menos 3 meses de gastos esenciales EL SISTEMA DEBE mostrar el semáforo en verde; si cubre menos de 3 meses EL SISTEMA DEBE mostrarlo en rojo.
3.3 SI no hay saldo de colchón ni gastos esenciales registrados ENTONCES EL SISTEMA DEBE mostrar cero meses cubiertos y un mensaje de que no hay datos.

## 5. Alcance
Entra en la versión 1:
- Registro de ingresos (fecha, descripción, valor) y gastos (fecha, descripción, valor, categoría: esenciales, disfrute, ahorro e inversión, imprevistos).
- Resumen del mes actual con totales por categoría, porcentaje sobre el ingreso neto y semáforo verde/rojo de la regla 50/30/20.
- Colchón de emergencia: saldo, meses cubiertos, mínimo (3 meses) e ideal (6 meses), con semáforo.
- Una sola persona, sin usuarios ni contraseñas, un dispositivo, datos persistentes en SQLite (datos.db).
- Textos en español, vista usable en celular.

NO entra en la versión 1:
- Usuarios, contraseñas o autenticación.
- Pagos, transacciones bancarias ni conexión con bancos o extractos.
- Varios dispositivos ni sincronización.
- Presupuestos con alertas, metas de ahorro con progreso, reportes anuales o comparativos.
- Inversiones reales, simuladores de CDT ni recomendaciones de inversión.
- IA.

## 6. Datos
- transacciones: id (entero PK), fecha (fecha), tipo (texto: ingreso/gasto), monto (numero), descripcion (texto), categoria (texto: esenciales / disfrute / ahorro e inversión / imprevistos; nulo si es ingreso).
- colchon: id, monto_disponible (numero), fecha_actualizacion (fecha/hora). Una sola fila porque no hay usuarios.

## 7. Definición de terminado
- Todos los criterios de aceptación se cumplen y se verifican haciendo clic en el navegador.
- Los datos siguen guardados al cerrar la app y volver a abrirla (persisten en datos.db).
- La app arranca sin errores con `python app.py` y se abre en http://localhost:5000.

## 8. Preguntas abiertas
1. ¿El saldo del colchón se ingresa manualmente por el usuario o se deriva de la categoría "ahorro e inversión"?
2. ¿Los gastos de categoría "imprevistos" cuentan como esenciales en el cálculo de la regla 50/30/20?
3. ¿El ingreso a registrar es el sueldo neto ya descontado (salud, pensión, parafiscales) o el sueldo bruto?
4. ¿El resumen se consulta siempre del mes actual o se permite ver meses pasados?
5. ¿Cuántos meses de historial se deben conservar y mostrar en la lista de movimientos?

---

Resumen (5 líneas):
1. El equipo quiere una app web sencilla de finanzas personales para una sola persona desde su computador.
2. Debe registrar ingresos y gastos con fecha, descripción, valor y categoría (esenciales, disfrute, ahorro e inversión, imprevistos).
3. Debe mostrar el resumen mensual frente a la regla 50/30/20 con semáforo verde/rojo por categoría.
4. Debe mostrar cuántos meses de gastos esenciales cubre el colchón de emergencia (mínimo 3, ideal 6).
5. No lleva usuarios, contraseñas, pagos ni IA; los datos persisten en SQLite.

Preguntas abiertas para el equipo humano (ver sección 8):
1. ¿El saldo del colchón se ingresa manualmente o se deriva de "ahorro e inversión"?
2. ¿"Imprevistos" cuenta como esenciales en la regla 50/30/20?
3. ¿El ingreso es sueldo neto o bruto?
4. ¿Se consulta solo el mes actual o también meses pasados?
5. ¿Cuántos meses de historial se conservan y muestran?

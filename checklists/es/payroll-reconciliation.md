# Cuadre anual de nóminas: diez comprobaciones y cuatro prompts para ChatGPT, Claude o Copilot

Plantilla de Agents Finance, libre para usar y adaptar. Sustituye cada {{VARIABLE}}. Usa solo totales por remesa: sin nombres, NIF, números de afiliación ni cuentas bancarias. Revisa cada respuesta antes de usarla.

Libro de ejemplo: ejemplo-cierre-nominas-2026.es.xlsx (datos inventados).

Guía: https://agentsfinance.io/es/entradas/conciliacion-nominas-contabilidad-modelo-111-190-chatgpt-claude-copilot/

## Las diez comprobaciones

| # | Comprobación | Resultado esperado | Dónde ayuda la IA |
|---|---|---|---|
| 1 | Cada remesa cuadra: devengado − retención − SS del trabajador = líquido | Ninguna remesa descuadrada | El prompt 1 recalcula todas |
| 2 | Las remesas suman bien por mes, trimestre y año | Totales trimestrales iguales a los de la aplicación de nóminas | El prompt 1 hace los totales |
| 3 | Cada remesa tiene su asiento, también las de fuera de ciclo (bonus, atrasos) | Un asiento por remesa | El prompt 2 puntea remesas y asientos |
| 4 | Devengado del año = saldo de la 640 | Cero, o explicado | El prompt 2 resta |
| 5 | SS a cargo de la empresa = saldo de la 642 | Cero, o explicado | El prompt 2 señala descuadres iguales y de signo contrario |
| 6 | Saldo de la 4751 a 31/12 = retenciones aún no ingresadas | Normalmente, las del 4T | El prompt 2 calcula lo que debería tener |
| 7 | Saldo de la 476 = cotizaciones pendientes de pago | Normalmente, las de diciembre | El prompt 2 lo calcula |
| 8 | Cada transferencia de nóminas del banco está punteada con una remesa; la 465 queda a cero si todo está pagado | Nada sin puntear | El prompt 2 lista lo huérfano |
| 9 | Cada 111 presentado = retenciones de las nóminas de ese periodo | Cero, o corrección prevista | El prompt 3 los compara |
| 10 | Pagos fuera de nómina (dietas, gastos, retribuciones en especie pagadas por proveedores) revisados | Lista para que nóminas decida | Preguntar, no suponer |

## Prompt 1 — Comprobar que el resumen de nóminas suma bien

```text
Adjunto el resumen de nóminas de {{AÑO}}, una fila por remesa, solo con totales.
1. En cada remesa, recalcula: devengado − retención IRPF − Seguridad Social del trabajador = líquido. Lista las remesas en las que el resultado no coincide con la columna de líquido, con la diferencia.
2. Da los totales por mes, por trimestre y del año de cada columna. Enseña las sumas.
3. Lista aparte las remesas que no son la nómina ordinaria del mes (bonus, atrasos, regularizaciones, finiquitos).
No redondees, agrupes ni quites ninguna remesa. Si falta una columna, para y pregúntame.
```

## Prompt 2 — Nóminas frente a contabilidad y banco

```text
Adjunto también los asientos y los saldos a {{FECHA_CIERRE}} de las cuentas 640, 642, 4751, 476 y 465, y los movimientos de nóminas del extracto bancario.
Las retenciones se ingresan {{REGLA_PAGO_111}}; la Seguridad Social se paga {{REGLA_PAGO_SS}}.
1. Puntea cada remesa con su asiento de nómina. Lista remesas sin asiento y asientos sin remesa.
2. Para la 640 y la 642, da el total según nóminas, el saldo contable y la diferencia.
3. Calcula qué saldo deberían tener la 4751, la 476 y la 465 a {{FECHA_CIERRE}} según las nóminas y las reglas de pago, y compáralo con el saldo contable.
4. Puntea cada movimiento del banco con una remesa o un asiento de pago y lista lo que quede sin puntear.
5. Clasifica cada diferencia como FALTA, CUENTA EQUIVOCADA (mismo importe con signo contrario en dos cuentas), DESFASE TEMPORAL o SIN EXPLICAR, enseñando la cuenta. No propongas asientos.
```

## Prompt 3 — Nóminas frente a los modelos 111 y el 190

```text
Estos son los importes de los modelos 111 presentados en {{AÑO}}: {{IMPORTES_111}}.
1. Para cada periodo presentado, compara la base y las retenciones declaradas con los totales de las nóminas del mismo periodo. Enseña cada diferencia.
2. Dime qué debería declarar el 111 de {{PERIODO_PENDIENTE}} según las nóminas, incluidas las remesas fuera de ciclo.
3. Compara la suma de todos los periodos con los totales que voy a llevar al 190: {{TOTALES_190}}.
No expliques una diferencia que no veas en los ficheros; escribe SIN EXPLICAR y la pregunta que debo hacer a quien lleva las nóminas.
```

## Prompt 4 — La nota del cuadre para el archivo

```text
Usando solo los resultados anteriores, redacta una nota de 250 palabras como máximo para el archivo del cierre y la auditoría:
1. Una tabla: cada comprobación, las cifras comparadas, la diferencia y su estado (cuadra / explicada / abierta).
2. Para cada diferencia: causa, prueba que aún me falta y quién tiene que actuar (nóminas, contabilidad, fiscal).
3. Las correcciones pendientes, como lista para que yo las apruebe. Sin hechos nuevos; escribe [POR CONFIRMAR] donde falte algo.
```

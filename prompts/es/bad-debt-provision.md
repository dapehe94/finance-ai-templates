# Provisión por insolvencias de clientes: cuatro prompts para ChatGPT, Claude o Copilot

Plantilla de Agents Finance, libre para usar y adaptar. Sustituye cada {{VARIABLE}}. Revisa cada respuesta antes de usarla y no pegues datos personales que no puedas compartir.

Guía: https://agentsfinance.io/es/entradas/plantilla-provision-insolvencias-clientes-excel-chatgpt-claude-copilot/

## Prompt 1 — Pasar el informe de antigüedad de saldos a la plantilla y cuadrarlo

```text
Te adjunto el listado de partidas abiertas de clientes a {{FECHA_CIERRE}}, exportado de nuestro programa de contabilidad. El saldo de clientes (430 y 431) en el balance de sumas y saldos es {{SALDO_BALANCE}}.
1. Devuélveme una tabla con exactamente estas columnas, una fila por factura o abono pendiente: Cliente | Documento | Fecha factura | Vencimiento | Pendiente. Fechas en DD/MM/AAAA, importes con dos decimales y los abonos en negativo.
2. No agrupes, redondees ni elimines ninguna línea. Si una línea no tiene vencimiento, escribe FALTA en lugar de suponerlo.
3. Muestra la suma de Pendiente y la diferencia con {{SALDO_BALANCE}}. Si no es 0,00, enumera las líneas que podrían explicarla (cobros sin aplicar, abonos, saldos en otras cuentas). No ajustes nada.
4. Enumera aparte: líneas sin vencimiento, saldos negativos y clientes con saldos en más de una moneda.
```

## Prompt 2 — Porcentajes de pérdida a partir de tu propio historial

```text
Abajo tienes nuestro historial de los últimos {{AÑOS}} cierres: para cada tramo de antigüedad, el saldo al cierre y cuánto de ese saldo acabó dándose de baja como incobrable (cuenta 650 o aplicación del deterioro).
{{TABLA_HISTORIAL}}
1. Para cada tramo y año, calcula el porcentaje de pérdida observado = incobrable / saldo al cierre. Enseña cada división.
2. Calcula la media por tramo de todos los años, con la suma y la división.
3. Señala cualquier tramo en el que el porcentaje no suba con la antigüedad, o en el que un año sea muy distinto de los demás, y dime qué pregunta debería hacerme. No suavices ni cambies ninguna cifra.
4. Pregúntame si algo que sabemos hoy (un grupo de clientes con problemas, cambios en los plazos de cobro, la situación del sector) debería subir o bajar algún porcentaje. No propongas porcentajes finales: los decido yo.
```

## Prompt 3 — Qué clientes valorar uno a uno (y la prueba del art. 13.1 LIS)

```text
Te adjunto la hoja Saldos de nuestra plantilla de provisión a {{FECHA_CIERRE}} y estas notas del responsable de cobros: {{NOTAS_COBROS}}.
Usando solo la hoja y las notas:
1. Enumera los clientes que quizá necesiten una valoración individual en lugar de la matriz: concurso, reclamación judicial o litigio, saldos con más de {{DÍAS}} días vencidos, planes de pago incumplidos o varias facturas vencidas a la vez.
2. Para cada uno indica: cliente, documentos, importe, días vencido, el dato de la hoja o de las notas que lo ha activado y qué prueba debería buscar antes de decidir (auto de concurso, burofax o demanda, cobros posteriores al cierre).
3. Indica también si, a la fecha de cierre, se cumple alguna circunstancia del art. 13.1 de la Ley 27/2014 del Impuesto sobre Sociedades (6 meses desde el vencimiento, concurso, procesado por alzamiento de bienes, reclamación judicial o arbitraje) y si el deudor es una entidad de derecho público o una parte vinculada. Si los datos no bastan, escribe DUDOSO.
4. No propongas porcentajes. Marca como INFERIDO todo lo que hayas deducido en lugar de leerlo.
```

## Prompt 4 — Nota para el expediente de cierre, el auditor o el asesor

```text
Te paso las hojas Resumen y Matriz de nuestra provisión por insolvencias a {{FECHA_CIERRE}}. El deterioro del cierre anterior era {{SALDO_ANTERIOR}}. Los porcentajes salen de {{ORIGEN_PORCENTAJES}}.
Redacta una nota de 250 palabras como máximo para el expediente del cierre y el auditor o asesor:
1. Método: matriz por tramos de antigüedad para la cartera (estimación global) y valoración individual de clientes concretos; de dónde salen los porcentajes.
2. Una tabla: deterioro anterior, deterioro por matriz, deterioro individual, deterioro necesario y movimiento contabilizado, con los asientos 490 a 794 y 694 a 490. Recalcula cada total y dime si algo no cuadra.
3. Los clientes valorados individualmente, con el motivo en una línea cada uno, y qué parte podría ser deducible según el art. 13.1 de la Ley 27/2014 (a confirmar por el asesor fiscal).
4. Los juicios que un revisor debería cuestionar (porcentajes, ajuste por la situación actual, porcentajes individuales).
No añadas hechos que no estén en los datos; escribe [POR CONFIRMAR] donde falte algo.
```

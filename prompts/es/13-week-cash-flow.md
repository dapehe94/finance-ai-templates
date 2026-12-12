# Previsión de tesorería a 13 semanas: cuatro prompts

Plantilla de Agents Finance, de uso y adaptación libres. Sustituye los [CORCHETES] por tus datos. Guía: https://agentsfinance.io/es/entradas/prevision-tesoreria-13-semanas-plantilla-excel-chatgpt-claude-copilot/

## Prompt 1 · Convierte tus facturas pendientes en partidas

```text
Te adjunto dos exportaciones de nuestro programa contable a [FECHA]: la antigüedad de saldos de clientes (facturas emitidas pendientes de cobro) y la de proveedores (facturas recibidas pendientes de pago). Estoy preparando una previsión de tesorería a 13 semanas que empieza el [LUNES].
Para cada factura pendiente, dame una fila con exactamente estas columnas: Categoría | Concepto | Fecha prevista | Importe | Certeza | Origen o nota.
Reglas:
1. Facturas de clientes: categoría "Cobros de clientes (facturas emitidas)", importe positivo. Fecha prevista = vencimiento + el retraso habitual que te indico aquí: [CLIENTE: DÍAS DE RETRASO]. Si no te doy retraso para un cliente, usa el vencimiento y escribe "sin historial" en la nota.
2. Facturas de proveedores: categoría "Proveedores", importe negativo, en la fecha de la primera remesa de pagos posterior al vencimiento. Nuestras remesas son los [DÍAS].
3. Certeza: Seguro si la fecha está pactada por escrito; Probable en el resto. Nunca Seguro en una factura en disputa; esas, aparte.
4. No elimines, juntes ni redondees ninguna factura. Al final, dime cuántas filas y qué total salen de cada exportación, con la suma escrita, para compararlos con los informes.
```

## Prompt 2 · Busca lo que falta

```text
Te adjunto mi previsión de tesorería a 13 semanas (hoja Partidas) y los extractos bancarios de los tres últimos meses.
1. Haz una lista de los pagos que aparecen al menos dos veces en esos tres meses (nóminas, seguros sociales, alquiler, préstamos, seguros, suscripciones, liquidaciones de tarjeta) y dime si la hoja Partidas los tiene en cada mes de la previsión. Enséñame los que faltan en una tabla: concepto, importe habitual, día habitual del mes, meses en los que falta.
2. Estas son nuestras fechas de pago de impuestos del periodo, sacadas del calendario oficial: [PEGA FECHAS E IMPUESTOS]. Comprueba que cada una está en la hoja Partidas.
3. Señala las partidas que parezcan duplicadas (mismo concepto e importe en menos de 7 días) y las que tengan un signo que no cuadra con su categoría.
No cambies el libro. Propón filas; yo añado las que me parezcan bien.
```

## Prompt 3 · Explica las semanas justas

```text
La hoja Prevision del libro adjunto marca algunas semanas como JUSTO (por debajo de nuestro saldo mínimo de [IMPORTE]) o NEGATIVO.
Para cada una de esas semanas:
1. Di cuáles son los tres pagos más grandes y de qué cobros depende, con su certeza.
2. Haz una lista de las palancas que tengo, solo con lo que hay en la hoja Partidas: pagos Posibles o discrecionales que podría mover, clientes a los que podría reclamar el cobro, la póliza de crédito. Para cada palanca, di cuántas semanas se mueve y qué filas cambiaría.
3. Dime qué pasa si [CLIENTE] paga [4] semanas más tarde de la fecha de la hoja: qué semanas pasan a JUSTO o NEGATIVO.
Usa solo las cifras del libro y escribe cada suma. No me recomiendes qué palanca usar; yo cambio las fechas en la hoja Partidas y las fórmulas recalculan.
```

## Prompt 4 · Avanza una semana y escribe la nota

```text
La previsión de la semana pasada está en el libro adjunto (semana 1) y los movimientos bancarios reales de esa semana, en el extracto adjunto.
1. Compara previsión y real por categoría en esa semana. Haz una lista de las diferencias de más de [IMPORTE] y su causa más probable: calendario (se ha movido a otra semana), importe, o no estaba previsto.
2. Dime qué filas de Partidas actualizo o borro y qué filas nuevas añado para la nueva semana 13.
3. Escribe una nota para el director financiero, de 120 palabras como máximo: saldo final real, la semana más baja de la nueva previsión y su saldo, semanas por debajo del mínimo, los dos riesgos más grandes y qué estamos haciendo. Sin adjetivos ni frases tranquilizadoras. Si algo es incierto, dilo.
```

# Conciliación bancaria en Excel: 4 prompts para ChatGPT, Claude o Copilot

Plantilla de Agents Finance, de uso y adaptación libres. Sustituye el texto entre [CORCHETES]. Úsalos con el libro `plantilla-conciliacion-bancaria.es.xlsx`.

## 1. Pasar exportaciones desordenadas al formato de la plantilla (solo si lo necesitas).

```text
Estoy preparando la conciliación bancaria de [MES AÑO]. Te adjunto dos exportaciones: el extracto del banco y los movimientos de la cuenta 572 de nuestro programa contable.
Reescribe cada una como una tabla con exactamente estas columnas:
- Extracto: Fecha (DD/MM/AAAA) | Concepto | Importe
- Contabilidad: Fecha (DD/MM/AAAA) | Referencia | Concepto | Importe
Usa una sola columna Importe con signo: positivo = entrada de dinero, negativo = salida. Si la exportación trae columnas separadas de cargo y abono, conviértelas y dime qué columna has tratado como salida.
No elimines, agrupes, ordenes ni reescribas ninguna fila. Quita solo cabeceras, saltos de página y líneas de saldo, y enumera todas las líneas que hayas quitado.
Al final dame, para cada tabla, el número de filas y la suma de la columna Importe, para que pueda compararlos con los ficheros originales.
```

## 2. Proponer una clasificación para cada línea pendiente.

```text
Te adjunto mi libro de conciliación bancaria de [MES AÑO]. En las hojas Banco y Libro, la columna Cruce la ha rellenado una fórmula que empareja líneas por importe. Trabaja solo con las líneas marcadas como Pendiente.
Para cada línea Pendiente propón UNA clasificación de esta lista y explica el motivo en una frase:
- Desfase temporal: está en contabilidad y llegará al banco el mes siguiente (cobro en tránsito, pago aún no cargado).
- Contabilizar: está en el banco y falta en contabilidad (comisiones, intereses, cuotas de préstamo, recibos devueltos).
- Error de registro: contabilizado con un importe equivocado; emparéjalo con la línea del banco con la que debería casar y muestra la diferencia.
- Duplicado: la misma operación registrada dos veces en contabilidad (misma referencia, mismo importe).
- Preguntar: con los datos no se puede saber.
Usa solo lo que hay en el fichero: fechas, referencias, conceptos e importes. Si el motivo depende de algo que no está en el fichero, elige Preguntar y di qué necesitarías.
Devuélveme una tabla: hoja, fila, fecha, concepto, importe, clasificación propuesta, motivo. Después, los totales por clasificación con las sumas escritas.
```

## 3. Redactar los asientos propuestos y el estado de conciliación.

```text
He escrito las clasificaciones en el libro y la hoja Conciliacion muestra una diferencia de [0,00].
1. Para cada línea clasificada como Contabilizar, Error de registro o Duplicado, redacta un asiento propuesto con fecha [31/12/2026]: cuentas del PGC, debe, haber y un concepto de una línea. Comprueba que el debe y el haber cuadran. Si el reparto de un importe no está en el fichero (por ejemplo, capital e intereses de una cuota de préstamo), escribe REPARTO SEGÚN [DOCUMENTO] en lugar de suponerlo. Marca todo como PROPUESTA - NO CONTABILIZADO.
2. Muestra el efecto neto de los asientos en el saldo de la 572, con la suma escrita, y confirma que saldo contable final + efecto neto = saldo bancario ajustado.
3. Redacta el estado de conciliación en dos bloques: lado banco (saldo según extracto, cobros en tránsito, pagos pendientes de cargo, saldo ajustado) y lado contabilidad (saldo según contabilidad, cada asiento propuesto, saldo ajustado).
```

## 4. Escribir la nota para quien revisa.

```text
Escribe una nota de conciliación para la persona que la revisa y la firma, en lenguaje llano y con un máximo de 150 palabras: cuenta y mes, saldos finales, saldo ajustado, las partidas en tránsito con la fecha en que deberían aparecer en el banco, los asientos propuestos y su total, y cada partida que siga marcada como Preguntar con su importe.
Sin adjetivos ni frases tranquilizadoras. Si algo está abierto, di que está abierto.
```

Guía: https://agentsfinance.io/es/entradas/plantilla-conciliacion-bancaria-excel-gratis-chatgpt-claude-copilot/

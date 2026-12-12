# Conciliación con proveedores en Excel: 4 prompts para ChatGPT, Claude o Copilot

Plantilla de Agents Finance, de uso y adaptación libres. Sustituye el texto entre [CORCHETES]. Úsalos con el libro `plantilla-conciliacion-proveedores.es.xlsx`. Revisa cada respuesta antes de usarla.

## 1. Pasar a filas un extracto en PDF.

```text
Te adjunto en PDF el extracto de cuenta de nuestro proveedor [PROVEEDOR] de [PERIODO].
Conviértelo en una tabla con exactamente estas columnas: Fecha (DD/MM/AAAA) | N.º documento | Tipo | Importe
Criterio de signo: facturas y demás cargos en positivo, abonos y pagos en negativo (Importe = lo que hace la línea con el saldo que le debemos).
Copia cada número de documento tal como aparece impreso, con letras, guiones y ceros a la izquierda. No juntes, ordenes, redondees ni saltes líneas. Quita solo cabeceras de página, totales y el saldo anterior, y dime qué has quitado.
Al final dame: el número de líneas, la suma de la columna Importe y los saldos inicial y final impresos en el extracto. Comprueba que inicial + suma = final. Si no cuadra, dilo y no ajustes nada.
```

## 2. Proponer una clasificación para cada diferencia.

```text
Te adjunto mi libro de conciliación con el proveedor [PROVEEDOR], [PERIODO]. En las hojas Extracto y Mayor, las columnas Estado y Efecto son fórmulas que cruzan las líneas por número de documento. Trabaja solo con las líneas cuyo Efecto no sea cero.
Para cada una propón UNA clasificación y el motivo en una frase:
- Contabilizar: documento real que falta en nuestro mayor (una factura o un abono que no hemos registrado).
- Corregir nuestro: nuestro mayor está mal (importe distinto del documento del proveedor, o el mismo documento registrado dos veces).
- En tránsito: lo tenemos registrado y el proveedor todavía no (un pago enviado cerca de la fecha del extracto, una devolución de mercancía).
- Reclamar al proveedor: la línea del proveedor parece errónea, o es un cargo que no hemos aceptado.
Si no puedes saberlo con las fechas, números de documento, tipos e importes del fichero, escribe «No lo sé» y di qué documento lo resolvería. No des por hecho que un documento existe.
Devuelve una tabla: hoja, fila, n.º documento, importe, efecto, clasificación propuesta, motivo, documento que revisar. Después, el efecto total por clasificación, con las sumas escritas.
```

## 3. Un solo correo de consulta, no cinco.

```text
Con las líneas clasificadas como Reclamar al proveedor y En tránsito del libro adjunto, redacta UN solo correo para [CONTACTO DEL PROVEEDOR] sobre su extracto con fecha [FECHA].
Estructura: una línea con los dos saldos (el suyo y el nuestro) y la diferencia; una lista numerada de los puntos abiertos, cada uno con número de documento, fecha, importe y lo que necesitamos (una copia, un abono, en qué se basa un cargo); una línea breve con la fecha y la referencia de cada pago en tránsito.
Educado y concreto, sin culpas, 180 palabras como máximo. Escribe [COMPROBAR] donde falte un dato en el fichero. No envíes nada: lo revisaré y lo enviaré yo.
```

## 4. Asientos propuestos y nota para quien aprueba los pagos.

```text
El libro ya muestra el estado Acordado.
1. Para cada línea clasificada como Contabilizar o Corregir nuestro, propón el asiento en nuestra contabilidad: fecha, cuenta del proveedor (400), la otra cuenta, debe, haber y una descripción de una línea. Si la cuenta de gasto o el desglose del IVA no están en el fichero, escribe CUENTA SEGÚN [FACTURA] en lugar de suponerla. Marca todo como PROPUESTA - NO CONTABILIZADO.
2. Escribe una nota de 120 palabras como máximo para quien aprueba los pagos: los dos saldos finales, el saldo acordado, los asientos propuestos y su total, los pagos en tránsito y cada punto que sigue reclamado al proveedor, con su importe. Di con claridad que lo reclamado no se paga hasta que el proveedor conteste.
```

Guía: https://agentsfinance.io/es/entradas/plantilla-conciliacion-proveedores-excel-chatgpt-claude-copilot/

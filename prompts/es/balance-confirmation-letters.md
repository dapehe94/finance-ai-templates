# Circularización de saldos para el auditor: cinco prompts

Plantilla de Agents Finance, de uso libre. Texto original de este directorio; no es texto de las fuentes citadas.
Entrada: https://agentsfinance.io/es/entradas/prompts-carta-circularizacion-saldos-chatgpt-claude-copilot/

Usa los cinco prompts en un mismo chat, con la antigüedad de saldos adjunta. Sustituye lo que va entre [CORCHETES]. El auditor elige los clientes, envía las cartas y recibe las respuestas; la empresa firma la autorización; el asistente rellena y suma. No dejes que envíe, reclame ni contabilice nada.

## 1. Rellena la selección y cuádrala con la contabilidad.

```text
Te adjunto la antigüedad de saldos de clientes a [FECHA DE CIERRE]: una fila por factura pendiente, con código de cliente, cliente, correo de facturación, fecha del último cambio del correo, factura, fecha, vencimiento, importe y «seleccionado_por_auditor» (S/N). Importes en [MONEDA].
1. Suma todas las filas y compara el total con el saldo contable de clientes, [SALDO 430]. Escribe la suma. Si no coincide, para y dímelo.
2. Para cada cliente marcado con S, da una fila: código | cliente | saldo a [FECHA DE CIERRE] | número de facturas pendientes | números e importes de las facturas. Muestra cómo suma cada saldo.
3. Da el total de los saldos seleccionados y qué porcentaje es del saldo contable.
4. Señala lo raro: saldos acreedores, facturas con fecha posterior a [FECHA DE CIERRE], correos vacíos.
No añadas, quites ni cambies ningún cliente. La lista la ha elegido el auditor.
```

## 2. Redacta la carta como combinación de correspondencia.

```text
Redacta una carta de circularización con nuestro membrete para que yo la revise y la firme. Si el auditor nos ha dado un modelo, síguelo al pie de la letra: [PEGA EL MODELO O ESCRIBE «NINGUNO»].
La carta debe:
- Decir que nuestros auditores, [FIRMA DE AUDITORÍA], están auditando nuestras cuentas a [FECHA DE CIERRE] y que autorizamos y pedimos al cliente que les responda directamente a ellos.
- Mostrar el saldo que tenemos y las facturas pendientes, y pedir al cliente que lo confirme o indique su saldo y el motivo de cualquier diferencia.
- Dar solo los datos de respuesta del auditor: [DATOS DE RESPUESTA DEL AUDITOR]. Ninguna dirección nuestra.
- Tener menos de 200 palabras, tono claro y cordial, con espacio para la firma y la fecha del cliente.
Usa campos de combinación entre «comillas angulares»: «Cliente», «Saldo», «Facturas». Después dame la tabla de datos para Word con exactamente esas columnas, una fila por cliente seleccionado, a partir de la tabla anterior.
```

## 3. Señala direcciones para el auditor.

```text
Revisa el correo de facturación de cada cliente seleccionado. Señálalo si: se cambió en los 90 días anteriores a [FECHA DE CIERRE]; usa un dominio de correo gratuito cuando el nombre del cliente sugiere un dominio de empresa; o está vacío.
Devuelve: código | correo | fecha del último cambio | motivo del aviso | qué podemos dar al auditor para respaldarlo (contrato, correspondencia anterior, web).
No corrijas ningún correo. El auditor decide qué direcciones usa.
```

## 4. Explica las respuestas en disconformidad.

```text
El auditor nos ha pasado estas respuestas para que las expliquemos: [PEGA LAS RESPUESTAS]. Nuestros saldos están en la tabla anterior.
Para cada cliente:
1. Escribe nuestro saldo, el suyo y la diferencia (el suyo menos el nuestro).
2. Pon a la diferencia una etiqueta: CONFORME, COBRO EN TRÁNSITO (pagó antes del cierre y lo recibimos después), DISPUTA (retiene un importe y dice por qué), CORTE DE OPERACIONES (mercancía o servicio alrededor del cierre que una parte registró en el otro ejercicio), ERROR DE REGISTRO o DESCONOCIDA.
3. Indica el documento que lo prueba (extracto bancario, albarán, factura rectificativa, correo) y quién de nuestro equipo debe buscarlo.
Después suma las diferencias y escribe la suma. No propongas asientos ni decidas si algo es una incorrección; eso lo decidimos nosotros con el auditor.
```

## 5. Nota de situación y documentos para los que no responden.

```text
Con las tablas anteriores, prepara:
1. Respuestas recibidas, en número y en importe de los saldos seleccionados, con las sumas escritas.
2. Para cada cliente que no ha respondido: su saldo y los documentos que tenemos y que el auditor puede pedir (cobros posteriores a [FECHA DE CIERRE] de esas facturas, albaranes, ventas próximas al cierre). No digas si bastan; lo decide el auditor.
3. Disconformidades aún abiertas, con responsable y fecha objetivo.
4. Lo que pueda requerir un asiento antes de cerrar, marcado como A COMENTAR CON EL AUDITOR.
5. Una nota para [CFO] de menos de 120 palabras.
```

## Ejemplo (inventado)

- saldos-clientes-ejemplo.es.csv: ocho clientes, cuenta 430 de 61.240,00; seis seleccionados por el auditor, 53.390,00.
- respuestas-ejemplo.es.csv: cinco respuestas, tres disconformidades que suman -2.130,00; C04 no responde.

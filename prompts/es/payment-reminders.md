# Prompts de recordatorio de pago para ChatGPT, Claude o Copilot

Plantilla de Agents Finance (agentsfinance.io), de uso y adaptación libres. Redactada por Agents Finance, no por ningún proveedor.
Fichero de apoyo: antiguedad-saldos-ejemplo.es.csv (datos de ejemplo inventados, a 4 de diciembre de 2026).
Guía: https://agentsfinance.io/es/entradas/prompt-recordatorios-de-pago-chatgpt-claude-antiguedad-de-saldos/

Revisa cada respuesta y cada correo antes de enviar nada. Usa un plan de empresa o de trabajo, sigue la política
de tu empresa sobre datos de clientes y sustituye cada {{MARCADOR}}:

- FECHA: fecha «a» del listado. IDIOMA: idioma de los correos.
- DATOS_DE_PAGO: enlace de pago o cuenta bancaria. FECHA_LIMITE: fecha en la que pides el pago.
- FIRMA: nombre, cargo y empresa. SIGUIENTE_PASO: el único siguiente paso que habéis decidido para los últimos avisos
  (por ejemplo «una llamada de nuestra directora financiera» o «pausar los pedidos nuevos»).
- CONDICIONES_EXTRA: intereses, costes o cualquier otra cosa que hayáis decidido mencionar, o «ninguna».
- RESPUESTA: la respuesta del cliente, sin datos bancarios. DATOS_FACTURA: factura, importe, vencimiento y notas.
- TOTALES_SEMANA_ANTERIOR: los totales por tramo de la semana pasada, o «no disponibles».

## Prompt 1. Revisa la antigüedad de saldos antes de reclamar a nadie

```text
Estás ayudando a un equipo de cuentas a cobrar. Te adjunto nuestro listado de antigüedad de saldos de clientes a {{FECHA}}.
Todavía no redactes ningún correo.

1. Recalcula los días vencidos a partir del vencimiento y de {{FECHA}}. Enumera las filas en las que tu cifra no coincida con el fichero.
2. Da el saldo pendiente total, el importe aún no vencido y el vencido en estos tramos: 1-30, 31-60, 61-90 y más de 90 días.
3. Enumera por separado, con el motivo sacado de la columna de notas:
   - facturas discutidas,
   - facturas con promesa de pago y su fecha,
   - abonos o cobros que no están aplicados a ninguna factura,
   - cobros que quizá ya han llegado,
   - clientes marcados como que necesitan la aprobación de alguien antes de contactar.
4. Usa solo los datos del fichero. Si falta una columna o una nota no está clara, dilo en vez de suponer.

Salida: una tabla con los totales por tramo y después las listas anteriores. Termina con «Revisar antes de reclamar: ...» y las filas que una persona debe mirar primero.
```

## Prompt 2. Prepara la lista de reclamaciones de la semana

```text
Con el mismo fichero y las comprobaciones que acabas de hacer, prepara la lista de reclamaciones de esta semana.

Reglas:
- Deja fuera las facturas no vencidas, las discutidas, las que tienen una promesa de pago cuya fecha aún no ha pasado, los cobros que quizá ya han llegado y los clientes que necesitan aprobación previa.
- Compensa cualquier abono sin aplicar con las facturas abiertas del mismo cliente y muestra el importe neto.
- Agrupa las facturas por cliente para que cada cliente reciba un solo mensaje, no uno por factura.
- Tono según la factura más antigua del grupo: 1-30 días cordial, 31-60 días firme, más de 60 días último aviso.
- Ordena por tono (primero los últimos avisos) y después por importe, de mayor a menor.

Salida: una tabla con cliente, contacto, facturas, importe neto, días vencidos de la más antigua, tono y una línea de contexto sacada de las notas. Después, las partidas excluidas, cada una con su motivo.
```

## Prompt 3. Redacta los correos de recordatorio

```text
Redacta un correo por cliente de la lista de reclamaciones, en {{IDIOMA}}.

En cada correo:
- Asunto con los números de factura.
- Saludo con el nombre del contacto que figura en el fichero.
- Las facturas, importes y vencimientos exactamente como en el fichero, y el importe neto si se aplica un abono.
- Cómo pagar: {{DATOS_DE_PAGO}}.
- Una sola petición clara: el pago antes del {{FECHA_LIMITE}}, o una respuesta con la fecha de pago o el motivo si algo no está bien.
- Firma: {{FIRMA}}.

Tono: los cordiales dan por hecho un despiste y no pasan de 100 palabras. Los firmes dicen que la factura está vencida y piden una fecha de pago, en menos de 140 palabras. Los últimos avisos son formales y objetivos, en menos de 160 palabras, y solo anuncian este siguiente paso: {{SIGUIENTE_PASO}}.

No menciones intereses de demora, costes de cobro, agencias de recobro ni acciones legales salvo que los añada aquí: {{CONDICIONES_EXTRA}}. No inventes hechos, fechas ni compromisos que no estén en el fichero.
```

## Prompt 4. Contesta la respuesta del cliente

```text
Un cliente ha contestado a un recordatorio de pago. Abajo tienes su respuesta y los datos de la factura.

Respuesta: {{RESPUESTA}}
Datos de la factura: {{DATOS_FACTURA}}

1. Clasifica la respuesta: dice que ya pagó, discute la factura, pide más plazo o un calendario de pagos, pide una copia de la factura u otra.
2. Redacta una respuesta breve y cordial que pida solo lo necesario para cerrar el asunto (si dice que ya pagó: fecha, importe y la referencia que usó).
3. Escribe una nota para nuestro equipo: qué comprobar en la contabilidad o en el banco, quién decide y qué anotar en la columna de notas.

No aceptes calendarios de pago, descuentos ni abonos. Escribe «REQUIERE DECISIÓN» donde tenga que decidir una persona.
```

## Prompt 5. Resumen semanal de cobros para dirección

```text
A partir del listado de antigüedad y de la lista de reclamaciones, escribe un resumen para la dirección financiera en menos de 200 palabras:
- Total vencido y variación por tramo frente a la semana pasada: {{TOTALES_SEMANA_ANTERIOR}}.
- Los cinco mayores saldos vencidos, con su estado (reclamado, con promesa, discutido, pendiente de aprobación).
- Cobros que podemos esperar razonablemente en los próximos 14 días: solo promesas con fecha y cobros ya recibidos pero sin casar, uno por uno.
- Discusiones y decisiones pendientes, con el responsable si las notas lo nombran.

Usa solo los datos facilitados. Marca como estimación cualquier estimación.
```

## Copilot en Outlook (versión corta)

```text
Escribe un recordatorio de pago firme pero cordial para {{CONTACTO}}, de {{CLIENTE}}, por las facturas {{FACTURAS}}, por un total de {{IMPORTE}}, con vencimiento {{VENCIMIENTOS}}. Pídele que pague antes del {{FECHA_LIMITE}} mediante {{DATOS_DE_PAGO}} o que conteste con una fecha de pago. Menos de 140 palabras. No menciones intereses, costes ni acciones legales.
```

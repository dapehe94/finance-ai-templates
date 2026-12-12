# Revisar una factura de proveedor antes de pagarla: cinco prompts para ChatGPT, Claude o Copilot

Plantilla de Agents Finance (agentsfinance.io), de libre uso y adaptación. Redactada por Agents Finance, no por ningún proveedor.
Ficheros de acompañamiento: facturas-a-revisar.es.md, pedidos-compra.es.csv, facturas-pagadas.es.csv, maestro-proveedores.es.csv (datos inventados) y checklist.es.csv.
Guía: https://agentsfinance.io/es/entradas/prompts-revisar-factura-proveedor-antes-de-pagar-chatgpt-claude-copilot/

El asistente lee y suma; una persona aprueba, llama a los proveedores a teléfonos que ya constan en la ficha y paga.
Usa un plan de empresa o de trabajo, sigue la política de datos de tu empresa y no pegues nunca el IBAN completo.

Sustituye cada {{MARCADOR}}:

- DATOS_OBLIGATORIOS: los datos que exige la normativa (en España, artículo 6 del Reglamento de facturación: número y serie, fecha, nombre y NIF del emisor, domicilios, descripción, tipo y cuota, entre otros).
- TIPOS_IMPUESTO: por ejemplo IVA 21 % o, en Canarias, IGIC 7 %. TOLERANCIA: diferencia de redondeo aceptada, por ejemplo 0,02 €.
- DIAS: cuántos días de diferencia cuentan como posible duplicado con el mismo proveedor y total (empieza con 7).
- IDIOMA y FIRMA: idioma de los correos de consulta y quién los firma.

## Prompt 1. Pasa cada factura a una tabla, sin juzgarla

```text
Ayudas a un equipo de cuentas a pagar a revisar facturas de proveedor antes de pagarlas. Te adjunto las facturas que hay que revisar (PDF, imagen o texto pegado).
Todavía no decidas nada sobre el pago.

1. Para cada factura, haz una tabla con: nombre y NIF del emisor, nombre y NIF de nuestra empresa, número de factura, fecha de expedición, número de pedido, cada línea (concepto, cantidad, precio unitario, importe), base imponible, tipo de IVA o IGIC, cuota, total, los cuatro últimos dígitos de cualquier cuenta bancaria que aparezca y el correo del remitente si figura.
2. Copia cada cifra tal como está impresa. No corrijas nada en este paso.
3. Si falta un dato, escribe FALTA. Si no lo lees con claridad, escribe ILEGIBLE y explica por qué. Nunca rellenes un hueco con un valor probable.
4. Termina con la lista de facturas a las que les falte alguno de estos datos: {{DATOS_OBLIGATORIOS}}.
```

## Prompt 2. Recalcúlala y enseña el cálculo antes del veredicto

```text
Ahora revisa las cuentas de cada factura. Enseña el cálculo antes de cualquier conclusión.

Para cada línea escribe: cantidad x precio unitario = tu resultado, después el importe impreso y después la diferencia.
Luego escribe: suma de tus líneas = base imponible; base x tipo = cuota, redondeada a 2 decimales; base + cuota = total. Pon cada cifra tuya junto a la impresa, con la diferencia.
Tipos de impuesto que esperamos en estas compras: {{TIPOS_IMPUESTO}}. Señala cualquier otro tipo.

Solo después del cálculo, da un veredicto por factura: «Cuentas correctas» o «Error de cálculo» con el importe de la diferencia. Ignora diferencias de redondeo de {{TOLERANCIA}} o menos.
Nunca digas que una factura es correcta si no está escrito cada paso del cálculo por encima del veredicto.
```

## Prompt 3. Crúzala con el pedido y con lo que ya has pagado

```text
Te adjunto dos ficheros más: nuestros pedidos de compra con las cantidades recibidas y las facturas de proveedor que ya hemos pagado en los últimos meses.

Para cada factura:
1. Busca su pedido. Compara la cantidad facturada con la pedida y la recibida, y el precio unitario facturado con el del pedido. Enseña cada comparación y la diferencia en euros, sin impuesto y con impuesto.
2. Busca en las pagadas el mismo proveedor y número de factura, o el mismo proveedor y el mismo total con fechas de factura separadas menos de {{DIAS}} días. Si encuentras alguna, enséñame esa fila.
3. No des por hecho que se pactó un cambio de precio. Si la factura no coincide con el pedido, márcala «Consultar al proveedor».

Resultado: una tabla con factura, pedido, control de cantidad, control de precio, control de duplicado e importe a pagar o a recuperar.
```

## Prompt 4. Busca cambios de cuenta y remitentes sospechosos

```text
Último control: los datos de pago y cómo han llegado las facturas. Te adjunto un extracto de nuestro maestro de proveedores con, para cada uno, el dominio de correo que usa normalmente, el teléfono que consta en la ficha y los cuatro últimos dígitos de la cuenta a la que pagamos.

Para cada factura, compara e informa:
- los cuatro últimos dígitos de la cuenta de la factura frente a los del maestro,
- el dominio del correo del remitente frente al habitual, carácter a carácter,
- cualquier petición de pagar con urgencia, usar una cuenta nueva o mantener el asunto en secreto,
- cualquier nombre de contacto, teléfono o dirección que no esté en el maestro.

No puedes verificar una cuenta bancaria y no debes decir que una es auténtica. Para cada factura con alguna diferencia, escribe «STOP: verificar por teléfono» y un guion breve de llamada para nuestro equipo que use solo el teléfono del maestro, pida al proveedor que lea la cuenta en la que espera cobrar y nunca le lea la nuestra.
```

## Prompt 5. Decide, suma y redacta las consultas

```text
Junta los cuatro controles en una tabla de decisión: factura, proveedor, total impreso, importe que aceptamos pagar, decisión (Lista para aprobar / Consultar al proveedor / STOP: verificar por teléfono / Duplicada: no pagar) y el motivo en una línea.
Añade tres totales: facturas recibidas, listas para aprobar y retenidas.

Después redacta un correo breve y cordial en {{IDIOMA}}, firmado por {{FIRMA}}, solo para las facturas marcadas «Consultar al proveedor»: pide una factura rectificativa o un abono e indica la diferencia exacta. Dirígelo al contacto de nuestro maestro de proveedores, no a quien envió la factura. No redactes nada para las facturas marcadas STOP o Duplicada.
Yo apruebo y envío todo.
```

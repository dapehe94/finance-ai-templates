# Prompts de Sage Copilot para equipos financieros (plantilla de Agents Finance, MIT-0)

Sin relación con Sage. Sustituye las {{VARIABLES}}. Nunca pegues contraseñas, datos bancarios completos ni datos
personales en un asistente. Contrasta cada cifra con el informe estándar indicado entre corchetes.

## 1. Finance Intelligence Agent (Sage Intacct): preguntas que puedes verificar

- «Lista mis proveedores con facturas vencidas a {{FECHA}}, con importe y días de retraso.» [Antigüedad de AP]
- «¿Qué cuentas de gasto superan el presupuesto en más de un {{PORCENTAJE}} % en {{PERIODO}} y en cuánto?» [Presupuesto frente a real]
- «Explica los tres mayores cambios del margen bruto entre {{PERIODO_1}} y {{PERIODO_2}}. Muestra las cuentas e importes de cada uno.» [Cuenta de resultados mensual]
- Tras cada respuesta: abre «View analysis» y «How Copilot worked this out» y anota qué objetos de datos ha usado.

## 2. Close Agent y análisis de desviaciones (Sage Intacct Close Automation)

- «¿Qué tareas de cierre de {{PERIODO}} están vencidas o bloqueadas y quién es el responsable?»
- «Para la cuenta {{CUENTA}}, lista los movimientos que explican la desviación frente al presupuesto, de mayor a menor.»
- Regla para el equipo: una explicación de desviación generada por IA es un borrador. El responsable de la cuenta la confirma, la corrige o escribe «sin explicar» antes de firmar el cierre.

## 3. Sage 50 / Sage Accounting / Sage Active: recordatorios e informes

- «¿Qué clientes deben a más de {{DIAS}} días? Ordénalos por importe.» [Antigüedad de clientes]
- «Redacta un recordatorio cordial para la factura {{NUMERO_FACTURA}}. No ofrezcas descuentos ni nuevos plazos.» Revísalo antes de enviarlo.
- «Analiza la cuenta de resultados de {{PERIODO}}: tres puntos fuertes, tres débiles y las cifras en que se basa cada uno.»

## 4. Prompt de revisión para cualquier asistente generalista (fuera de Sage)

Pega la salida de sage_agent_access_review.py (sin nombres de personas reales) y pide:

```text
Estás revisando el acceso de agentes de IA a nuestro sistema contable. Abajo están los hallazgos de la revisión mensual.
Para cada hallazgo HIGH o MEDIUM, propone un cambio en el rol del agente o en el rol del usuario que lo elimine
sin bloquear el trabajo que el usuario necesita hacer, e indica quién debe aprobar el cambio.
No sugieras dar a ningún agente permisos de escritura sobre proveedores, datos bancarios, pagos o asientos.

{{HALLAZGOS}}
```

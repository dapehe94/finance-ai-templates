# Prompts (plantilla de Agents Finance, MIT-0)

## Preguntas para probar en JAX durante la revisión semanal
Xero dice que JAX responde sobre facturas pendientes, clientes con retraso y pagos que vencen en un periodo.
Estas preguntas son una sugerencia nuestra; contrasta cada respuesta con la pantalla Reconciled o un informe estándar.
Las dejamos en inglés, como las pantallas de Xero que citamos; adáptalas si trabajas en otro idioma.

1. Which customer invoices changed to paid between {{START_DATE}} and {{END_DATE}}?
2. Which supplier bills changed to paid between {{START_DATE}} and {{END_DATE}}?
3. Which customers are overdue today, and by how much?
4. What payments are due in the next 14 days?

## Redactar la nota de revisión a partir del resultado del script (Claude, ChatGPT o similar)
Quita nombres, datos bancarios y cualquier dato personal del CSV antes de pegarlo.

```
Ayudas a un contable a documentar la revisión semanal de las líneas bancarias de Xero que JAX ha conciliado solo.
Abajo está review-sample.csv, generado por jax_review_sample.py para {{PERIODO}} en la cuenta {{CUENTA}}.
1. Agrupa las líneas por motivo (MUST / CHECK / SAMPLE) y di, para cada una, qué hay que mirar en Xero.
2. Señala cualquier línea con checked = no fechada el {{FECHA_BLOQUEO}} o antes.
3. Redacta una nota breve de firma: periodo, líneas revisadas, correcciones hechas ({{CORRECCIONES}}) y pendientes.
No inventes correcciones ni importes que no estén en los datos. Si algo no está claro, pregunta.

{{PEGAR_CSV}}
```

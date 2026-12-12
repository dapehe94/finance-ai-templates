# Agentes financieros de Oracle Fusion: prompts de resultados y plantilla de procedimiento

Plantilla de Agents Finance (MIT-0) basada en la documentación 26D de Oracle sobre Ledger Agentic Application,
Payables Period Close Workspace y Cash Processing Agent. No es texto de Oracle. Sustituye cada {{VARIABLE}}.
No pegues datos personales ni credenciales en un prompt. Revisa cada resultado antes de actuar.
Los agentes de Oracle entienden mejor el inglés en algunas funciones (en 26B, Ledger solo conversaba en inglés):
si tu entorno no responde bien en español, usa la versión inglesa de estos prompts.

## 1. Ledger Agentic Application: variaciones del periodo (análisis, sin correcciones)

```text
Resultado: explica los movimientos materiales de {{LIBRO}} entre {{PERIODO_ANTERIOR}} y {{PERIODO_ACTUAL}}.
Alcance: cuentas de balance y de resultados de {{RANGO_CUENTAS}}, entidades legales {{ENTIDADES}}.
Materialidad: explica cada cuenta cuyo movimiento supere {{IMPORTE_UMBRAL}} {{MONEDA}} o el {{PCT_UMBRAL}} % del saldo anterior, lo que sea menor.
Para cada cuenta:
1. Da el movimiento, los asientos que lo explican (nombre, origen, categoría, quién lo preparó y quién lo aprobó) y qué parte del movimiento explican.
2. Separa los asientos de subledger de los manuales. Señala los manuales contabilizados en los últimos {{DIAS}} días del periodo.
3. Da la causa raíz en una frase, usando solo asientos contabilizados y evidencias del subledger.
4. Marca «sin explicar» si menos del {{COBERTURA}} % del movimiento tiene evidencia. No supongas.
No crees, cambies ni anules ningún asiento. Prepara un paquete de evidencias ordenado por movimiento absoluto.
Sigue el formato del procedimiento adjunto.
```

## 2. Ledger Agentic Application: excepciones contables (retener para revisión)

```text
Resultado: lista todas las excepciones contables que bloquean el cierre de {{LIBRO}} en {{PERIODO_ACTUAL}}.
Agrúpalas por tipo (tipo de cambio que falta, valor de segmento inactivo, otras).
Para cada grupo da el número, el importe afectado, la partida más antigua y los orígenes de asiento.
En los tipos de cambio que faltan, muestra el tipo que aplicarías y su fuente, pero no lo apliques.
En los segmentos inactivos, muestra el valor activo al que apunta la política, pero no lo apliques.
Clasifica cada grupo como «apto para corrección automática según la política subida» o «necesita revisión del contable» e indica qué regla de la política usaste.
No hagas correcciones en esta ejecución.
```

## 3. Payables Period Close Workspace: situación del cierre (Ask Oracle)

```text
Para el libro {{LIBRO}} y el periodo {{PERIODO_ACTUAL}}: ¿qué impide cerrar Payables?
Lista los grupos de excepciones según su efecto en el cierre, con número e importe:
facturas sin contabilizar, facturas retenidas por motivo, facturas sin validar, pagos sin contabilizar y cualquier otra cosa del alcance.
Para los {{N}} primeros grupos, da la siguiente acción, quién la tiene según nuestro procedimiento y la evidencia.
```

## 4. Cash Processing Agent: revisión de la conciliación bancaria

```text
Muestra las líneas de extracto sin conciliar de más de {{DIAS}} días de la cuenta {{CUENTA_BANCARIA}}.
Para cada regla de casación sugerida, lista las líneas y movimientos que casaría, los campos de referencia que usa y la tolerancia.
No apruebes la conciliación automática. Aprobaré las reglas una a una después de revisarlas.
```

## 5. Plantilla de procedimiento (SOP) para adjuntar a los resultados de Ledger

```markdown
# Procedimiento: {{PROCESO}} en {{LIBRO}}

Responsable: {{ROL}} | Aprobador: {{ROL}} | Versión: {{VERSION}} | En vigor: {{FECHA}}

## Objetivo
Qué debe producir el resultado y para quién (p. ej., comentario de variaciones para la revisión de cierre del controller).

## Alcance
Libros, entidades legales, rangos de cuentas, periodos. Fuera de alcance: {{EXCLUSIONES}}.

## Materialidad y umbrales
- Explicar movimientos de más de {{IMPORTE_UMBRAL}} o del {{PCT_UMBRAL}} %.
- Cobertura de evidencias exigida: {{COBERTURA}} % de cada movimiento.

## Reglas de evidencia
- Usar solo asientos contabilizados y transacciones del subledger. Citar nombres de asiento y de lote.
- No deducir una causa sin una transacción que la respalde. Escribir «sin explicar».

## Derechos de decisión
- El agente puede: consultar, analizar, redactar explicaciones y proponer correcciones.
- El agente no puede: contabilizar, anular ni cambiar asientos salvo que la política de excepciones
  marque la excepción como apta Y {{ROL}} haya activado por escrito la corrección automática.
- Escalar a {{ROL}} cuando: {{REGLAS_ESCALADO}}.

## Formato de salida
Tabla: cuenta | movimiento | causas | causa raíz | cobertura % | estado. Después, el paquete de evidencias.

## Revisión
{{ROL}} revisa cada resultado antes de usarlo en el cierre. Anota la revisión en la hoja de revisión mensual.
```

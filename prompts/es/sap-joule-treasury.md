# Prompts para un piloto de tesorería con SAP Joule

Plantillas de Agents Finance (MIT-0). No es documentación de SAP: lo que responda Joule depende de tu edición,
versión, agentes activados y autorizaciones del usuario. Sustituye las {{VARIABLES}}.

## 1. Posición de caja de la mañana (en Joule, gestor de caja)
```text
Muéstrame la posición de caja de hoy de las sociedades {{SOCIEDADES}} en {{MONEDA}}.
Para cada cuenta bancaria indica saldo de apertura, cobros previstos, pagos previstos, saldo de cierre
previsto y la fecha del último extracto. Pon primero las cuentas por debajo de su saldo mínimo. No propongas
traspasos con cuentas cuyo último extracto tenga más de {{N}} día(s) hábil(es); lístalas aparte.
```

## 2. Pedir propuestas con límites explícitos (en Joule)
```text
Propón traspasos bancarios para devolver todas las cuentas de {{SOCIEDADES}} a su saldo mínimo.
Reglas: solo misma moneda, ningún traspaso por encima de {{MONEDA}} {{TOPE}}, nunca uses las cuentas
{{CUENTAS_EXCLUIDAS}}, entre sociedades solo {{ORIGEN}} -> {{DESTINO}}. En cada propuesta indica origen,
destino, importe, fecha valor, la regla de la política que aplicas y el saldo de cierre previsto de ambas
cuentas tras el traspaso. No ejecutes nada.
```

## 3. Cuestionar una propuesta (en Joule, antes de aceptarla)
```text
Sobre la propuesta {{ID_PROPUESTA}}: ¿qué flujos previstos has usado para la cuenta de origen, de qué
documentos o remesas salen y qué pasa con su saldo si el mayor cobro previsto llega un día tarde? ¿Hay otra
cuenta de origen que mantenga todas las cuentas por encima de su mínimo?
```

## 4. Revisión diaria en sombra (en un asistente de IA aprobado, con una exportación anonimizada)
```text
Eres revisor de controles de tesorería. Adjunto las posiciones de hoy (CSV), las propuestas de traspaso del
agente (CSV) y nuestra política (JSON). No recalcules tú los saldos: usa el fichero de resultado de
joule_cash_transfer_check.py. Resume en una tabla: propuestas BLOQUEADAS y motivo, propuestas que necesitan
segundo aprobador, cuentas aún por debajo del mínimo, caja ociosa por encima del máximo y avisos de
concentración bancaria. Después, enumera tres preguntas que el gestor de caja debe hacer antes de liberar
ningún pago. Lenguaje claro, sin cifras nuevas.
```

## 5. Nota de cierre mensual (en un asistente de IA aprobado)
```text
Con el registro en sombra del mes (CSV) redacta una nota de una página para el tesorero: número de propuestas,
aceptadas sin cambios, editadas, rechazadas y bloqueadas, los tres motivos de bloqueo más frecuentes, cualquier
regla de la política que haya provocado ediciones repetidas, AI Units consumidas frente a la estimación y una
recomendación: mantener el alcance, ampliarlo o pausar. Cita solo las cifras del registro.
```

# Prompts — auditoría de accesos de Odoo (plantilla de Agents Finance, MIT-0)

Quita los logins y los correos del informe antes de pegarlo (sustitúyelos por USUARIO-1, USUARIO-2…).
Revisa cada respuesta: la IA no ve tu Odoo, solo el texto que le das.

## 1. Del informe al plan de acción
```text
Eres el controller financiero de {{EMPRESA}}, que lleva la contabilidad en Odoo {{VERSION}}.
Abajo tienes el resultado de una auditoría de accesos de solo lectura (gravedad, control, sujeto,
hallazgo, corrección).
1. Agrupa los hallazgos en: corregir hoy (todos los HIGH), corregir esta semana (MEDIUM) y vigilar (INFO).
2. Para cada línea, escribe la acción exacta, quién debe hacerla (administrador de Odoo, responsable
   financiero, gestoría externa) y cómo comprobaremos que está hecha (qué debe mostrar la próxima auditoría).
3. Di claramente si podemos conectar ya el agente de IA «{{USUARIO_AGENTE}}»: solo si hay 0 HIGH.
No inventes menús ni funciones de Odoo que no estén en la columna «Fix» del informe.

INFORME:
{{PEGA_EL_INFORME_SIN_LOGINS}}
```

## 2. Solicitud de acceso para el agente de IA (la aprueba una persona)
```text
Redacta una solicitud de acceso de una página para un agente de IA que se conectará a nuestro Odoo
mediante {{MCP_O_API}}. Usa solo estos datos:
- Finalidad: {{QUE_HARA_EL_AGENTE}} (p. ej., responder preguntas sobre cobros vencidos)
- Usuario de Odoo: uno propio, permisos: {{PERMISOS}} (p. ej., Facturación o contabilidad de solo lectura)
- Clave: {{TIPO_DE_CLAVE}} (p. ej., clave de API de solo lectura en Odoo 20), caducidad {{DIAS}} días, responsable {{RESPONSABLE}}
- Lo que nunca debe hacer: validar asientos, registrar pagos, cambiar impuestos, cuentas o fechas de bloqueo
- Revisión: informe de auditoría mensual adjunto, clave renovada por {{RESPONSABLE}}
Termina con un recuadro de aprobación: nombre de quien aprueba, fecha y fecha de fin del acceso.
```

## 3. Nota mensual de revisión de accesos
```text
Compara estos dos informes de auditoría de accesos (el del mes pasado y el de este mes) y escribe una
nota breve para el expediente: qué se ha corregido, qué es nuevo, qué sigue abierto y quién es
responsable de cada punto abierto. Mantén las etiquetas de gravedad. Solo el texto del informe; no supongas.

MES PASADO:
{{INFORME_1}}

ESTE MES:
{{INFORME_2}}
```

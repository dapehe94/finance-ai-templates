# Prompts para un piloto de ChatGPT for Accounting

Plantillas de Agents Finance (MIT-0). No son documentación de OpenAI: lo que devuelve ChatGPT depende de tu plan, la
configuración del workspace, los conectores instalados y los permisos del usuario con el que te conectaste.
Sustituye las {{VARIABLES}}. Los nombres de columna del CSV van en inglés porque los lee el script.

## 1. Facturas y tiques en CSV, sin crear nada (plugin Accounting)
```text
Sociedad: {{SOCIEDAD}}. Periodo: {{PERIODO}}. Usa solo las facturas y tiques de {{ORIGEN}} (carpeta o etiqueta de correo).
Usa el plan de cuentas de {{PLAN_CUENTAS}} y estas reglas de imputación: {{REGLAS}}.
No crees, modifiques ni envíes nada en ninguna aplicación conectada.
Devuelve una fila CSV por documento con exactamente estas columnas:
proposal_id,company,doc_type,counterparty,doc_number,doc_date,account,net,tax_rate,tax,gross,source_ref,prepared_by,approved_by,status_in_app,write_route,chatgpt_flag
prepared_by = chatgpt, approved_by vacío, status_in_app vacío, write_route = {{VIA}}.
En chatgpt_flag explica por qué una línea no está clara (falta el número, importe ilegible, tipo de IVA o IGIC
dudoso, posible duplicado). No adivines nunca una cuenta ni un tipo impositivo: márcalo.
```

## 2. Conciliación bancaria con la prueba de cada lado
```text
Concilia {{EXTRACTO}} con el mayor de la cuenta {{CUENTA}} de {{SOCIEDAD}}, {{PERIODO}}.
Dame tres tablas separadas: casaciones propuestas, posibles duplicados y partidas sin casar (movimientos que faltan,
diferencias de comisiones o de divisa). En cada fila muestra la fila de origen y el importe de cada lado. No
contabilices nada. Termina con la diferencia entre el saldo final del banco y el del mayor, y qué la explica.
```

## 3. Informe de cierre con tu plantilla
```text
Usa mi plantilla {{PLANTILLA}} para {{SOCIEDAD}}. Periodo actual {{PERIODO}}, comparación {{PERIODO_ANTERIOR}}.
Mantén mi formato. Explica cada variación superior a {{IMPORTANCIA}} y, en cada explicación, cita el papel de trabajo
o informe y la cifra de la que sale. Marca como «sin soporte» cualquier cifra que no puedas atar a un registro.
```

## 4. Antes de reintentar
```text
La última petición para crear {{TIPO_DOC}} {{NUM_DOC}} de {{TERCERO}} no se confirmó. No lo intentes otra vez.
Busca en {{APP}} documentos de {{TERCERO}} con fecha {{FECHA}} e importe {{IMPORTE}} y dime si ya existe uno, con su
ID y su estado.
```

## 5. Al cambiar de cliente (asesorías y gestorías)
```text
Antes de nada: dime qué sociedad y qué cuenta conectada estás usando ahora y los tres últimos documentos que ves en
ella. Para si no es {{SOCIEDAD}}.
```

## 6. Revisión mensual del piloto
```text
Con review-log.csv, cuenta las propuestas aceptadas, editadas y rechazadas, los motivos de las ediciones y los códigos
BLOCK del filtro. ¿Qué cambio de regla o de prompt habría evitado las tres ediciones más frecuentes? No cambies nada.
```

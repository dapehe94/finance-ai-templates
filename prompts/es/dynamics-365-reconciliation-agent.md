# Prompts de revisión para un piloto de agente de conciliación (plantilla de Agents Finance, MIT-0)

Úsalos en el asistente de IA que ya tenga aprobado tu empresa (Microsoft 365 Copilot, Claude, ChatGPT...).
Pega solo las salidas CSV de `recon_shadow_check.py` (sin datos bancarios ni personales).
El asistente redacta; decide una persona. Nada de esto contabiliza en el ERP.

## 1. Nota semanal de excepciones

```text
Ayudas a un controller a revisar el piloto de un agente que concilia auxiliares con el libro mayor.
Adjuntos: summary.json, flags.csv y shadow-exceptions.csv de recon_shadow_check.py para {{SOCIEDAD}}, semana {{SEMANA}}.
Reglas:
- Usa solo las cifras de los ficheros. Si algo no está, escribe «no está en los datos».
- No propongas asientos. No digas que una excepción está resuelta si el registro no lo dice.
Escribe, en este orden:
1. Tres líneas: excepciones de la comprobación en sombra por tipo, avisos por gravedad y tasa de acuerdo con el agente por tipo.
2. Una tabla con cada aviso HIGH: asiento, área, importe, qué dice la política y quién debe actuar.
3. Una tabla con los avisos MEDIUM agrupados por código.
4. Dos preguntas que el controller debería hacer al equipo esta semana.
```

## 2. Causas de las excepciones que se repiten

```text
Este es shadow-exceptions.csv de las últimas {{N}} semanas para {{SOCIEDAD}}.
Agrupa las excepciones por área, cuenta contable y tipo, y lista los grupos que se repiten en más de una semana.
Para cada grupo repetido, da hasta tres posibles causas de configuración que revisar en Dynamics 365 Finance
(por ejemplo: perfil de contabilización cambiado, cuenta contable que admite asientos manuales, contabilidad aún no transferida al libro mayor)
y di qué dato confirmaría o descartaría cada una. Marca cada causa como hipótesis.
```

## 3. Nota de firma del cierre

```text
Con la hoja Firma mensual y flags.csv de {{PERIODO}}, redacta una nota de firma de 150 palabras como máximo para {{ROL_REVISOR}}:
excepciones abiertas al cierre por módulo, total aceptado sin cambios, avisos HIGH aún abiertos y quién los tiene.
Termina con la línea: «Preparado a partir del registro del piloto; revisado y firmado por una persona».
```

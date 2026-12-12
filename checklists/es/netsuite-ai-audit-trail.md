# AI Connector de NetSuite: checklist del registro de auditoría (plantilla de Agents Finance)

Basada en la documentación de Oracle NetSuite consultada el 3 de diciembre de 2026. Marca cada punto primero en un sandbox.

## Una vez, al configurar
- [ ] Lista todos los registros de integración con el ámbito NetSuite AI Connector Service (Setup > Integration > Manage Integrations). Desactiva los que no reconozcas.
- [ ] Redacta el fichero de política: quién puede usar el conector, con qué rol y qué clientes de IA están permitidos.
- [ ] Deja el rol Administrator fuera de MCP. Da a cada usuario con IA un rol propio.
- [ ] Employee Center: solo si hace falta, pon a Full los permisos MCP Server Connection, Log in using OAuth 2.0 Access Tokens y REST Web Services en un rol Employee Center personalizado (los tres vienen en None).
- [ ] En un sandbox, haz un cambio con cada herramienta que vayas a permitir y abre las System Notes del registro: comprueba que AI Used muestra el cliente. Anota las herramientas cuyo cambio deja AI Used vacío.
- [ ] Copia las cadenas exactas de cliente en allowed_client_patterns.
- [ ] Fija el día de captura. Producción conserva 21 días del Execution Log; el sandbox, 7.

## Cada semana
- [ ] Captura Execution Log > AI Connector Service (MCP) de cada registro de integración y guárdala como exec-log-AAAA-MM-DD.csv.
- [ ] Exporta las filas de System Notes de la semana (registros que tocan los agentes), con la columna AI Used.
- [ ] Ejecuta netsuite_ai_audit.py y archiva el informe con la captura.
- [ ] Por cada HIGH: localiza al aprobador o revierte el cambio y abre una incidencia.
- [ ] Por cada MEDIUM: escribe una línea de explicación en el informe.
- [ ] Firma y fecha el informe.

## Cada mes, antes del cierre
- [ ] Comprueba que no hay más de 20 días entre dos capturas (producción).
- [ ] Revisa los permisos de rol de cada usuario con IA y compáralos con la política.
- [ ] Quita los usuarios y registros de integración que ya no hagan falta.

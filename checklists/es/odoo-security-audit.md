# Checklist de accesos de Odoo antes de conectar un agente de IA o un servidor MCP

Plantilla de Agents Finance (MIT-0) basada en la documentación de Odoo (2FA, API externa, seguridad del
despliegue) y en el código de Odoo 19 y 20 que probamos el 1 de diciembre de 2026. Marca cada línea
primero en una copia de la base de datos y después en producción.

## A. Inicios de sesión (la lección de Buda: bastó una contraseña adivinada)
- [ ] Ajustes > Permisos > **Forzar la autenticación de dos factores** activado (en inglés, «Enforce two-factor authentication»). «Todos los usuarios» si los usuarios del portal ven facturas o datos personales.
- [ ] Todo usuario con permisos contables (Facturación, Contabilidad completa, Administrador de contabilidad) usa una **app de autenticación**, no solo el código por correo.
- [ ] Los colaboradores externos (gestoría, asesor, partner de implantación) tienen usuario propio con nombre, **permisos mínimos**, app de autenticación y **fecha de fin** en tu registro de accesos.
- [ ] Se **archivan** los usuarios que se fueron o que llevan 90 días sin entrar.
- [ ] Ningún administrador usa el login `admin`; hay como mucho dos administradores con nombre y nadie trabaja a diario con ellos.
- [ ] El parámetro del sistema `base.login_cooldown_after` no vale 0 (por defecto 5 fallos y `base.login_cooldown_duration` 60 s).
- [ ] En Odoo propio: el bloqueo cuenta por IP y por proceso del servidor, así que añade **fail2ban o límite de peticiones en el proxy** sobre las líneas «Login failed» del registro, `list_db = False`, una contraseña maestra fuerte y `proxy_mode` detrás de HTTPS.

## B. El usuario del agente
- [ ] Un **usuario interno propio** para el agente (p. ej. `agente-ia@tuempresa`), nunca la cuenta de una persona y nunca un administrador.
- [ ] Permisos de la fase 1: **Facturación o contabilidad de solo lectura**. Nada de Administrador de contabilidad (puede cambiar cuentas, impuestos, diarios y fechas de bloqueo) ni de permisos de Ajustes.
- [ ] Con la 2FA exigida, Odoo solo acepta **claves de API** (no la contraseña) en las llamadas a la API externa de ese usuario: compruébalo.
- [ ] Con el MCP integrado de Odoo 20: OAuth para usuarios internos o una clave de API con el **ámbito MCP**; herramientas de solo lectura hasta que la lectura haya demostrado su utilidad.

## C. Claves de API
- [ ] Cada clave tiene una **descripción** que dice quién la usa y para qué, y una **fecha de caducidad**. Sin claves persistentes (los administradores todavía pueden crearlas).
- [ ] Las claves del agente caducan en **30 días o menos**; la renovación es una tarea con responsable en el calendario.
- [ ] Las claves se guardan en un gestor de secretos o en una variable de entorno, nunca en un prompt, un chat, una hoja de cálculo ni un repositorio Git.
- [ ] Las claves de administrador solo se usan para scripts de administración como la auditoría, con caducidad de **1 día**, y se borran después.

## D. Antes de arrancar y cada mes
- [ ] Ejecuta `odoo_agent_access_audit.py` con una clave de administrador de 1 día. Solo se arranca con **0 HIGH**.
- [ ] Guarda el informe (Markdown y CSV) como evidencia de la revisión mensual de accesos.
- [ ] Vuelve a ejecutarlo tras cualquier cambio de permisos, colaborador externo nuevo o integración nueva.
- [ ] Si una clave o contraseña ha podido filtrarse: borra la clave, cambia la contraseña y revisa los logs del servidor y los registros que modificó ese usuario.

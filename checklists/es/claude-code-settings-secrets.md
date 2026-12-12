# Claude Code y credenciales de finanzas: checklist de limpieza y prevención

Plantilla de Agents Finance basada en la documentación de Claude Code (ficheros de configuración,
permisos, changelog 2.1.323) y en los estudios de Apiiro, GitGuardian y Sysdig (noviembre de 2026).
Licencia MIT-0. Marca cada línea y guarda la lista completa con la evidencia del cierre.

## A. Averiguar (15 minutos por portátil)
- [ ] Actualiza Claude Code (`claude update`) y anota la versión: desde la 2.1.323 las aprobaciones que parecen contener un secreto duran solo la sesión.
- [ ] Ejecuta `python3 claude_settings_secret_audit.py ~/code` (o la carpeta con tus scripts de finanzas) y guarda el informe .md.
- [ ] Abre `/permissions` en cada proyecto con hallazgos y lee cada regla allow: ¿hay un token, contraseña, clave de API, `VAR=valor` o `usuario:clave@`?
- [ ] Apunta a qué sistema pertenece cada valor: ERP (Xero, QuickBooks, NetSuite, Odoo, Holded, Sage), banco o pagos (Stripe, API bancaria), base de datos, n8n/Make, API de IA.

## B. Contener (el mismo día)
- [ ] Rota cada credencial encontrada, en el proveedor, antes de borrar nada. Borrar el fichero o reescribir el historial de git no llega a los forks, a otros clones ni a las imágenes ya publicadas.
- [ ] Para cada credencial rotada, revisa el registro de actividad del proveedor desde la fecha del primer commit (inicios de sesión fallidos, apps nuevas, exportaciones, pagos).
- [ ] Borra las reglas que contenían secretos (`/permissions` o editando el fichero).
- [ ] `git rm --cached .claude/settings.local.json` si git lo sigue, y haz commit.
- [ ] Si construiste una imagen Docker desde la carpeta, reconstrúyela con el nuevo `.dockerignore` y borra las etiquetas antiguas del registro.

## C. Prevenir (una vez por repositorio)
- [ ] Añade `**/.claude/settings.local.json` al `.gitignore` del propio repositorio (no solo al global de tu portátil).
- [ ] Añade `.claude/`, `CLAUDE.md`, `.mcp.json` y `.env*` al `.dockerignore`.
- [ ] Sube un `.claude/settings.json` compartido con reglas deny para `.env`, `secrets/` y las exportaciones bancarias, y `ask` para `curl`, `psql` y `WebFetch` (ver settings.shared.example.json). Recuerda: primero deny, luego ask, luego allow; una regla `ask` gana a una `allow` más concreta.
- [ ] Guarda los tokens del ERP y del banco en variables de entorno o en un gestor de secretos y escribe `$XERO_ACCESS_TOKEN`, nunca el valor, para que la regla aprobada guarde el nombre.
- [ ] No pegues nunca cadenas de conexión ni claves de API en CLAUDE.md.
- [ ] Activa el escaneo de secretos / push protection de tu servidor git.
- [ ] Repite la auditoría antes de cada push de un repositorio de finanzas y antes de construir cada imagen.

## D. Sí / no
- [ ] La auditoría da 0 HIGH (usa `--history-rotated` solo cuando hayas terminado la sección B).
- [ ] El responsable de cada integración con el ERP o el banco ha confirmado la rotación por escrito.

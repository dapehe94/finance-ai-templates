# Prompts: auditar y limpiar los permisos de Claude Code sin exponer los secretos

Plantillas de Agents Finance, licencia MIT-0. Ejecútalas dentro de Claude Code en el proyecto afectado.
Piden al agente que trabaje solo con los NOMBRES de las reglas y valores enmascarados. Revisa cada cambio que proponga.

## 1. Inventario de aprobaciones guardadas (solo lectura)
```
Lee .claude/settings.local.json y .claude/settings.json. No muestres ningún token, contraseña,
clave ni cadena de conexión: sustituye cada secreto literal por [OCULTO-<4 primeros caracteres>].
Haz una tabla con una fila por regla de permisos: fichero, allow/ask/deny, la regla con los
secretos ocultos, a qué sistema llama (ERP, banco, pasarela de pago, base de datos, otro) y si
contiene un secreto literal (sí/no). Después enumera las reglas más amplias que un solo comando,
como Bash(curl *). No modifiques ningún fichero.
```

## 2. Reescribir las reglas con variables de entorno
```
Para cada regla del inventario que contenga un secreto literal, propón una sustituta que use una
variable de entorno (por ejemplo $XERO_ACCESS_TOKEN, $STRIPE_API_KEY, $HOLDED_API_KEY,
$PGPASSWORD) y se limite al endpoint o script exacto. Muestra la regla antigua oculta y la nueva
una al lado de la otra. No escribas el fichero hasta que responda «aplicar».
Cuando responda «aplicar», edita .claude/settings.local.json y muestra `git status` y
`git check-ignore -v .claude/settings.local.json`.
```

## 3. Nota de rotación para el responsable de finanzas
```
Con el informe claude_settings_audit.md (los valores ya están enmascarados), redacta una nota
breve para el controller: qué sistemas están afectados, qué credencial hay que rotar en cada
proveedor, qué registro de actividad revisar y desde qué fecha (primer commit que tocó el
fichero) y quién debe confirmarlo. Una tabla, sin secretos y sin especular sobre usos indebidos.
```

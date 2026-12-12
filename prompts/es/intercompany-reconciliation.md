# Conciliación intercompañía: cinco prompts

Plantilla de Agents Finance, de uso libre. Sustituye los [CORCHETES] por tus datos. Úsalos por orden, en el mismo chat, con el CSV adjunto.

## Prompt 1 · Revisa los datos antes de cruzar

```text
Te adjunto un CSV con las partidas intercompañía de dos sociedades de nuestro grupo a [FECHA DE CIERRE]: [SOCIEDAD A] (lo que le debe [SOCIEDAD B]) y [SOCIEDAD B] (lo que debe a [SOCIEDAD A]). Importes en [MONEDA]; los pagos van en negativo.
Antes de cruzar nada:
1. Dime cuántas líneas tiene cada sociedad y su total, con la suma escrita.
2. Compara cada total con estos saldos contables: [SOCIEDAD A] [SALDO A], [SOCIEDAD B] [SALDO B]. Si un total no coincide, para y avísame.
3. Enumera las líneas sin fecha, referencia o importe, y las fechadas después de [FECHA DE CIERRE].
No cruces, corrijas ni borres nada todavía.
```

## Prompt 2 · Cruza línea a línea

```text
Ahora cruza las partidas de las dos sociedades. Aplica estas reglas por orden:
1. Misma referencia y mismo importe: CUADRA.
2. Misma referencia e importe distinto: DIFERENCIA DE IMPORTE. Muestra los dos importes y la diferencia.
3. Sin línea con esa referencia en la otra sociedad: SOLO UN LADO. Di qué sociedad la tiene.
4. No emparejes nunca dos líneas solo porque los importes se parezcan.
Devuelve una tabla: referencia | concepto | importe [SOCIEDAD A] | importe [SOCIEDAD B] | diferencia | estado.
Después comprueba tu trabajo: las diferencias deben sumar el total de [SOCIEDAD A] menos el total de [SOCIEDAD B]. Escribe esa suma. Si no coincide, dilo; no ajustes ninguna cifra para que cuadre.
```

## Prompt 3 · Pon nombre a cada diferencia

```text
Para cada línea que no CUADRA, da la causa más probable con solo estas etiquetas:
- DESFASE TEMPORAL: una sociedad la registra este periodo y la otra el siguiente (mercancía o facturas en tránsito).
- COBRO EN TRÁNSITO: un pago que una sociedad ha registrado y la otra aún no ha recibido.
- ERROR DE IMPORTE: misma operación, importe distinto (busca errores de tecleo, como cifras cambiadas de orden).
- FALTA EL ASIENTO: un cargo que solo ha registrado un lado, sin nada en tránsito.
- TIPO DE CAMBIO: mismo importe en la moneda original, distinto tras convertirlo.
- DUPLICADO: la misma operación dos veces en un lado.
Para cada una escribe: quién debe corregirla ([SOCIEDAD A], [SOCIEDAD B] o nadie, porque se resuelve el mes siguiente), el documento que lo demuestra y una pregunta para el contable de la otra sociedad. Si no estás seguro, escribe DUDA y por qué. No propongas asientos.
```

## Prompt 4 · Redacta la confirmación de saldos

```text
Redacta un correo breve de mi parte al contable de [SOCIEDAD B] para cerrar el saldo intercompañía a [FECHA DE CIERRE]. Incluye nuestro saldo, el suyo, la diferencia y una tabla con cada partida abierta: qué creemos que ha pasado y qué necesitamos de ellos (un documento o un asiento). Pide respuesta antes del [FECHA]. Tono neutro, sin culpas, como mucho 150 palabras más la tabla. Usa solo las cifras de las tablas anteriores.
```

## Prompt 5 · Propón los asientos y la eliminación

```text
Confirmado por las dos partes: [PEGA LO QUE HA CONFIRMADO CADA SOCIEDAD]. Prepara lo siguiente, marcado PROPUESTA - NO CONTABILIZADO:
1. Los asientos de corrección de cada sociedad: fecha, cuentas, debe y haber. Usa solo estos nombres de cuenta: [PEGA TUS CUENTAS INTERCOMPAÑÍA]. Si necesitas otra cuenta, escribe ¿CUENTA? en vez de inventarla.
2. El saldo de cada sociedad después de esos asientos, con la suma escrita. Deben ser iguales; si no lo son, para y enseña la diferencia.
3. La eliminación de consolidación del saldo acordado.
4. Una nota para quien revisa, como mucho 100 palabras: diferencia inicial, partidas resueltas, partidas abiertas y su responsable.
```

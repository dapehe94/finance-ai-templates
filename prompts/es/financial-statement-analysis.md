# Análisis de estados financieros: seis prompts

Plantilla de Agents Finance, de uso libre. Sustituye los [CORCHETES] por tus datos. Úsalos por orden, en el mismo chat, con el balance y la cuenta de resultados adjuntos. Comprueba cada cifra antes de usarla.

## Prompt 1 · Revisa las cifras antes de ningún ratio

```text
Te adjunto el balance y la cuenta de resultados de [EMPRESA] de [AÑO 1] y [AÑO 2], en [MONEDA Y UNIDADES]. Antes de analizar nada:
1. Muestra las cifras tal como las has leído, una columna por año.
2. Comprueba que el total activo es igual al patrimonio neto más el pasivo en cada año, y que los ingresos menos todas las líneas de gasto dan el resultado del ejercicio. Escribe cada suma.
3. Indica qué partida de las que necesitaré para los ratios habituales falta y márcala como FALTA.
No estimes las cifras que falten y no calcules todavía ningún ratio.
```

## Prompt 2 · Mira qué se ha movido y qué ha crecido más que las ventas

```text
Con las cifras ya revisadas, prepara dos tablas:
1. Cada partida con su variación de [AÑO 1] a [AÑO 2], en importe y en %.
2. Cada línea de la cuenta de resultados en % del importe neto de la cifra de negocios, en los dos años.
Después enumera, con palabras sencillas, las partidas que han crecido más que las ventas y las del balance que han variado más de un [UMBRAL] %. Usa solo las cifras de arriba.
```

## Prompt 3 · Calcula los ratios con la fórmula a la vista

```text
Calcula estos ratios para los dos años, con exactamente estas definiciones:
- Liquidez = activo corriente / pasivo corriente
- Prueba ácida = (activo corriente - existencias) / pasivo corriente
- Fondo de maniobra = activo corriente - pasivo corriente
- Endeudamiento = (deuda bancaria a largo + a corto plazo) / patrimonio neto
- Deuda financiera neta / EBITDA = (deuda bancaria - tesorería) / EBITDA, donde EBITDA = resultado del ejercicio + impuesto sobre beneficios + gastos financieros + amortización
- Cobertura de intereses = (EBITDA - amortización) / gastos financieros
- Margen bruto %, margen EBITDA % y margen neto %, todos sobre el importe neto de la cifra de negocios
- ROE = resultado del ejercicio / patrimonio neto al cierre; ROA = resultado del ejercicio / total activo
- Días de cobro = clientes / ventas x 365; días de existencias = existencias / coste de las ventas x 365; días de pago = proveedores / coste de las ventas x 365
Para cada ratio muestra la fórmula, las cifras que has usado y el resultado (2 decimales; los días, en números enteros). Si falta un dato, sáltate ese ratio y dilo. No compares con medias del sector salvo que yo te las dé.
```

## Prompt 4 · Cuenta la historia separando hechos de suposiciones

```text
Usando solo las tablas y los ratios de arriba, explica en un máximo de 8 puntos qué ha pasado entre [AÑO 1] y [AÑO 2]: rentabilidad, circulante, tesorería y deuda, y cómo se relacionan.
Divide cada punto en HECHO (lo que muestran las cifras, con la cifra) y POSIBLE CAUSA (marcada como HIPÓTESIS). Para cada hipótesis, di qué documento o qué persona la confirmaría.
Contexto que puedes usar: [LO QUE SABES DEL AÑO, O «ninguno»].
```

## Prompt 5 · Prepara las preguntas que haría un banco o un auditor

```text
Actúa como analista de riesgos de un banco que financia a [EMPRESA] y escribe las 10 preguntas que harías después de leer estos estados y ratios, ordenadas por importancia. Para cada una: la cifra o el ratio que la motiva y el documento que la respondería. No respondas las preguntas y no des una opinión sobre el crédito.
```

## Prompt 6 · Redacta la nota de una página para dirección

```text
Redacta una nota para [DESTINATARIOS] de 250 palabras como máximo, con el rótulo BORRADOR - CIFRAS PENDIENTES DE COMPROBAR, que incluya: tres hechos principales con sus cifras, los dos riesgos que ves y tres acciones a valorar, cada una con un responsable que pondré yo. Usa solo cifras que aparezcan en las tablas de arriba; si necesitas otra, escribe [¿CIFRA?] en lugar de estimarla.
```

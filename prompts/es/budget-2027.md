# Tu presupuesto 2027 en Excel con ChatGPT, Claude o Copilot: cinco prompts

Plantilla de Agents Finance (https://agentsfinance.io/es/entradas/tutorial-presupuesto-anual-2027-excel-chatgpt-claude-copilot/). De uso y adaptación libres.
Úsala con el fichero de ejemplo real-2026-ejemplo.es.csv (datos inventados) o con tu propio real de enero a noviembre.
El asistente prepara el borrador; el equipo financiero decide las hipótesis y revisa cada cifra.

## Hipótesis de ejemplo para el paso 2 (inventadas)

- Ventas: +6 % sobre cada mes de 2026, con la misma estacionalidad.
- Coste de ventas: el mismo % sobre ventas que en 2026.
- Personal: la nómina de noviembre de 2026 +3 % desde enero, y una contratación desde abril con un coste total de 3.200 al mes.
- Alquiler: +2,5 % desde enero (cláusula de actualización del contrato).
- Software e informática: sin cambios.
- Marketing: 1.200 al mes y la feria de octubre con 4.500.
- Viajes: igual que en 2026.
- Servicios profesionales y otros gastos generales: +2,5 %.

## Prompt 1 · Cierra 2026 sobre el papel

```text
Me estás ayudando a preparar el presupuesto del año que viene. Te adjunto el real mensual de enero a noviembre de 2026, una fila por partida de la cuenta de resultados, con una columna de notas.
Todavía no prepares el presupuesto.

1. Añade una estimación de diciembre de 2026 para cada partida: la media de septiembre, octubre y noviembre, sin contar los importes que la columna de notas describe como puntuales o anuales.
2. Da el cierre estimado de 2026 por partida (real de enero a noviembre más la estimación de diciembre) y el EBITDA (ventas menos todos los gastos).
3. Añade una columna «2026 normalizado» que quite solo los importes que las notas llaman puntuales, con su EBITDA.
4. Calcula el coste de ventas como % de las ventas de 2026.
5. Usa solo los datos del fichero. Si una nota no está clara, pregúntame en lugar de suponer.

Resultado: una tabla (partida, estimación de diciembre, cierre 2026 estimado, 2026 normalizado) y, después, la lista de cada ajuste que hayas hecho y por qué.
```

## Prompt 2 · Pon las hipótesis por escrito

```text
Estas son las hipótesis que hemos acordado para 2027, con mis palabras:
{{TUS_NOTAS}}

Conviértelas en una tabla de hipótesis con estas columnas: partida, regla, valor, mes de inicio, origen (quién lo acordó).
- Usa solo lo que he escrito. No añadas crecimientos, inflación ni contrataciones que no haya mencionado.
- Si una partida no tiene hipótesis, escribe «mantener 2026 normalizado» y ponla en «Partidas por confirmar».
- Termina con hasta cinco preguntas sobre lo que no esté claro o se contradiga.
```

## Prompt 3 · Monta el presupuesto de 2027 con fórmulas

```text
Prepara el presupuesto de 2027 por meses (de enero a diciembre) para cada partida, a partir del 2026 normalizado del paso 1 y de la tabla de hipótesis del paso 2.
- Pon las hipótesis en una hoja llamada Hipotesis y el presupuesto en una hoja llamada Presupuesto_2027.
- Cada celda del presupuesto debe ser una fórmula que apunte a las hipótesis o a las cifras de 2026. Ningún número tecleado en el presupuesto.
- Añade una fila de EBITDA y una columna de total anual.
- Añade una hoja Controles: los doce meses suman el total en cada partida y el EBITDA es igual a ventas menos gastos.
Dame el libro como fichero .xlsx descargable y escribe en el chat el total anual de cada partida.
```

## Prompt 4 · Revisa el presupuesto

```text
Revisa el presupuesto de 2027 antes de que lo vea nadie.
1. Compara cada partida de 2027 con el cierre estimado de 2026 y con el 2026 normalizado, en importe y en %.
2. Señala cada partida que se mueva más de un {{UMBRAL}} % frente al 2026 normalizado y da el motivo según la tabla de hipótesis. Si un cambio no se explica por las hipótesis, escribe «sin explicar».
3. Confirma que todos los controles de la hoja Controles cuadran.
4. Indica las tres hipótesis que más mueven el EBITDA.
No cambies el presupuesto. Solo informa.
```

## Prompt 5 · Una página para dirección

```text
Escribe un resumen de una página del presupuesto de 2027 para {{DESTINATARIO}}.
- Primero tres cifras: ventas de 2027, EBITDA de 2027 y su variación frente al 2026 normalizado.
- Las hipótesis principales, una línea cada una, tal y como están en la tabla de hipótesis.
- Qué pasa con el EBITDA si las ventas crecen un {{CRECIMIENTO_ALTERNATIVO}} % en lugar del previsto, sin cambiar el resto de hipótesis.
- Hasta cinco preguntas para los responsables de cada área, una por partida que necesite su opinión.
Lenguaje llano, sin jerga, menos de 300 palabras. No redondees más allá del euro y no añadas datos que no estén en el libro.
```

Resultado esperado con el fichero de ejemplo: presupuesto-2027-esperado.es.csv

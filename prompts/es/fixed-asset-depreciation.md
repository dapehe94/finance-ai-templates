# Cuadro de amortización del inmovilizado: cuatro prompts

Plantilla de Agents Finance, de uso y adaptación libres. Úsalos con el libro plantilla-cuadro-amortizacion.es.xlsx. Sustituye todo lo que va [entre corchetes].

## Prompt 1

```text
Estoy actualizando el registro de inmovilizado de [AÑO]. Te adjunto [las facturas de compra / el mayor de las cuentas de inmovilizado] con las altas del año.
Para cada elemento dame una fila con exactamente estas columnas: ID (en blanco) | Descripción | Clase | Puesta en funcionamiento | Coste | Valor residual | Vida útil (meses) | Fecha de baja | Precio de venta en la baja | Amort. acumulada 31/12/[AÑO ANTERIOR].
Reglas:
- Coste = precio sin IVA o IGIC deducible, más transporte e instalación de la misma factura. Enseña el cálculo de cada coste.
- Puesta en funcionamiento = fecha en que se empezó a usar, no la de la factura. Si los documentos no la indican, escribe PREGUNTAR.
- Clase y vida útil: usa solo esta tabla de nuestra política: [PEGA CLASES Y VIDAS EN MESES]. Si un elemento no encaja, escribe PREGUNTAR.
- No decidas si algo es inmovilizado o gasto. Si está por debajo de [UMBRAL DE ACTIVACIÓN] o parece una reparación, ponlo aparte en «Por decidir», con el motivo.
Termina con el número de filas y el coste total, para compararlos con la contabilidad.
```

## Prompt 2

```text
Te adjunto el registro de inmovilizado y el cuadro de amortización de [AÑO]. Las fórmulas calculan todas las cifras: no recalcules ni cambies ningún número. Revisa la hoja Registro y enumera, con el número de fila:
1. Datos que faltan o imposibles: coste, fecha o vida útil en blanco; valor residual mayor que el coste; puesta en funcionamiento posterior al 31/12/[AÑO]; baja anterior a la puesta en funcionamiento.
2. Vidas útiles que no cumplen esta política: [PEGA LA TABLA].
3. Filas cuya Comprobación inicial dice REVISAR, y la causa más probable (amortización acumulada inicial, fecha o vida útil mal).
4. Elementos totalmente amortizados que siguen en uso y bajas sin precio de venta.
5. Lo que parezca el mismo elemento dos veces (misma descripción, coste y fecha).
Devuelve una tabla: fila, ID, problema, qué comprobar y quién debe confirmarlo. Si en un apartado no hay nada, escribe «ninguno».
```

## Prompt 3

```text
En la hoja Movimientos el cuadre dice DIFERENCIA. El coste cuadra. La amortización acumulada es [8.965,00] en contabilidad y [9.065,00] en el cuadro: diferencia de [-100,00].
Usando solo la hoja Cuadro [AÑO], enumera las combinaciones de elemento y mes cuya cuota suma exactamente la diferencia, empezando por los meses más recientes y con la suma escrita. Para cada una, dime qué buscar en el mayor para confirmarla: un asiento que falta, uno duplicado o uno en la cuenta equivocada.
No propongas un asiento de ajuste hasta que yo confirme la causa.
```

## Prompt 4

```text
Causa confirmada: [no se contabilizó la amortización de diciembre de A-007]. Redacta, marcado como PROPUESTA - NO CONTABILIZADO:
1. El asiento que falta, con fecha [31/12/AÑO]: cuentas, debe, haber y una línea de concepto.
2. Si aún no está en contabilidad, el asiento de cada baja del Registro: da de baja coste y amortización acumulada, registra el cobro y el beneficio o la pérdida de la hoja Movimientos. Comprueba que debe y haber cuadran y enseña las sumas.
3. Una nota para quien revisa, de 120 palabras como máximo: dotación del año, altas, bajas, valor neto contable a 31/12, resultado de la baja y lo que siga en PREGUNTAR o «Por decidir».
Usa solo estas cuentas: [PEGA TUS CUENTAS, p. ej. 217, 218, 2817, 2818, 681, 671, 771]. Si necesitas una que no está, escribe ¿CUENTA? en lugar de inventarla.
```

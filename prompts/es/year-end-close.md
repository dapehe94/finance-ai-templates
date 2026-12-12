# Cierre del ejercicio: seis prompts para ChatGPT, Claude o Copilot

Plantilla de Agents Finance. Libre para usar y adaptar. Sustituye el texto entre [CORCHETES]. Usa un plan de empresa o de trabajo y quita los nombres que no necesites.

## 1. Convierte la checklist en un plan con fechas

```text
Ayúdame a planificar el cierre del ejercicio que termina el 31/12/2026.
Abajo tienes nuestra checklist y nuestras fechas clave: [FECHAS CLAVE, p. ej. última nómina 23/12, entrega a la asesoría 31/01/2027].
Conviértelas en un plan desde hoy hasta [FECHA LÍMITE DE CIERRE] en una tabla: tarea, responsable, fecha límite, evidencia que demuestra que está hecha, depende de.
Pon primero las tareas que deben hacerse antes del 31/12 o ese mismo día.
No te inventes responsables: escribe ¿RESPONSABLE? donde no te lo haya dado.
Al final, hazme hasta cinco preguntas sobre lo que hayas tenido que suponer.

[PEGA LA CHECKLIST]
```

## 2. Cuadra cada saldo con su soporte

```text
Te adjunto un extracto del balance a 31/12/2026. Para cada cuenta trae el saldo contable, el saldo del documento soporte (extracto, antigüedad de saldos, recuento, registro) y una descripción de ese documento. Los saldos acreedores van en negativo.
Para cada cuenta escribe: saldo contable, saldo soporte, diferencia = contable - soporte, con la resta a la vista.
Marca toda diferencia superior a [TOLERANCIA, p. ej. 1,00] como NO CUADRA.
Después, usando solo la descripción del soporte, di en una frase qué podría explicarla. Si la descripción no la explica, escribe SIN EXPLICAR: PREGUNTAR.
No propongas asientos todavía. Termina con el número de cuentas que cuadran y que no cuadran.
```

## 3. Prepara las preguntas de la revisión interanual

```text
Con el mismo fichero, compara cada saldo a 31/12/2026 con el de 31/12/2025 y muestra la variación en importe y en %, con el cálculo.
Señala cada cuenta cuya variación supere el [20] % Y los [5.000] €.
Para cada cuenta señalada, escribe las dos o tres preguntas que un revisor haría a quien la preparó.
No respondas a las preguntas ni adivines los motivos.
```

## 4. Propón los asientos de ajuste, y nada más

```text
Para cada cuenta marcada NO CUADRA que la descripción del soporte explique, propón un asiento de ajuste con fecha 31/12/2026: cuentas, debe, haber y el cálculo del importe (por ejemplo, los meses de seguro pagados por anticipado).
Comprueba que el debe y el haber de cada asiento suman lo mismo y dilo.
No propongas asiento para nada sin explicar, nada que exija criterio (deterioro de clientes, provisiones, saneamientos) ni nada con un dato que falte. Ponlo en DECISIONES PARA UNA PERSONA, con la información necesaria para decidir.
Marca todo como PROPUESTA - NO CONTABILIZADO.
```

## 5. Recomprueba después de los asientos

```text
Aplica solo los asientos propuestos a los saldos contables y muestra una tabla nueva: saldo antes, asiento, saldo después, soporte, diferencia nueva.
Dime qué cuentas siguen sin cuadrar y por qué, y el efecto total de los asientos en el resultado, con la suma a la vista.
```

## 6. Redacta la nota de estado del cierre

```text
Redacta una nota de estado del cierre para [el CFO / la gerencia] en lenguaje llano, de 250 palabras como máximo: qué está conciliado, los asientos propuestos y su efecto total en el resultado, las decisiones pendientes con importes y lo que falta, con responsables y fechas del plan.
Sin adjetivos ni frases tranquilizadoras: si algo está abierto, di que está abierto.
```


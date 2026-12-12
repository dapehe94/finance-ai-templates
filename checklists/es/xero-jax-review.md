# Conciliación automática de JAX en Xero: checklist (plantilla de Agents Finance, MIT-0)

## Antes de activarla (una vez)
- [ ] Comprueba que tu plan incluye la conciliación bancaria automática (planes Standard y superiores; Lite/Starter necesitan el complemento AI Automate; los nombres de plan cambian por país).
- [ ] Pruébala antes en la empresa de demostración de Xero.
- [ ] Ordena contactos y plan de cuentas; revisa las reglas bancarias (JAX las aplica).
- [ ] Acuerda la fecha de inicio con tu asesor o contable y apúntala (JAX solo revisa las líneas importadas desde ese día).
- [ ] Empieza por UNA cuenta bancaria: la más limpia y repetitiva. No uses todavía «Save for all accounts».
- [ ] Decide quién revisa y cada cuánto; copia policy.example.json y fija tus umbrales y cuentas sensibles.
- [ ] Actívala (suscriptor o administrador): Accounting > Bank accounts > cuenta > Reconcile > Auto-reconcile > Turn on Auto Bank Reconciliation > Save.

## Cada semana (15-30 minutos)
- [ ] Review reconciled > Filter: últimos 7 días, método = Prediction. Revisa todas (pasa el ratón por la etiqueta para ver el razonamiento de JAX).
- [ ] Filtra método = Match: confirma que cada pago que JAX aplicó a una factura emitida o recibida fue al documento correcto.
- [ ] Filtra por importe: todo lo que supere tu umbral.
- [ ] Revisa cuenta Y tipo de impuesto en las líneas Memory/Prediction; al cambiar la cuenta, Xero pone el impuesto por defecto de esa cuenta.
- [ ] Adjunta los justificantes que falten desde la columna de ficheros.
- [ ] Corrige como documenta Xero: editar cuenta/impuesto en línea, Remove & Redo si la transacción o la factura es incorrecta, Unreconcile si el pago es correcto pero la línea del banco no.
- [ ] Apunta lo revisado (review-log.csv) y ejecuta jax_review_sample.py.

## Cierre de mes
- [ ] Ejecuta el script con planned_lock_date = fin de mes; debe decir «OK to set the lock date».
- [ ] Compara antigüedad de cobros y pagos con el mes anterior: ¿facturas que aparecen pagadas sin esperarlo?
- [ ] IVA/IGIC/GST: revisa los tipos en las transacciones creadas por JAX antes de presentar.
- [ ] Solo entonces fija la fecha de bloqueo (después, Remove & Redo exige quitar el bloqueo).
- [ ] Firma: quién revisó, periodo, líneas revisadas y correcciones hechas.

## Desactívala en una cuenta si
- [ ] Los errores de Prediction o Memory se repiten tras corregirlos, o la cuenta lleva movimientos de socios, préstamos o entre empresas del grupo que no puedes muestrear con seguridad.

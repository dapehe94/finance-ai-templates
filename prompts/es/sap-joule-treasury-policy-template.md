# Política de tesorería para el posicionamiento de caja con IA (plantilla)

Plantilla de Agents Finance (MIT-0), no es un documento de SAP. SAP dice que el Cash Positioning Agent genera
propuestas de traspaso «según las políticas de tesorería subidas». SAP no publica el formato que espera: adapta
este texto al formato que acepte tu versión y guarda esta versión como documento maestro controlado.

Versión: {{VERSIÓN}} · Responsable: {{ROL_TESORERO}} · Aprobada el: {{FECHA}} · Próxima revisión: {{FECHA + 3 MESES}}

## 1. Alcance
- Sociedades incluidas: {{SOCIEDADES}}
- Cuentas bancarias incluidas: en el anexo A (ID de cuenta, banco, moneda, uso).
- Fuera de alcance, nunca origen ni destino: cuentas de impuestos, de nóminas, de garantías, caja pignorada o
  restringida y cuentas de sociedades en liquidación. {{OTRAS_EXCLUSIONES}}

## 2. Saldos por cuenta
- Saldo operativo mínimo: anexo A, columna «mínimo». Ninguna propuesta puede dejar la cuenta de origen por debajo.
- Saldo objetivo: anexo A, columna «objetivo». Lo que pase del «máximo» es caja ociosa que se concentra.
- Datos al día: no propongas traspasos con una cuenta cuyo último extracto tenga más de {{N}} día(s) hábil(es).
  Informa de la cuenta en su lugar.

## 3. Traspasos permitidos
- Solo en la misma moneda. El agente no propone conversiones de divisa.
- Dentro de una sociedad: permitidos entre cuentas incluidas.
- Entre sociedades: solo en estos sentidos, cubiertos por un préstamo intragrupo o un contrato de cash pooling:
  {{ORIGEN}} -> {{DESTINO}} (contrato {{REF}}), ...
- Fecha valor: hoy o posterior, respetando las horas de corte bancarias del anexo B.

## 4. Límites y aprobaciones
- Tope por traspaso: {{MONEDA}} {{IMPORTE}}. Por encima, ninguna propuesta: se escala a {{ROL}}.
- Segundo aprobador obligatorio por encima de: {{MONEDA}} {{IMPORTE}}.
- Quien acepta una propuesta no puede liberar el pago resultante. La liberación sigue el flujo actual de
  aprobación de traspasos y las firmas bancarias autorizadas, sin cambios.

## 5. Prioridades cuando falta caja
1. Cubrir nóminas e impuestos que venzan en {{N}} días.
2. Cubrir remesas de proveedores ya aprobadas.
3. Recuperar los saldos mínimos, empezando por el mayor déficit.
4. Solo después, concentrar la caja ociosa en la cuenta cabecera {{CUENTA}} o reducir pólizas dispuestas.

## 6. Concentración bancaria
- Ningún banco debe tener más del {{PCT}} % de la caja del grupo en una moneda al cierre del día. Informa de los
  excesos; no los corrijas con traspasos sin aprobación del tesorero.

## 7. Explicaciones y registro
- Cada propuesta indica: cuentas de origen y destino, importe, fecha valor, la regla que aplica (número de
  apartado) y el saldo de cierre previsto de ambas cuentas tras el traspaso.
- Las propuestas rechazadas o editadas se anotan con su motivo en el registro en sombra.

Anexo A: lista de cuentas con saldos mínimo, objetivo y máximo.
Anexo B: horas de corte por banco y tipo de pago.

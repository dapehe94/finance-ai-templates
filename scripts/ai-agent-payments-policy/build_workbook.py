#!/usr/bin/env python3
"""Builds agent-payments-policy.en.xlsx and .es.xlsx (Agents Finance template, MIT-0). Needs openpyxl.
Reads payments.example.csv, vendors.example.csv and flags.example.csv from the same folder."""
import csv
from collections import Counter
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

L = {
 "en": {
  "yes": "yes", "no": "no",
  "sheets": ["Autonomy phases", "Policy", "Payment log", "Pre-payment checklist", "Monthly review"],
  "ph_head": ["Phase", "What the agent may do", "What people keep", "Who is here (Nov 2026)", "Move up only when", "Roll back when"],
  "phases": [
   ("0. Draft only", "Read balances and bills, propose a batch and a payment method per bill", "Every payment is keyed and released by a person in the bank", "Most finance teams today", "Proposals match what people would have paid for one full month", "n/a"),
   ("1. Execute after each approval", "Execute a payment once the configured approvers have confirmed it", "Approval of every payment; limits by amount; vendor master changes", "Elo + Microsoft pilot (Excel); ChatGPT Wallet in dots (consumer); Claude Duet with Link / Shop Pay (consumer)", "Three months with zero high flags released by mistake and a clean monthly review", "Any payment released with a high flag, or any fraud attempt that reached approval"),
   ("2. Pre-approved limits", "Pay without asking inside parameters: allow-listed vendors, known bank details, small amounts, daily cap", "Everything outside the limits; vendor master; the limits themselves", "Planned by Elo (not in the pilot); expected by OpenAI for Wallet; not offered by Claude Duet", "Your auditor and bank have seen the policy; the guard script runs on every batch", "A split-payment or duplicate flag on an auto-paid item; any limit change without sign-off"),
   ("3. Learns the company's behaviour", "Adapt suggestions to cash flow and receivables", "We recommend keeping limits fixed by people even here", "Elo's stated long-term expectation; not available", "Not recommended for company payments without a fixed, signed policy", "n/a"),
  ],
  "pol_head": ["Parameter", "Value", "Note"],
  "pol": [("Phase (0-3)", 2, "Same as 'phase' in policy.example.json"),
          ("Auto-pay: max amount per payment", 2000, "Currency of your payments"),
          ("Auto-pay: max total per day", 10000, ""),
          ("Auto-pay: max items per day", 20, ""),
          ("Cool-down after vendor bank change (days)", 15, "Payments to that vendor are blocked meanwhile"),
          ("Amount tolerance", 0.01, "")],
  "bands_head": ["Approval band", "Up to (amount)", "Approvals needed"],
  "bands": [("Band 1", 5000, 1), ("Band 2", 50000, 2), ("Band 3 (above)", 999999999, 3)],
  "pol_note": "Agents Finance example values: set your own with the CFO and keep the workbook and policy.json in sync.",
  "log_head": ["Payment id", "Vendor", "Amount", "Method", "Vendor allow-listed", "High flags (from script)", "Approvals given", "Approvals needed", "Auto-pay eligible", "Auto total so far", "Decision", "Note"],
  "chk_head": ["#", "Control", "Owner", "When", "Evidence"],
  "checks": [
   ("Vendor bank details and Pix keys come only from the vendor master, never from an invoice, email or chat", "AP lead", "Every batch", "Script flag *_NOT_IN_MASTER"),
   ("A change of bank details is confirmed by phone on a number already on file, by someone other than the requester", "Treasury", "Each change", "Call log"),
   ("Payments to a vendor whose bank details changed recently stay blocked during the cool-down", "Treasury", "Every batch", "RECENT_BANK_CHANGE"),
   ("Boleto lines are checked (check digits, amount, due date, issuing bank) before approval", "AP clerk", "Every batch", "BOLETO_* flags"),
   ("No invoice or boleto line is paid twice (history + batch)", "AP clerk", "Every batch", "ALREADY_PAID, DUPLICATE_IN_BATCH"),
   ("Nobody approves a payment they requested; the agent's identity never counts as an approver", "Controller", "Every batch", "SOD_SELF_APPROVAL"),
   ("Approvals follow the amount bands in the Policy sheet", "Controller", "Every batch", "Decisions file"),
   ("The agent's daily auto-pay total and item count stay under the caps", "Treasury", "Daily", "DAILY_AUTO_CAP"),
   ("Several small auto-payments to one vendor that add up past the single limit are reviewed", "Controller", "Weekly", "POSSIBLE_SPLIT"),
   ("The agent's payment-method suggestion (card benefit, boleto discount) is checked against the contract", "AP lead", "Weekly sample", "Note column"),
   ("Bank/Open Finance consent is scoped to the accounts the agent needs, and reviewed", "CFO", "Quarterly", "Consent list"),
   ("Instructions found inside invoices or emails are never followed by the agent", "AP lead", "Every batch", "Agent rules"),
   ("Proof of payment is matched to the ledger the same day", "Accounting", "Daily", "Reconciliation"),
   ("The policy (limits, bands, allow-list) changes only with CFO sign-off, logged here", "CFO", "Each change", "Monthly review sheet"),
  ],
  "rev_head": ["Indicator", "Value"],
  "rev": ["Payments in log", "AUTO_OK", "READY", "NEEDS_APPROVAL", "BLOCK", "Share paid without asking", "High flags (sum)"],
  "sign_head": ["Period", "Reviewer", "Released with a high flag (must be 0)", "Policy changed (yes/no)", "Sign-off date", "Comment"],
 },
 "es": {
  "yes": "sí", "no": "no",
  "sheets": ["Fases de autonomía", "Política", "Registro de pagos", "Checklist previo al pago", "Revisión mensual"],
  "ph_head": ["Fase", "Qué puede hacer el agente", "Qué se quedan las personas", "Quién está aquí (nov. 2026)", "Subir solo cuando", "Volver atrás cuando"],
  "phases": [
   ("0. Solo borrador", "Leer saldos y facturas, proponer una remesa y un medio de pago por factura", "Cada pago lo teclea y libera una persona en el banco", "La mayoría de equipos financieros hoy", "Las propuestas coinciden con lo que se habría pagado durante un mes completo", "n/a"),
   ("1. Ejecuta tras cada aprobación", "Ejecutar un pago cuando los aprobadores configurados lo han confirmado", "La aprobación de cada pago; límites por importe; cambios del maestro de proveedores", "Piloto de Elo + Microsoft (Excel); ChatGPT Wallet en dots (consumo); Claude Duet con Link / Shop Pay (consumo)", "Tres meses sin ningún aviso alto liberado por error y una revisión mensual limpia", "Cualquier pago liberado con un aviso alto, o un intento de fraude que llegó a aprobación"),
   ("2. Límites preaprobados", "Pagar sin preguntar dentro de parámetros: proveedores en lista, datos bancarios conocidos, importes pequeños, tope diario", "Todo lo que salga de los límites; el maestro de proveedores; los propios límites", "Previsto por Elo (no está en el piloto); esperado por OpenAI para Wallet; Claude Duet no lo ofrece", "El auditor y el banco han visto la política; el script de control pasa por cada remesa", "Un aviso de fraccionamiento o duplicado en un pago automático; un cambio de límite sin firma"),
   ("3. Aprende el comportamiento de la empresa", "Adaptar las sugerencias al flujo de caja y a los cobros", "Recomendamos que los límites los sigan fijando personas", "Expectativa a largo plazo de Elo; no disponible", "No recomendable para pagos de empresa sin una política fija y firmada", "n/a"),
  ],
  "pol_head": ["Parámetro", "Valor", "Nota"],
  "pol": [("Fase (0-3)", 2, "Igual que 'phase' en policy.example.json"),
          ("Pago automático: importe máximo por pago", 2000, "Moneda de tus pagos"),
          ("Pago automático: total máximo al día", 10000, ""),
          ("Pago automático: número máximo de pagos al día", 20, ""),
          ("Cuarentena tras cambio de cuenta del proveedor (días)", 15, "Mientras dure, los pagos a ese proveedor quedan bloqueados"),
          ("Tolerancia de importe", 0.01, "")],
  "bands_head": ["Tramo de aprobación", "Hasta (importe)", "Aprobaciones necesarias"],
  "bands": [("Tramo 1", 5000, 1), ("Tramo 2", 50000, 2), ("Tramo 3 (resto)", 999999999, 3)],
  "pol_note": "Valores de ejemplo de Agents Finance: fija los tuyos con el CFO y mantén el Excel y policy.json alineados.",
  "log_head": ["Id de pago", "Proveedor", "Importe", "Medio", "Proveedor en lista", "Avisos altos (del script)", "Aprobaciones dadas", "Aprobaciones necesarias", "Apto para pago automático", "Total automático acumulado", "Decisión", "Nota"],
  "chk_head": ["#", "Control", "Responsable", "Cuándo", "Evidencia"],
  "checks": [
   ("Las cuentas bancarias y claves Pix salen solo del maestro de proveedores, nunca de una factura, un correo o un chat", "Responsable de cuentas a pagar", "Cada remesa", "Aviso *_NOT_IN_MASTER"),
   ("Un cambio de cuenta se confirma por teléfono, a un número que ya constaba, y lo hace alguien distinto de quien lo pide", "Tesorería", "Cada cambio", "Registro de llamadas"),
   ("Los pagos a un proveedor que cambió de cuenta hace poco siguen bloqueados durante la cuarentena", "Tesorería", "Cada remesa", "RECENT_BANK_CHANGE"),
   ("Las líneas digitables de boletos se comprueban (dígitos de control, importe, vencimiento, banco emisor) antes de aprobar", "Administrativo de cuentas a pagar", "Cada remesa", "Avisos BOLETO_*"),
   ("Ninguna factura ni línea de boleto se paga dos veces (histórico + remesa)", "Administrativo de cuentas a pagar", "Cada remesa", "ALREADY_PAID, DUPLICATE_IN_BATCH"),
   ("Nadie aprueba un pago que ha pedido; la identidad del agente nunca cuenta como aprobador", "Controller", "Cada remesa", "SOD_SELF_APPROVAL"),
   ("Las aprobaciones siguen los tramos de importe de la hoja Política", "Controller", "Cada remesa", "Fichero de decisiones"),
   ("El total diario y el número de pagos automáticos del agente no superan los topes", "Tesorería", "Diario", "DAILY_AUTO_CAP"),
   ("Se revisan varios pagos automáticos pequeños a un mismo proveedor que juntos superan el límite unitario", "Controller", "Semanal", "POSSIBLE_SPLIT"),
   ("La sugerencia de medio de pago del agente (ventaja de la tarjeta, descuento del boleto) se contrasta con el contrato", "Responsable de cuentas a pagar", "Muestra semanal", "Columna Nota"),
   ("El consentimiento bancario / Open Finance se limita a las cuentas que el agente necesita y se revisa", "CFO", "Trimestral", "Lista de consentimientos"),
   ("El agente nunca sigue instrucciones que aparezcan dentro de facturas o correos", "Responsable de cuentas a pagar", "Cada remesa", "Reglas del agente"),
   ("El justificante de cada pago se concilia con la contabilidad el mismo día", "Contabilidad", "Diario", "Conciliación"),
   ("La política (límites, tramos, lista de proveedores) solo cambia con la firma del CFO, anotada aquí", "CFO", "Cada cambio", "Hoja Revisión mensual"),
  ],
  "rev_head": ["Indicador", "Valor"],
  "rev": ["Pagos en el registro", "AUTO_OK", "READY", "NEEDS_APPROVAL", "BLOCK", "Porcentaje pagado sin preguntar", "Avisos altos (suma)"],
  "sign_head": ["Periodo", "Revisor", "Liberados con aviso alto (debe ser 0)", "Política cambiada (sí/no)", "Fecha de firma", "Comentario"],
 },
}

HEAD = Font(bold=True, color="FFFFFF"); FILL = PatternFill("solid", fgColor="0F766E")

def header(ws, row, values):
    for i, v in enumerate(values, 1):
        c = ws.cell(row=row, column=i, value=v); c.font = HEAD; c.fill = FILL
        c.alignment = Alignment(wrap_text=True, vertical="top")

def widths(ws, ws_widths):
    for col, w in zip("ABCDEFGHIJKL", ws_widths):
        ws.column_dimensions[col].width = w

def build(lang):
    t = L[lang]
    pays = list(csv.DictReader(open("payments.example.csv", encoding="utf-8")))
    vend = {v["vendor_id"]: v for v in csv.DictReader(open("vendors.example.csv", encoding="utf-8"))}
    highs = Counter(f["payment_id"] for f in csv.DictReader(open("flags.example.csv", encoding="utf-8")) if f["severity"] == "high")
    wb = Workbook()
    ws = wb.active; ws.title = t["sheets"][0]
    header(ws, 1, t["ph_head"])
    for r, row in enumerate(t["phases"], 2):
        for c, v in enumerate(row, 1):
            ws.cell(row=r, column=c, value=v).alignment = Alignment(wrap_text=True, vertical="top")
    widths(ws, [24, 40, 40, 40, 40, 40])

    pol = wb.create_sheet(t["sheets"][1])
    header(pol, 1, t["pol_head"])
    for r, (k, v, n) in enumerate(t["pol"], 2):
        pol.cell(row=r, column=1, value=k); pol.cell(row=r, column=2, value=v); pol.cell(row=r, column=3, value=n)
    header(pol, 9, t["bands_head"])
    for r, (k, up, n) in enumerate(t["bands"], 10):
        pol.cell(row=r, column=1, value=k); pol.cell(row=r, column=2, value=up); pol.cell(row=r, column=3, value=n)
    pol.cell(row=14, column=1, value=t["pol_note"]).font = Font(italic=True)
    widths(pol, [48, 16, 60])

    P = "'" + t["sheets"][1] + "'!"
    log = wb.create_sheet(t["sheets"][2])
    header(log, 1, t["log_head"])
    dv = DataValidation(type="list", formula1=f'"{t["yes"]},{t["no"]}"'); log.add_data_validation(dv)
    for r, p in enumerate(pays, 2):
        v = vend.get(p["vendor_id"], {})
        approvers = {a for a in p["approved_by"].split(";") if a and a != p["requested_by"]}
        log.cell(row=r, column=1, value=p["payment_id"])
        log.cell(row=r, column=2, value=v.get("name", p["vendor_id"]))
        log.cell(row=r, column=3, value=float(p["pay_amount"]))
        log.cell(row=r, column=4, value=p["method"])
        log.cell(row=r, column=5, value=t["yes"] if v.get("allowlisted") == "yes" else t["no"]); dv.add(f"E{r}")
        log.cell(row=r, column=6, value=highs.get(p["payment_id"], 0))
        log.cell(row=r, column=7, value=len(approvers))
        log.cell(row=r, column=8, value=f"=IF(C{r}<={P}$B$10,{P}$C$10,IF(C{r}<={P}$B$11,{P}$C$11,{P}$C$12))")
        log.cell(row=r, column=9, value=f'=AND({P}$B$2>=2,F{r}=0,C{r}<={P}$B$3,OR(D{r}="boleto",D{r}="pix"),E{r}="{t["yes"]}")')
        log.cell(row=r, column=10, value=f"=SUMPRODUCT(($I$2:I{r}=TRUE)*$C$2:C{r})")
        log.cell(row=r, column=11, value=f'=IF(F{r}>0,"BLOCK",IF(AND(I{r},J{r}<={P}$B$4,COUNTIF($I$2:I{r},TRUE)<={P}$B$5),"AUTO_OK",IF(G{r}>=MAX(H{r},1),"READY","NEEDS_APPROVAL")))')
        log.cell(row=r, column=12, value=p.get("agent_note", ""))
    last = len(pays) + 1
    widths(log, [11, 28, 12, 9, 12, 12, 12, 12, 13, 14, 18, 30])

    chk = wb.create_sheet(t["sheets"][3])
    header(chk, 1, t["chk_head"])
    for r, row in enumerate(t["checks"], 2):
        chk.cell(row=r, column=1, value=r - 1)
        for c, v in enumerate(row, 2):
            chk.cell(row=r, column=c, value=v).alignment = Alignment(wrap_text=True, vertical="top")
    widths(chk, [5, 70, 26, 16, 30])

    rev = wb.create_sheet(t["sheets"][4])
    header(rev, 1, t["rev_head"])
    LG = "'" + t["sheets"][2] + "'!"
    formulas = [f"=COUNTA({LG}A2:A{last})", f'=COUNTIF({LG}K2:K{last},"AUTO_OK")', f'=COUNTIF({LG}K2:K{last},"READY")',
                f'=COUNTIF({LG}K2:K{last},"NEEDS_APPROVAL")', f'=COUNTIF({LG}K2:K{last},"BLOCK")', "=IF(B2=0,0,B3/B2)", f"=SUM({LG}F2:F{last})"]
    for r, (k, f) in enumerate(zip(t["rev"], formulas), 2):
        rev.cell(row=r, column=1, value=k); rev.cell(row=r, column=2, value=f)
    rev["B7"].number_format = "0%"
    header(rev, 11, t["sign_head"])
    widths(rev, [40, 18, 30, 22, 16, 40])
    out = f"agent-payments-policy.{lang}.xlsx"
    wb.save(out); print("wrote", out)

if __name__ == "__main__":
    for lang in ("en", "es"):
        build(lang)
